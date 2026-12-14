import json
import mimetypes
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, urlparse

from data import DISHES, UI
from db import load_dishes_from_db
from dish_detail import DishDetail, dish_image_src
from helpers import (
    ask_groq_assistant,
    compute_taste_matches,
    enrich_glossary,
    esc,
    norm_lang,
    spice_meter_label,
    tr,
)
from navbar import render_food_select as _render_food_select, render_navbar
from survey import count_votes, vote_label
from website_layout import render_layout

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _resolve_static_image(slug: str) -> str:
    for ext in ("jpg", "jpeg", "png", "webp"):
        rel = os.path.join("static", "images", f"{slug}.{ext}")
        if os.path.exists(os.path.join(BASE_DIR, rel)):
            return f"/static/images/{slug}.{ext}"
    return ""


def _resolve_hero_image(dishes: list[dict], lang: str) -> str:
    hero_custom = _resolve_static_image("hero-nusantara")
    if hero_custom:
        return hero_custom
    if dishes:
        return dish_image_src(dishes[0], lang)
    return ""


def get_dishes(include_optional: bool = True) -> list[dict]:
    items = []
    try:
        items = load_dishes_from_db(include_optional=include_optional)
    except Exception:
        items = []

    if not items:
        for idx, d in enumerate(DISHES):
            item = dict(d)
            item.setdefault("optional", False)
            item.setdefault("popular", idx < 4)
            item.setdefault("flavor_profile", d.get("flavor") or ("Gurih rempah", "Savory spiced"))
            item.setdefault("flavor_pairing", d.get("pair") or ("Nasi hangat", "Steamed rice"))
            item.setdefault("spice_level", d.get("spice") or ("Sedang", "Medium"))
            item.setdefault("ingredients", (d.get("ingr") or ([], []))[0])
            item.setdefault("scores", {"spicy": 2, "sweet": 1, "savory": 4, "rich": 3, "fresh": 2})
            item.setdefault("dietary_tags", [])
            if not include_optional and item.get("optional"):
                continue
            items.append(item)

    for d in items:
        if not d.get("image"):
            d["image"] = _resolve_static_image(str(d.get("slug") or ""))

    votes, respondents = count_votes(items)
    for d in items:
        d["votes"] = votes.get(d.get("slug"), 0)
        d["respondents"] = respondents
    return items


def _build_single_card_html(d: dict, lang: str, extra_class: str = "") -> str:
    code = norm_lang(lang)
    detail_lbl = esc(tr(code, UI["detail"]))
    slug = esc(d.get("slug", ""))
    name = esc(tr(code, d.get("name")))
    region = esc(tr(code, d.get("region")))
    cat = esc(tr(code, d.get("category")))
    respondents = int(d.get("respondents") or 0)
    rating_html = (
        f'<div class="rating-line"><span class="rating-star">&#9733;</span> '
        f'{esc(vote_label(int(d.get("votes") or 0), respondents, code))}</div>'
        if respondents
        else ""
    )
    story = esc(enrich_glossary(tr(code, d.get("story")), code))
    spicy_val = int((d.get("scores") or {}).get("spicy", 2))
    spice_badge = esc(spice_meter_label(spicy_val, code))
    img_url = esc(dish_image_src(d, code))
    cls_attr = f"dish-card {extra_class}".strip()

    return (
        f'<article class="{esc(cls_attr)}">'
        f'<div class="dish-thumb"><img src="{img_url}" alt="{name}" loading="lazy"></div>'
        f'<div class="dish-body">'
        f"<div>"
        f'<div class="loc-line">&#128205; {region}</div>'
        f"<h3>{name}</h3>"
        f"{rating_html}"
        f'<p class="dish-desc">{story}</p>'
        f'<div class="dish-tags-line">{cat} &bull; {spice_badge}</div>'
        f"</div>"
        f'<a class="btn-card" href="/dish/{slug}?lang={code}"><span>{detail_lbl}</span><span>&rarr;</span></a>'
        f"</div>"
        f"</article>"
    )


def _render_dish_cards(dishes: list[dict], lang: str, carousel: bool = False) -> str:
    code = norm_lang(lang)
    if not dishes:
        return f"<p>{esc(tr(code, UI['none']))}</p>"

    if carousel:
        cards = [_build_single_card_html(d, code, extra_class="carousel-card") for d in dishes]
        return (
            f'<div class="carousel-wrap">'
            f'<div class="carousel-track" id="popularTrack">{"".join(cards)}</div>'
            f"</div>"
            f"""
            <script>
              (function() {{
                const track = document.getElementById("popularTrack");
                const prevBtn = document.getElementById("popPrev");
                const nextBtn = document.getElementById("popNext");
                if (!track) return;
                function stepSize() {{
                  const first = track.querySelector(".carousel-card");
                  if (!first) return 340;
                  return first.getBoundingClientRect().width + 20;
                }}
                if (prevBtn) {{
                  prevBtn.addEventListener("click", () => {{
                    track.scrollBy({{ left: -stepSize(), behavior: "smooth" }});
                  }});
                }}
                if (nextBtn) {{
                  nextBtn.addEventListener("click", () => {{
                    track.scrollBy({{ left: stepSize(), behavior: "smooth" }});
                  }});
                }}
              }})();
            </script>
            """
        )

    cards = [_build_single_card_html(d, code) for d in dishes]
    return f'<div class="grid-3">{"".join(cards)}</div>'


def _dish_text(d: dict) -> str:
    """Gabungan nama, bahan, dan komponen hidangan (ID + EN) untuk pencocokan kata kunci."""
    parts = [str(tr("id", d.get("name"))), str(tr("en", d.get("name")))]
    parts += [str(x) for x in (d.get("ingredients") or [])]
    ingr = d.get("ingr")
    if ingr:
        parts += [str(x) for lang_list in ingr for x in lang_list]
    for comp in d.get("parts") or []:
        try:
            parts += [str(comp[0][0]), str(comp[0][1])]
        except (IndexError, TypeError):
            pass
    return " ".join(parts).lower()


def _is_kuah(d: dict) -> bool:
    c_val = d.get("category")
    cat = " ".join(str(x) for x in c_val).lower() if isinstance(c_val, (tuple, list)) else str(c_val or "").lower()
    name = (str(tr("id", d.get("name"))) + " " + str(tr("en", d.get("name")))).lower()
    story = (str(tr("id", d.get("story"))) + " " + str(tr("en", d.get("story")))).lower()
    # Mie ayam disajikan dengan kuah terpisah, jadi tercatat di "paduan rasa".
    pairing = (str(tr("id", d.get("flavor_pairing"))) + " " + str(tr("en", d.get("flavor_pairing")))).lower()
    return (
        re.search(r"\b(kuah|broth)\b", pairing) is not None
        or "kuah" in cat
        or "broth" in cat
        or re.search(r"\b(soup|sup|bakso|baso)\b", name) is not None
        or "berkuah" in story
    )


def _matches_food(d: dict, food: str) -> bool:
    """Cocokkan hidangan dengan pilihan dropdown Kategori makanan."""
    food = (food or "").strip().lower()
    if not food:
        return True
    text = _dish_text(d)
    if food == "nasi":
        return re.search(r"\b(nasi|rice)\b", text) is not None
    if food == "mie":
        return re.search(r"\b(mie|mi|noodles?|bihun)\b", text) is not None
    if food == "kuah":
        return _is_kuah(d)
    if food == "tanpa-kuah":
        return not _is_kuah(d)
    if food == "ayam":
        return re.search(r"\b(ayam|chicken)\b", text) is not None
    if food == "sapi":
        return re.search(r"\b(sapi|beef)\b", text) is not None
    return True



def _filter_dishes(dishes: list[dict], lang: str, query: str, category: str, region: str = "", food: str = "") -> list[dict]:
    code = norm_lang(lang)
    q = (query or "").strip().lower()
    cat_filter = (category or "").strip()
    reg_filter = (region or "").strip().lower()

    filtered = []
    for d in dishes:
        cat_id, cat_en = "", ""
        c_val = d.get("category")
        if isinstance(c_val, (tuple, list)) and len(c_val) >= 2:
            cat_id, cat_en = str(c_val[0]), str(c_val[1])
        else:
            cat_id = cat_en = str(tr(code, c_val))

        if cat_filter and cat_filter.lower() not in ("all", "semua"):
            if cat_filter.lower() not in (cat_id.lower(), cat_en.lower()):
                continue

        if not _matches_food(d, food):
            continue

        reg_id = str(tr("id", d.get("region"))).lower()
        reg_en = str(tr("en", d.get("region"))).lower()
        if reg_filter and reg_filter not in reg_id and reg_filter not in reg_en:
            continue

        if q:
            haystack = " ".join(
                [
                    str(tr("id", d.get("name"))),
                    str(tr("en", d.get("name"))),
                    reg_id,
                    reg_en,
                    str(tr("id", d.get("story"))),
                    str(tr("en", d.get("story"))),
                    str(tr("id", d.get("flavor_profile"))),
                    str(tr("en", d.get("flavor_profile"))),
                    " ".join(str(x) for x in (d.get("ingredients") or [])),
                    cat_id,
                    cat_en,
                ]
            ).lower()
            if q not in haystack:
                continue

        filtered.append(d)
    return filtered


def _render_home(lang: str, query: str, category: str, region: str, full_path: str, food: str = "") -> str:
    code = norm_lang(lang)
    dishes = get_dishes(include_optional=True)
    matched = _filter_dishes(dishes, code, query, category, region, food)

    hero_img = esc(_resolve_hero_image(dishes, code))

    # Chip kategori memakai opsi yang sama dengan dropdown Kategori makanan.
    cat_chips = []
    chip_opts = [("", "Semua" if code == "id" else "All")]
    chip_opts += [(v, l_id if code == "id" else l_en) for v, l_id, l_en in UI["food_opts"]]
    cur_food = (food or "").strip().lower()
    q_part = "&q=" + quote(query) if query else ""
    reg_part = "&reg=" + quote(region) if region else ""
    for value, label in chip_opts:
        active_cls = "chip active" if cur_food == value else "chip"
        food_param = "&food=" + quote(value) if value else ""
        cat_chips.append(
            f'<a class="{active_cls}" href="/?lang={code}{food_param}{q_part}{reg_part}#hasil">{esc(label)}</a>'
        )

    # Daerah mengikuti asal tiap menu (field "region"); isi kartu dihitung dari data.
    # (kunci filter, label ID, label EN)
    regions = [
        ("Jawa Timur", "Jawa Timur", "East Java"),
        ("Jawa Tengah", "Jawa Tengah", "Central Java"),
        ("Yogyakarta", "DI Yogyakarta", "Yogyakarta"),
        ("Jakarta", "DKI Jakarta", "Jakarta"),
    ]
    reg_cards = []
    for r_key, r_id, r_en in regions:
        names = [
            str(tr(code, d.get("name")))
            for d in dishes
            if r_key.lower() in str(tr("id", d.get("region"))).lower()
            or r_key.lower() in str(tr("en", d.get("region"))).lower()
        ]
        if not names:
            continue
        r_label = r_id if code == "id" else r_en
        reg_cards.append(
            f'<a class="region-card" href="/?lang={code}&reg={quote(r_key)}">'
            f'<div class="region-pin">&#128205;</div>'
            f"<strong>{esc(r_label)}</strong>"
            f"</a>"
        )

    sec_title = esc(tr(code, UI["pop"]) if not query and not category and not region and not food else tr(code, UI["menu"]))
    use_carousel = not query and not category and not region and not food and len(matched) > 3

    pop_header_html = (
        f'<div class="section-head-row">'
        f'<h2 class="serif-heading" style="margin:0;">{sec_title}</h2>'
        + (
            '<div class="carousel-nav">'
            '<button type="button" class="carousel-btn" id="popPrev" aria-label="Previous dishes">&larr;</button>'
            '<button type="button" class="carousel-btn" id="popNext" aria-label="Next dishes">&rarr;</button>'
            "</div>"
            if use_carousel
            else ""
        )
        + "</div>"
    )

    body = f"""
    <section class="container">
      <div class="hero-split">
        <div>
          <h1>{esc(tr(code, UI["title"]))}</h1>
          <p>{esc(tr(code, UI["sub"]))}</p>
          <form class="search-pill food-form" method="get" action="/#hasil">
            <input type="hidden" name="lang" value="{code}">
            {'<input type="hidden" name="cat" value="' + esc(category) + '">' if category else ""}
            {'<input type="hidden" name="reg" value="' + esc(region) + '">' if region else ""}
            {'<input type="hidden" name="q" value="' + esc(query) + '">' if query else ""}
            <div class="food-field">
              <label class="food-label" for="foodSelectHome">{esc(tr(code, UI["food_label"]))}</label>
              {_render_food_select(code, food, "foodSelectHome")}
            </div>
            <button type="submit" class="btn-sage">{esc(tr(code, UI["btn"]))}</button>
          </form>
        </div>
        <div class="hero-img-box">
          <img src="{hero_img}" alt="Rasa Nusantara">
        </div>
      </div>
    </section>

    <section class="sage-band">
      <div class="container">
        <h2>{esc(tr(code, UI["reg"]))}</h2>
        <div class="region-grid">
          {"".join(reg_cards)}
        </div>
      </div>
    </section>

    <section class="container" id="hasil" style="padding-bottom:42px;scroll-margin-top:70px;">
      <h2 class="serif-heading">{esc(tr(code, UI["cat"]))}</h2>
      <div class="filter-row" role="navigation" aria-label="Category Filter">
        {"".join(cat_chips)}
      </div>
      {pop_header_html}
      {_render_dish_cards(matched, code, carousel=use_carousel)}
    </section>
    """
    return render_layout(code, "Rasa Nusantara", render_navbar(code, full_path, "home", query, False), body)


def _render_menu_page(lang: str, query: str, category: str, full_path: str, food: str = "") -> str:
    code = norm_lang(lang)
    dishes = get_dishes(include_optional=True)
    matched = _filter_dishes(dishes, code, query, category, "", food)
    heading = "Hidangan Favorit Anda" if code == "id" else "Your Favorite Dishes"

    body = f"""
    <section class="container" style="padding:28px 20px 48px;">
      <h1 class="serif-heading" style="color:#FFFFFF;font-size:1.75rem;margin-top:0;">{esc(heading)}</h1>
      {_render_dish_cards(matched, code, carousel=False)}
    </section>
    """
    return render_layout(
        code,
        f"{heading} - Rasa Nusantara",
        render_navbar(code, full_path, "menu", query, True, food),
        body,
        body_class="theme-sage",
    )

#form untuk membaca taste matcher
def _render_taste_matcher(lang: str, params: dict, full_path: str) -> str:
    code = norm_lang(lang)
    dishes = get_dishes(include_optional=True)

    def get_int(name: str, default: int) -> int:
        raw = params.get(name, [str(default)])[0]
        try:
            return max(0, min(5, int(raw)))
        except (ValueError, TypeError):
            return default

    prefs = {
        "spicy": get_int("spicy", 2),
        "sweet": get_int("sweet", 2),
        "savory": get_int("savory", 4),
        "rich": get_int("rich", 3),
        "fresh": get_int("fresh", 2),
        "exclude_tags": params.get("exclude", []),
    }

    submitted = "submitted" in params
    matches = compute_taste_matches(dishes, prefs, lang=code, top_n=3) if submitted else []

    sub_txt = (
        "Answer 6 quick questions on flavor preferences and dietary restrictions to get your Top 3 matches."
        if code == "en"
        else "Jawab 6 pertanyaan singkat preferensi rasa dan pantangan untuk mendapatkan Top 3 rekomendasi."
    )
    submit_lbl = "Find My Matches" if code == "en" else "Cari Rekomendasi"

    sliders = [
        ("spicy", ("Q1. Tingkat Pedas (0-5)", "Q1. Spice Level (0-5)")),
        ("sweet", ("Q2. Tingkat Manis (0-5)", "Q2. Sweetness Level (0-5)")),
        ("rich", ("Q3. Kekentalan / Richness (0-5)", "Q3. Richness Level (0-5)")),
        ("fresh", ("Q4. Kesegaran / Jeruk (0-5)", "Q4. Freshness / Citrus Level (0-5)")),
        ("savory", ("Q5. Kekuatan Gurih / Umami (0-5)", "Q5. Savory / Umami Level (0-5)")),
    ]

    slider_html = []
    for key, pair_lbl in sliders:
        lbl = esc(tr(code, pair_lbl))
        val = prefs[key]
        slider_html.append(
            f'<div class="score-item">'
            f'<label for="tm_{key}"><strong>{lbl}</strong>: <span id="val_{key}">{val}</span>/5</label>'
            f'<input id="tm_{key}" name="{key}" type="range" min="0" max="5" value="{val}" '
            f'oninput="document.getElementById(\'val_{key}\').textContent=this.value" style="width:100%;margin-top:6px;">'
            f"</div>"
        )

    q6_title = "Q6. Dietary Restrictions / Exclusions" if code == "en" else "Q6. Pantangan / Alergi"
    ex_set = set(prefs["exclude_tags"])
    diet_options = [
        ("contains_peanut", ("Hindari kacang", "No peanuts")),
        ("contains_coconut_milk", ("Hindari santan", "No coconut milk")),
        ("contains_beef", ("Hindari daging sapi", "No beef")),
    ]
    diet_html = []
    for tag_val, pair_lbl in diet_options:
        chk = " checked" if tag_val in ex_set else ""
        diet_html.append(
            f'<label style="margin-right:14px;display:inline-flex;align-items:center;gap:6px;">'
            f'<input type="checkbox" name="exclude" value="{esc(tag_val)}"{chk}> {esc(tr(code, pair_lbl))}'
            f"</label>"
        )

    results_html = ""
    if submitted:
        if not matches:
            none_m = (
                "No dishes match all selected exclusions. Try unchecking a restriction."
                if code == "en"
                else "Tidak ada hidangan yang cocok dengan seluruh pantangan. Coba kurangi centang pantangan."
            )
            results_html = f'<div class="detail-info-card" style="margin-top:18px;"><p>{esc(none_m)}</p></div>'
        else:
            r_cards = []
            for m in matches:
                d_obj = m["dish"]
                slug = esc(m["slug"])
                img_url = esc(dish_image_src(d_obj, code))
                r_cards.append(
                    f'<article class="dish-card">'
                    f'<div class="dish-thumb"><img src="{img_url}" alt="{esc(m["name"])}" loading="lazy"></div>'
                    f'<div class="dish-body">'
                    f"<div>"
                    f'<div class="loc-line">Match Score: <strong>{esc(m["match_pct"])}%</strong></div>'
                    f'<h3>{esc(m["name"])}</h3>'
                    f'<p class="dish-desc">{esc(m["reason"])}</p>'
                    f"</div>"
                    f'<a class="btn-card" href="/dish/{slug}?lang={code}"><span>{esc(tr(code, UI["detail"]))}</span><span>&rarr;</span></a>'
                    f"</div>"
                    f"</article>"
                )
            res_head = "Top 3 Recommendations" if code == "en" else "Top 3 Rekomendasi"
            results_html = f'<h2 class="serif-heading">{esc(res_head)}</h2><div class="grid-3">{"".join(r_cards)}</div>'

    body = f"""
    <section class="container" style="padding:26px 20px 44px;">
      <div class="detail-info-card" style="box-shadow:var(--shadow);">
        <h1 class="serif-heading" style="margin-top:0;">Taste Matcher</h1>
        <p>{esc(sub_txt)}</p>
        <form method="get" action="/taste-matcher">
          <input type="hidden" name="lang" value="{code}">
          <input type="hidden" name="submitted" value="1">
          <div class="score-grid">{"".join(slider_html)}</div>
          <div style="margin:14px 0;">
            <strong>{esc(q6_title)}:</strong><br>
            <div style="margin-top:6px;">{"".join(diet_html)}</div>
          </div>
          <button type="submit" class="btn-sage">{esc(submit_lbl)}</button>
        </form>
      </div>
      {results_html}
    </section>
    """
    return render_layout(code, "Taste Matcher - Rasa Nusantara", render_navbar(code, full_path, "taste"), body)


class KulinerHandler(BaseHTTPRequestHandler):
    detail_view = DishDetail()

    # Selama masih tahap pengembangan, cache dimatikan (0 = no-store) supaya perubahan
    # menu dan gambar langsung tampil di semua halaman. Setelah rilis, isi dengan detik, misalnya 300.
    def _set_common_headers(self, status_code: int, content_type: str = "text/html; charset=utf-8", cache_max_age: int = 0):
        self.send_response(status_code)
        self.send_header("Content-Type", content_type)
        self.send_header("X-Content-Type-Options", "nosniff")
        if cache_max_age > 0:
            self.send_header("Cache-Control", f"public, max-age={cache_max_age}")
        else:
            self.send_header("Cache-Control", "no-store")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path or "/"
        params = parse_qs(parsed.query)
        lang = norm_lang(params.get("lang", ["en"])[0])
        q = params.get("q", [""])[0]
        cat = params.get("cat", [""])[0]
        reg = params.get("reg", [""])[0]
        food = params.get("food", [""])[0]

        if path.startswith("/static/"):
            rel_path = os.path.normpath(path.lstrip("/"))
            full_file = os.path.join(BASE_DIR, rel_path)
            static_root = os.path.join(BASE_DIR, "static")
            if full_file.startswith(static_root) and os.path.isfile(full_file):
                mime, _ = mimetypes.guess_type(full_file)
                self._set_common_headers(200, mime or "application/octet-stream", cache_max_age=0)
                with open(full_file, "rb") as f:
                    self.wfile.write(f.read())
                return
            self._set_common_headers(404, cache_max_age=0)
            self.wfile.write(b"Not Found")
            return

        if path == "/":
            html_out = _render_home(lang, q, cat, reg, self.path, food)
            self._set_common_headers(200)
            self.wfile.write(html_out.encode("utf-8"))
            return

        if path == "/menu":
            html_out = _render_menu_page(lang, q, cat, self.path, food)
            self._set_common_headers(200)
            self.wfile.write(html_out.encode("utf-8"))
            return

        if path == "/taste-matcher":
            html_out = _render_taste_matcher(lang, params, self.path)
            self._set_common_headers(200, cache_max_age=0)
            self.wfile.write(html_out.encode("utf-8"))
            return

        if path.startswith("/dish/"):
            slug = path.split("/dish/", 1)[1].strip("/")
            dishes = get_dishes(include_optional=True)
            selected = next((d for d in dishes if d.get("slug") == slug), None)
            if not selected:
                self._set_common_headers(404, cache_max_age=0)
                body = render_layout(
                    lang,
                    "Not Found - Rasa Nusantara",
                    render_navbar(lang, self.path, "menu"),
                    f'<div class="container" style="padding:32px 20px;"><h1>404</h1><p>{esc(tr(lang, UI["none"]))}</p></div>',
                )
                self.wfile.write(body.encode("utf-8"))
                return

            detail_body = self.detail_view.render(lang, selected, home_href=f"/?lang={lang}")
            title_str = f"{tr(lang, selected.get('name'))} - Rasa Nusantara"
            html_out = render_layout(lang, title_str, render_navbar(lang, self.path, "menu"), detail_body)
            self._set_common_headers(200)
            self.wfile.write(html_out.encode("utf-8"))
            return

        self._set_common_headers(404, cache_max_age=0)
        self.wfile.write(b"Not Found")

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/chat":
            self._set_common_headers(404, cache_max_age=0)
            self.wfile.write(b'{"ok":false,"reply":"Not Found"}')
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0

        if length <= 0 or length > 8192:
            self._set_common_headers(400, "application/json; charset=utf-8", cache_max_age=0)
            self.wfile.write(b'{"ok":false,"reply":"Invalid request body."}')
            return

        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._set_common_headers(400, "application/json; charset=utf-8", cache_max_age=0)
            self.wfile.write(b'{"ok":false,"reply":"Invalid JSON."}')
            return

        if not isinstance(payload, dict):
            self._set_common_headers(400, "application/json; charset=utf-8", cache_max_age=0)
            self.wfile.write(b'{"ok":false,"reply":"Invalid request body."}')
            return

        message = str(payload.get("message") or "")
        lang = norm_lang(payload.get("lang"))
        dishes = get_dishes(include_optional=True)
        result = ask_groq_assistant(message, dishes, lang=lang)

        status_code = 200 if result.get("ok") else 400
        self._set_common_headers(status_code, "application/json; charset=utf-8", cache_max_age=0)
        self.wfile.write(json.dumps(result).encode("utf-8"))

    def log_message(self, format, *args):
        return


def run_server(port: int = 8000):
    server = ThreadingHTTPServer(("0.0.0.0", port), KulinerHandler)
    print(f"Rasa Nusantara server running at http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    port_env = int(os.getenv("PORT", "8000"))
    run_server(port_env)
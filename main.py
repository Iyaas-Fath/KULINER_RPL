import json
import mimetypes
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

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
from navbar import render_navbar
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
            item.setdefault("optional", idx >= 6)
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
    return items


def _build_single_card_html(d: dict, lang: str, extra_class: str = "") -> str:
    code = norm_lang(lang)
    detail_lbl = esc(tr(code, UI["detail"]))
    slug = esc(d.get("slug", ""))
    name = esc(tr(code, d.get("name")))
    region = esc(tr(code, d.get("region")))
    cat = esc(tr(code, d.get("category")))
    rating = esc(d.get("rating") or "4.8")
    story = esc(enrich_glossary(tr(code, d.get("story")), code))
    spicy_val = int(((d.get("scores") or {}).get("spicy")) or 2)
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
        f'<div class="rating-line"><span class="rating-star">&#9733;</span> {rating}</div>'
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


def _filter_dishes(dishes: list[dict], lang: str, query: str, category: str, region: str = "") -> list[dict]:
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


def _render_home(lang: str, query: str, category: str, region: str, full_path: str) -> str:
    code = norm_lang(lang)
    dishes = get_dishes(include_optional=True)
    matched = _filter_dishes(dishes, code, query, category, region)

    hero_img = esc(_resolve_hero_image(dishes, code))

    cats = tr(code, UI["cats"])
    cat_chips = []
    for c_item in cats:
        c_str = str(c_item)
        is_all = c_str.lower() in ("all", "semua")
        href_cat = "" if is_all else c_str
        is_active = (not category and is_all) or (category.lower() == c_str.lower())
        active_cls = "chip active" if is_active else "chip"
        q_part = f"&q={esc(query)}" if query else ""
        cat_param = f"&cat={esc(href_cat)}" if href_cat else ""
        cat_chips.append(f'<a class="{active_cls}" href="/?lang={code}{cat_param}{q_part}">{esc(c_str)}</a>')

    regions = [
        ("Jawa Timur", "East Java", ("Soto Lamongan & Bakso Malang", "Lamongan Soto & Malang Bakso")),
        ("Jawa Tengah", "Central Java", ("Bakso Wonogiri", "Wonogiri Meatballs")),
        ("Nusantara", "Indonesia", ("Nasi Goreng, Mie Ayam & Sate", "Fried Rice, Noodles & Satay")),
    ]
    reg_cards = []
    for r_id, r_en, sub_pair in regions:
        r_label = r_id if code == "id" else r_en
        reg_cards.append(
            f'<a class="region-card" href="/?lang={code}&reg={esc(r_id)}">'
            f'<div class="region-pin">&#128205;</div>'
            f"<strong>{esc(r_label)}</strong>"
            f"<span>{esc(tr(code, sub_pair))}</span>"
            f"</a>"
        )

    sec_title = esc(tr(code, UI["pop"]) if not query and not category and not region else UI["menu"])
    use_carousel = not query and not category and not region and len(matched) > 3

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
          <form class="search-pill" method="get" action="/">
            <input type="hidden" name="lang" value="{code}">
            <input type="text" name="q" value="{esc(query)}" placeholder="{esc(tr(code, UI["ph"]))}">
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

    <section class="container" style="padding-bottom:42px;">
      <h2 class="serif-heading">{esc(tr(code, UI["cat"]))}</h2>
      <div class="filter-row" role="navigation" aria-label="Category Filter">
        {"".join(cat_chips)}
      </div>
      {pop_header_html}
      {_render_dish_cards(matched, code, carousel=use_carousel)}
    </section>
    """
    return render_layout(code, "Rasa Nusantara", render_navbar(code, full_path, "home", query, False), body)


def _render_menu_page(lang: str, query: str, category: str, full_path: str) -> str:
    code = norm_lang(lang)
    dishes = get_dishes(include_optional=True)
    matched = _filter_dishes(dishes, code, query, category)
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
        render_navbar(code, full_path, "menu", query, True),
        body,
        body_class="theme-sage",
    )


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
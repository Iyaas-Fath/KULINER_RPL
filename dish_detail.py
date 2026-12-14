import json
from urllib.parse import quote
from data import UI
from helpers import enrich_glossary, esc, norm_lang, spice_meter_label, tr


def dish_image_src(dish: dict, lang: str = "en") -> str:
    slug = str(dish.get("slug") or "dish").strip()
    custom_img = str(dish.get("image") or "").strip()
    if custom_img:
        return custom_img
    title = str(tr(lang, dish.get("name")) or slug)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="520" viewBox="0 0 800 520">'
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="#4B5B4A"/><stop offset="100%" stop-color="#8D7968"/>'
        f"</linearGradient></defs>"
        f'<rect width="800" height="520" fill="url(#g)"/>'
        f'<circle cx="400" cy="240" r="135" fill="#F5F1E8" opacity="0.92"/>'
        f'<circle cx="400" cy="240" r="112" fill="#E5A93B" opacity="0.35"/>'
        f'<text x="400" y="248" text-anchor="middle" font-family="Georgia,serif" font-size="28" fill="#2B2B28">{esc(title)}</text>'
        f'<text x="400" y="435" text-anchor="middle" font-family="sans-serif" font-size="16" fill="#F5F1E8">Rasa Nusantara</text>'
        f"</svg>"
    )
    return "data:image/svg+xml;utf8," + quote(svg)


class DishDetail:
    """Halaman detail hidangan: header, info, alergen, dan Bedah Makanan."""

    def render(self, lang: str, dish: dict, home_href: str = "") -> str:
        code = norm_lang(lang)
        back_target = home_href or f"/?lang={code}"
        name = esc(tr(code, dish.get("name")))
        region = esc(tr(code, dish.get("region")))
        category = esc(tr(code, dish.get("category")))
        story = esc(enrich_glossary(tr(code, dish.get("story")), code))
        flavor = esc(enrich_glossary(tr(code, dish.get("flavor_profile")), code))
        pairing = esc(enrich_glossary(tr(code, dish.get("flavor_pairing")), code))

        scores = dish.get("scores") or {}
        spicy_val = int(scores.get("spicy", 2) or 0)
        spice_text = esc(spice_meter_label(spicy_val, code))
        img_url = esc(dish_image_src(dish, code))

        ingr = dish.get("ingr")
        ingredients = tr(code, ingr) if ingr else dish.get("ingredients") or []
        ingr_html = esc(", ".join(str(x) for x in ingredients)) if ingredients else "-"

        dietary = dish.get("dietary_tags") or []
        allergen_map = {
            "contains_peanut": ("Kacang", "Peanuts"),
            "contains_coconut_milk": ("Santan", "Coconut milk"),
            "contains_beef": ("Daging sapi", "Beef"),
        }
        allergen_pills = "".join(
            f'<span class="allergen-pill">{esc(tr(code, allergen_map.get(t, (t, t))))}</span>'
            for t in dietary
        ) or f'<span class="allergen-pill">{"Tergantung resep penjual" if code == "id" else "Varies by stall recipe"}</span>'

        parts = [(tr(code, n), tr(code, r)) for n, r in dish.get("parts") or []]
        numbered_items = []
        pill_buttons = []
        default_note = (
            "Klik nomor bahan di atas untuk melihat peran komponennya dalam hidangan."
            if code == "id"
            else "Click a numbered ingredient button above to see its role in the dish."
        )

        for idx, (comp_name, comp_role) in enumerate(parts, start=1):
            c_name_str = str(comp_name)
            c_role_str = str(comp_role)
            numbered_items.append(
                {
                    "index": idx,
                    "label": f"{idx}. {c_name_str}",
                    "desc": c_role_str,
                }
            )
            pill_buttons.append(
                f'<button type="button" class="part" data-idx="{idx}">{esc(f"{idx}. {c_name_str}")}</button>'
            )

        back_lbl = esc(tr(code, UI["back"]))
        ingr_lbl = esc(tr(code, UI["ingr"]))
        flavor_lbl = esc(tr(code, UI["flavor"]))
        spice_lbl = esc(tr(code, UI["spice"]))
        pair_lbl = esc(tr(code, UI["pair"]))
        story_head = "Cerita dari daerah asal" if code == "id" else "Story from the origin"
        allergen_head = "Kandungan & Informasi Alergen" if code == "id" else "Ingredients & Allergens"
        bedah_head = "Bedah Makanan" if code == "id" else "Inside the Dish"
        bedah_sub = (
            "Pilih nomor bahan untuk mengenali perannya dalam hidangan."
            if code == "id"
            else "Select a numbered ingredient to see how it shapes the dish." 
        )
        containing_lbl = "Mengandung" if code == "id" else "Contains"
        may_contain_lbl = "Mungkin mengandung" if code == "id" else "May contain"
        allergen_note = (
            "Komposisi bisa berbeda di tiap penjual. Jika memiliki alergi, pastikan ke penjual sebelum makan."
            if code == "id"
            else "Ingredients may vary by vendor. Confirm directly with the stall if you have allergies."
        )

        parts_json = json.dumps(numbered_items, ensure_ascii=False)

        return f"""
        <section class="detail-hero-band">
          <div class="container">
            <a class="back-pill" href="{esc(back_target)}">&larr; {back_lbl}</a>
            <h1>{name}</h1>
            <div class="detail-sub">{region} &bull; {category}</div>
            <div class="detail-top-grid">
              <div class="detail-photo">
                <img src="{img_url}" alt="{name}" loading="lazy">
              </div>
              <div class="detail-info-card">
                <h3>{esc(story_head)}</h3>
                <p>{story}</p>
                <h3>{ingr_lbl}</h3>
                <p>{ingr_html}</p>
                <h3>{flavor_lbl}</h3>
                <p>{flavor}</p>
                <h3>{spice_lbl}</h3>
                <p>{spice_text}</p>
                <h3>{pair_lbl}</h3>
                <p style="margin-bottom:0;">{pairing}</p>
              </div>
            </div>
          </div>
        </section>

        <section class="earth-band">
          <div class="container">
            <h2>{esc(allergen_head)}</h2>
            <div class="earth-box">
              <div class="allergen-row">
                <div>
                  <div class="allergen-label">{esc(containing_lbl)}</div>
                  <div class="allergen-val">{ingr_html}</div>
                </div>
                <div>
                  <div class="allergen-label">{esc(may_contain_lbl)}</div>
                  <div>{allergen_pills}</div>
                </div>
              </div>
              <div class="allergen-footnote">{esc(allergen_note)}</div>
            </div>

            <h2>{esc(bedah_head)}</h2>
            <div class="earth-box">
              <div class="bedah-sub">{esc(bedah_sub)}</div>
              <div class="parts" id="bedahParts">{"".join(pill_buttons)}</div>
              <div id="explain">{esc(default_note)}</div>
            </div>
          </div>
        </section>

        <script>
          (function() {{
            const items = {parts_json};
            const buttons = Array.from(document.querySelectorAll("#bedahParts .part"));
            const explain = document.getElementById("explain");
            if (!buttons.length || !explain) return;

            function selectItem(idx) {{
              const found = items.find((it) => it.index === idx);
              buttons.forEach((btn) => {{
                const isMatch = Number(btn.dataset.idx) === idx;
                btn.classList.toggle("on", isMatch);
              }});
              if (found) {{
                explain.textContent = found.label + " — " + found.desc;
              }}
            }}

            buttons.forEach((btn) => {{
              btn.addEventListener("click", () => selectItem(Number(btn.dataset.idx)));
            }});

            if (items.length) {{
              selectItem(items[0].index);
            }}
          }})();
        </script>
        """
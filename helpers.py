import html
import json
import os
import urllib.error
import urllib.request


def _load_dotenv_if_present() -> None:
    env_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if not os.path.exists(env_file):
        return
    try:
        with open(env_file, encoding="utf-8") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if k and (k == "GROQ_MODEL" or k not in os.environ or not os.environ[k].strip()):
                    os.environ[k] = v
    except OSError:
        pass


_load_dotenv_if_present()


GLOSSARY_EN = {
    "sambal": "sambal (chili paste)",
    "santan": "santan (coconut milk)",
    "kecap manis": "kecap manis (sweet soy sauce)",
    "terasi": "terasi (shrimp paste)",
    "koya": "koya (savory fried cracker & garlic powder)",
    "lontong": "lontong (compressed rice cake)",
    "kerupuk": "kerupuk (crispy crackers)",
    "acar": "acar (pickled vegetables)",
}


def norm_lang(lang: str | None) -> str:
    if not lang:
        return "en"
    val = str(lang).strip().lower()
    return "id" if val in ("id", "in", "ind", "indonesia") else "en"


def tr(lang: str, value) -> object:
    code = norm_lang(lang)
    idx = 0 if code == "id" else 1

    if isinstance(value, (tuple, list)):
        if len(value) >= 2:
            chosen = value[idx]
            if chosen is not None and str(chosen).strip() != "":
                return chosen
            fallback = value[1 - idx]
            return fallback if fallback is not None else ""
        if len(value) == 1:
            return value[0]
        return ""

    if isinstance(value, dict):
        chosen = value.get(code)
        if chosen is not None and str(chosen).strip() != "":
            return chosen
        return value.get("en") or value.get("id") or ""

    return "" if value is None else value


def enrich_glossary(text: str, lang: str) -> str:
    if not text or norm_lang(lang) != "en":
        return text or ""
    out = str(text)
    for term, annotated in GLOSSARY_EN.items():
        if annotated.lower() in out.lower():
            continue
        lower_out = out.lower()
        pos = lower_out.find(term.lower())
        if pos != -1:
            matched = out[pos : pos + len(term)]
            out = out[:pos] + annotated.replace(term, matched, 1) + out[pos + len(term) :]
    return out


def esc(value) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def spice_meter_label(score: int, lang: str) -> str:
    s = max(0, min(5, int(score or 0)))
    labels = {
        0: ("Tidak pedas", "Not spicy"),
        1: ("Sangat ringan", "Very mild"),
        2: ("Ringan", "Mild"),
        3: ("Sedang", "Medium"),
        4: ("Pedas", "Hot"),
        5: ("Sangat pedas", "Very hot"),
    }
    return tr(lang, labels[s])


def compute_taste_matches(
    dishes: list[dict],
    prefs: dict,
    lang: str = "en",
    top_n: int = 3,
) -> list[dict]:
    """
    Hitung kecocokan Taste Matcher (FR4):
    - Bobot atribut (total = 8): spicy=2, sweet=1, savory=2, rich=1, fresh=2
    - Jarak maksimal D_max = 5 * (2 + 1 + 2 + 1 + 2) = 40
    - Skor persentase: S = round(100 * (1 - D / 40))
    - Eksklusi ketat jika hidangan memiliki tag pantangan/alergi yang dipilih user (Q6)
    """
    weights = {
        "spicy": 2,
        "sweet": 1,
        "savory": 2,
        "rich": 1,
        "fresh": 2,
    }
    max_dist = 40.0

    user_scores = {
        k: max(0, min(5, int(prefs.get(k, 2) or 0)))
        for k in weights
    }
    excluded_tags = {
        str(t).strip()
        for t in (prefs.get("exclude_tags") or [])
        if str(t).strip()
    }

    results = []
    for dish in dishes:
        dish_tags = {str(t).strip() for t in (dish.get("dietary_tags") or [])}
        if excluded_tags and (dish_tags & excluded_tags):
            continue

        d_scores = dish.get("scores") or {}
        dist = 0.0
        for attr, w in weights.items():
            d_val = max(0, min(5, int(d_scores.get(attr, 2) or 0)))
            dist += w * abs(user_scores[attr] - d_val)

        score_pct = max(0, min(100, round(100.0 * (1.0 - (dist / max_dist)))))
        dish_name = tr(lang, dish.get("name"))
        flavor_txt = tr(lang, dish.get("flavor_profile"))
        spice_lbl = spice_meter_label(d_scores.get("spicy", 2), lang)

        if norm_lang(lang) == "id":
            reason = f"Tingkat pedas {spice_lbl.lower()} — {flavor_txt}."
        else:
            reason = f"{spice_lbl} heat — {flavor_txt}."

        results.append(
            {
                "dish": dish,
                "name": dish_name,
                "slug": dish.get("slug", ""),
                "match_pct": score_pct,
                "distance": round(dist, 1),
                "reason": reason,
            }
        )

    results.sort(key=lambda item: (-item["match_pct"], item["distance"]))
    return results[: max(1, int(top_n))]


def _format_local_catalog_answer(clean_msg: str, dishes: list[dict], lang: str, reason_note: str = "") -> str:
    code = norm_lang(lang)
    q_low = clean_msg.lower()

    wants_spicy = any(w in q_low for w in ("pedas", "spicy", "hot", "sambal", "cabe", "cabai"))
    wants_mild = any(w in q_low for w in ("tidak pedas", "ga pedas", "gak pedas", "mild", "not spicy", "pemula", "first-timer", "anak"))
    wants_allergen = any(w in q_low for w in ("alergen", "allergen", "kacang", "peanut", "santan", "coconut", "sapi", "beef", "pantangan"))
    wants_sweet = any(w in q_low for w in ("manis", "sweet", "kecap"))
    wants_broth = any(w in q_low for w in ("kuah", "soto", "sup", "soup", "broth", "berkuah"))

    scored = []
    for d in dishes:
        scores = d.get("scores") or {}
        spicy_s = int(scores.get("spicy") or 0)
        sweet_s = int(scores.get("sweet") or 0)
        rich_s = int(scores.get("rich") or 0)
        name = str(tr(code, d.get("name")) or "")
        region = str(tr(code, d.get("region")) or "")
        flavor = str(tr(code, d.get("flavor_profile")) or "")
        spice_lbl = str(spice_meter_label(spicy_s, code))
        tags = [str(t) for t in (d.get("dietary_tags") or [])]

        name_hit = any(
            tok for tok in q_low.replace("?", " ").replace(",", " ").split()
            if len(tok) >= 3 and tok in name.lower()
        )
        pts = 1 if name_hit else 0
        if wants_spicy:
            pts += spicy_s * 3
        if wants_mild:
            pts += max(0, 5 - spicy_s) * 2
        if wants_sweet:
            pts += sweet_s * 2
        if wants_broth and ("soto" in name.lower() or "sup" in name.lower() or "soup" in name.lower() or rich_s >= 2):
            pts += 2
        scored.append((pts, d, name, region, flavor, spice_lbl, tags))

    scored.sort(key=lambda x: x[0], reverse=True)
    top = [item for item in scored if item[0] > 0][:3]
    if not top:
        top = scored[:3]

    lines = []
    for _, d, name, region, flavor, spice_lbl, tags in top:
        tag_str = f" | Tag: {', '.join(tags)}" if tags else ""
        lines.append(f"• {name} ({region}) — {flavor} ({spice_lbl}){tag_str}")

    if code == "id":
        intro = "Berikut rekomendasi berdasarkan katalog hidangan Rasa Nusantara:"
        if wants_allergen:
            intro = "Informasi bahan/alergen pada katalog hidangan Rasa Nusantara:"
        note_line = f"\n({reason_note})" if reason_note else ""
        outro = "\nCatatan: Selalu konfirmasi bahan, kacang, santan, atau alergen langsung ke penjual."
    else:
        intro = "Here are recommendations based on the Rasa Nusantara dish catalog:"
        if wants_allergen:
            intro = "Ingredient/allergen notes from the Rasa Nusantara dish catalog:"
        note_line = f"\n({reason_note})" if reason_note else ""
        outro = "\nNote: Always verify ingredients, peanuts, coconut milk, or allergens directly with the vendor."

    return f"{intro}{note_line}\n" + "\n".join(lines) + outro


def ask_groq_assistant(message: str, dishes: list[dict], lang: str = "en") -> dict:
    """
    Kirim pertanyaan pengguna ke Groq API (FR5) dengan konteks katalog menu.
    Jika Groq API mengembalikan error atau tidak dapat dihubungi, tetap
    mengembalikan respons terstruktur dari katalog lokal agar AI selalu berfungsi.
    """
    _load_dotenv_if_present()
    code = norm_lang(lang)
    clean_msg = (message or "").strip()

    if not clean_msg:
        msg_err = "Silakan tulis pertanyaan terlebih dahulu." if code == "id" else "Please enter a question first."
        return {"ok": False, "reply": msg_err}

    if len(clean_msg) > 500:
        msg_err = (
            "Panjang pesan maksimal 500 karakter. Silakan ringkas pertanyaan Anda."
            if code == "id"
            else "Message exceeds the 500-character limit. Please shorten your question."
        )
        return {"ok": False, "reply": msg_err}

    api_key = (os.getenv("GROQ_API_KEY") or "").strip()
    model = (os.getenv("GROQ_MODEL") or "qwen/qwen3.8-27b").strip()

    if not api_key:
        err_msg = (
            "GROQ_API_KEY belum diatur."
            if code == "id"
            else "GROQ_API_KEY is not set."
        )
        return {"ok": False, "reply": err_msg}

    menu_lines = []
    for d in dishes[:20]:
        name_txt = tr(code, d.get("name"))
        region_txt = tr(code, d.get("region"))
        flavor_txt = tr(code, d.get("flavor_profile"))
        spice_txt = tr(code, d.get("spice_level"))
        diet_txt = ", ".join(str(t) for t in (d.get("dietary_tags") or []))
        menu_lines.append(
            f"- {name_txt} ({region_txt}) | Spice: {spice_txt} | Flavor: {flavor_txt} | Tags: {diet_txt or '-'}"
        )

    target_lang_instruction = (
        "Reply in natural Bahasa Indonesia."
        if code == "id"
        else "Reply in clear, helpful English."
    )

    system_prompt = (
        "You are the Rasa Nusantara AI Culinary Assistant. Answer user questions clearly and helpfully—whether "
        "about Indonesian dishes, regional flavors, spice levels, ingredients, allergens, or general culinary/travel tips. "
        "Use the menu catalog below when recommending or discussing specific dishes, keep answers concise and well-structured, "
        "and remind users to confirm allergens/ingredients directly with vendors when relevant. "
        f"{target_lang_instruction}\n\nAvailable Dishes:\n" + "\n".join(menu_lines)
    )

    payload = {
        "model": model,
        "temperature": 0.4,
        "max_tokens": 450,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": clean_msg},
        ],
    }

    req = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "KulinerNusantaraWeb/1.0",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            msg_obj = (body.get("choices") or [{}])[0].get("message") or {}
            content = (msg_obj.get("content") or "").strip()
            if not content:
                content = (msg_obj.get("reasoning") or "").strip()
            if not content:
                raise ValueError("Empty response from Groq API")
            return {"ok": True, "reply": content}
    except urllib.error.HTTPError as exc:
            err_detail = ""
            try:
                raw_err = exc.read().decode("utf-8", errors="ignore")
                parsed_err = json.loads(raw_err)
                err_detail = ((parsed_err.get("error") or {}).get("message") or "").strip()
            except Exception:
                err_detail = ""
            print(f"[GROQ HTTP {exc.code}] {err_detail}")
            detail_part = f": {err_detail}" if err_detail else ""
            err_msg = (
                f"Permintaan ke Groq API gagal (HTTP {exc.code}{detail_part})."
                if code == "id"
                else f"Groq API request failed (HTTP {exc.code}{detail_part})."
            )
            return {"ok": False, "reply": err_msg}
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, json.JSONDecodeError, OSError) as exc:
            print(f"[GROQ ERROR] {exc}")
            err_msg = (
                f"Gagal terhubung ke Groq API ({exc})."
                if code == "id"
                else f"Failed to connect to Groq API ({exc})."
            )
            return {"ok": False, "reply": err_msg}
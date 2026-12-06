import html
import json
import os
import urllib.error
import urllib.request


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


def ask_groq_assistant(message: str, dishes: list[dict], lang: str = "en") -> dict:
    """
    Kirim pertanyaan pengguna ke Groq API (FR5) dengan konteks katalog menu dari DB.
    Membatasi input maksimal 500 karakter dan mengembalikan dict {'ok': bool, 'reply': str}.
    """
    clean_msg = (message or "").strip()
    if not clean_msg:
        msg_err = "Silakan tulis pertanyaan terlebih dahulu." if norm_lang(lang) == "id" else "Please enter a question first."
        return {"ok": False, "reply": msg_err}

    if len(clean_msg) > 500:
        msg_err = (
            "Panjang pesan maksimal 500 karakter. Silakan ringkas pertanyaan Anda."
            if norm_lang(lang) == "id"
            else "Message exceeds the 500-character limit. Please shorten your question."
        )
        return {"ok": False, "reply": msg_err}

    api_key = (os.getenv("GROQ_API_KEY") or "").strip()
    model = (os.getenv("GROQ_MODEL") or "llama-3.1-8b-instant").strip()

    if not api_key:
        fallback_txt = (
            "Asisten AI belum dikonfigurasi (`GROQ_API_KEY` kosong di file `.env`). "
            "Silakan cek katalog menu, profil rasa, dan tips pemula di halaman ini. "
            "Catatan: selalu konfirmasi bahan/alergen (kacang, santan, daging sapi, produk hewani) langsung ke penjual."
            if norm_lang(lang) == "id"
            else "AI Assistant is not configured yet (`GROQ_API_KEY` is missing in `.env`). "
            "Please explore the dish catalog, flavor profiles, and first-timer tips on this site. "
            "Note: always verify ingredients and allergens (peanuts, coconut milk, beef, animal products) directly with the vendor."
        )
        return {"ok": False, "reply": fallback_txt}

    menu_lines = []
    for d in dishes[:20]:
        name_txt = tr(lang, d.get("name"))
        region_txt = tr(lang, d.get("region"))
        flavor_txt = tr(lang, d.get("flavor_profile"))
        spice_txt = tr(lang, d.get("spice_level"))
        menu_lines.append(f"- {name_txt} ({region_txt}) | Spice: {spice_txt} | Flavor: {flavor_txt}")

    target_lang_instruction = (
        "Reply in natural Bahasa Indonesia."
        if norm_lang(lang) == "id"
        else "Reply in clear, helpful English."
    )

    system_prompt = (
        "You are the Kuliner Nusantara Culinary Assistant helping visitors explore Indonesian dishes, "
        "flavor profiles, spice levels, and first-timer ordering tips. "
        "Ground recommendations in the available menu list below when relevant, keep answers concise, "
        "and include a brief reminder to verify allergens/dietary restrictions with vendors. "
        f"{target_lang_instruction}\n\nAvailable Dishes:\n" + "\n".join(menu_lines)
    )

    payload = {
        "model": model,
        "temperature": 0.4,
        "max_tokens": 350,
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
        with urllib.request.urlopen(req, timeout=12) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            content = (
                body.get("choices", [{}])[0]
                .get("message", {})
                .get("content", "")
                .strip()
            )
            if not content:
                raise ValueError("Empty response from Groq API")
            return {"ok": True, "reply": content}
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, json.JSONDecodeError):
        err_txt = (
            "Maaf, layanan asisten AI sedang tidak dapat dihubungi saat ini. Silakan coba beberapa saat lagi."
            if norm_lang(lang) == "id"
            else "Sorry, the AI assistant service is temporarily unavailable. Please try again shortly."
        )
        return {"ok": False, "reply": err_txt}
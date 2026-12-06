import json
from data import UI
from helpers import esc, norm_lang, tr


def render_layout(
    lang: str,
    title: str,
    navbar_html: str,
    body_html: str,
    extra_head: str = "",
    body_class: str = "",
) -> str:
    code = norm_lang(lang)
    ai_btn_label = "Ask AI" if code == "en" else "Tanya AI"
    ai_title = "Rasa Nusantara AI Assistant" if code == "en" else "Asisten AI Rasa Nusantara"
    ai_placeholder = (
        "Ask about dishes, allergens, or spice..."
        if code == "en"
        else "Tanya menu, alergen, atau tingkat pedas..."
    )
    ai_send = "Send" if code == "en" else "Kirim"
    ai_welcome = (
        "Hi! Ask me anything about Indonesian dishes, flavor profiles, spice levels, or first-timer tips."
        if code == "en"
        else "Halo! Tanya apa saja tentang kuliner Indonesia, profil rasa, tingkat pedas, atau tips pemula."
    )
    ai_disclaimer = (
        "Note: Always verify ingredients, peanuts, coconut milk, or allergens directly with the vendor."
        if code == "en"
        else "Catatan: Selalu konfirmasi bahan, kacang, santan, atau alergen langsung ke penjual."
    )
    foot_text = esc(tr(code, UI["foot"]))

    return f"""<!DOCTYPE html>
<html lang="{code}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <style>
    :root {{
      --sage: #4B5B4A;
      --sage-dark: #3C4A3B;
      --earth: #8D7968;
      --cream: #F5F1E8;
      --card-bg: #FAF7F0;
      --white: #FFFFFF;
      --charcoal: #262624;
      --text: #2B2B28;
      --muted: #66635B;
      --gold: #E5A93B;
      --border: #DDD5C7;
      --radius: 14px;
      --shadow: 0 8px 22px rgba(38, 38, 36, 0.08);
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
    }}

    html, body {{
      margin: 0;
      padding: 0;
      width: 100%;
      min-height: 100vh;
      overflow-x: hidden;
      background: var(--cream);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.55;
      display: flex;
      flex-direction: column;
    }}

    body.theme-sage {{
      background: var(--sage);
      color: #F7F4EC;
    }}

    a {{
      color: inherit;
      text-decoration: none;
    }}

    .container {{
      max-width: 1140px;
      margin: 0 auto;
      padding: 0 20px;
      width: 100%;
    }}

    .navbar {{
      position: sticky;
      top: 0;
      z-index: 50;
      background: var(--sage);
      color: #F7F4EC;
      border-bottom: 1px solid rgba(255, 255, 255, 0.12);
    }}

    .nav-inner {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      min-height: 64px;
      flex-wrap: wrap;
      padding: 8px 0;
    }}

    .brand {{
      font-weight: 800;
      font-size: 1.05rem;
      color: #FFFFFF;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      white-space: nowrap;
    }}

    .brand-dot {{
      width: 22px;
      height: 22px;
      border-radius: 50%;
      background: #C96B4B;
      color: #FFFFFF;
      font-size: 0.72rem;
      font-weight: 800;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }}

    .nav-links {{
      display: flex;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
    }}

    .nav-links a {{
      color: rgba(255, 255, 255, 0.85);
      font-size: 0.9rem;
      font-weight: 500;
      padding: 5px 8px;
      border-radius: 8px;
    }}

    .nav-links a:hover, .nav-links a.active {{
      color: #FFFFFF;
      background: rgba(255, 255, 255, 0.14);
    }}

    .nav-search {{
      flex: 1 1 220px;
      max-width: 340px;
    }}

    .nav-search input {{
      width: 100%;
      padding: 7px 14px;
      border-radius: 999px;
      border: none;
      background: var(--cream);
      color: var(--text);
      font-size: 0.86rem;
      outline: none;
    }}

    .lang-switch {{
      display: inline-flex;
      border: 1px solid rgba(255, 255, 255, 0.45);
      border-radius: 999px;
      padding: 2px;
      background: rgba(0, 0, 0, 0.12);
    }}

    .lang-switch a {{
      padding: 3px 11px;
      font-size: 0.78rem;
      font-weight: 700;
      border-radius: 999px;
      color: #F7F4EC;
    }}

    .lang-switch a.active {{
      background: #FFFFFF;
      color: var(--sage-dark);
    }}

    .hero-split {{
      display: grid;
      grid-template-columns: 1.1fr 0.9fr;
      gap: 28px;
      align-items: center;
      padding: 36px 0 42px;
    }}

    @media (max-width: 820px) {{
      .hero-split {{
        grid-template-columns: 1fr;
      }}
    }}

    .hero-split h1 {{
      font-family: Georgia, "Times New Roman", serif;
      font-size: clamp(1.8rem, 3.6vw, 2.6rem);
      line-height: 1.18;
      margin: 0 0 12px;
      color: var(--text);
    }}

    .hero-split p {{
      margin: 0 0 20px;
      color: var(--muted);
      font-size: 0.96rem;
    }}

    .hero-img-box {{
      border-radius: 16px;
      overflow: hidden;
      box-shadow: var(--shadow);
      background: #E7DEC8;
      aspect-ratio: 4 / 3;
    }}

    .hero-img-box img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .search-pill {{
      display: flex;
      gap: 8px;
      background: var(--white);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 5px 6px 5px 16px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
    }}

    .search-pill input {{
      flex: 1;
      border: none;
      background: transparent;
      font-size: 0.92rem;
      color: var(--text);
      min-width: 0;
      outline: none;
    }}

    .btn-sage {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 9px 18px;
      border-radius: 999px;
      border: none;
      background: var(--sage);
      color: #FFFFFF;
      font-size: 0.86rem;
      font-weight: 700;
      cursor: pointer;
    }}

    .btn-sage:hover {{
      background: var(--sage-dark);
    }}

    .sage-band {{
      background: var(--sage);
      color: #FFFFFF;
      padding: 34px 0 40px;
      margin: 10px 0 28px;
    }}

    .sage-band h2 {{
      text-align: center;
      font-family: Georgia, "Times New Roman", serif;
      margin: 0 0 22px;
      font-size: 1.45rem;
    }}

    .region-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 16px;
      max-width: 760px;
      margin: 0 auto;
    }}

    @media (max-width: 640px) {{
      .region-grid {{
        grid-template-columns: 1fr;
      }}
    }}

    .region-card {{
      background: var(--card-bg);
      color: var(--text);
      border-radius: 12px;
      padding: 18px 14px;
      text-align: center;
      box-shadow: var(--shadow);
      transition: transform 0.15s ease;
    }}

    .region-card:hover {{
      transform: translateY(-2px);
    }}

    .region-pin {{
      width: 30px;
      height: 30px;
      margin: 0 auto 8px;
      border-radius: 50%;
      background: #EFE9DC;
      color: var(--sage-dark);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.9rem;
    }}

    .region-card strong {{
      display: block;
      font-size: 0.98rem;
      margin-bottom: 4px;
    }}

    .region-card span {{
      font-size: 0.8rem;
      color: var(--muted);
    }}

    .serif-heading {{
      font-family: Georgia, "Times New Roman", serif;
      font-size: 1.4rem;
      margin: 22px 0 14px;
    }}

    .section-head-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      margin: 22px 0 14px;
    }}

    .carousel-nav {{
      display: inline-flex;
      gap: 8px;
    }}

    .carousel-btn {{
      width: 34px;
      height: 34px;
      border-radius: 50%;
      border: 1px solid var(--border);
      background: var(--white);
      color: var(--text);
      font-size: 0.95rem;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }}

    .carousel-btn:hover {{
      background: var(--sage);
      color: #FFFFFF;
      border-color: var(--sage);
    }}

    .filter-row {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin: 10px 0 20px;
    }}

    .chip {{
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--white);
      color: var(--text);
      font-size: 0.84rem;
      font-weight: 600;
    }}

    .chip.active {{
      background: var(--sage);
      color: #FFFFFF;
      border-color: var(--sage);
    }}

    .grid-3 {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 20px;
    }}

    @media (max-width: 960px) {{
      .grid-3 {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }}
    }}

    @media (max-width: 640px) {{
      .grid-3 {{
        grid-template-columns: minmax(0, 1fr);
      }}
    }}

    .carousel-wrap {{
      position: relative;
      width: 100%;
    }}

    .carousel-track {{
      display: flex;
      gap: 20px;
      overflow-x: auto;
      scroll-snap-type: x mandatory;
      scroll-behavior: smooth;
      padding-bottom: 10px;
      scrollbar-width: thin;
      scrollbar-color: var(--earth) transparent;
    }}

    .carousel-card {{
      flex: 0 0 calc((100% - 40px) / 3);
      scroll-snap-align: start;
    }}

    @media (max-width: 960px) {{
      .carousel-card {{
        flex: 0 0 calc((100% - 20px) / 2);
      }}
    }}

    @media (max-width: 640px) {{
      .carousel-card {{
        flex: 0 0 88%;
      }}
    }}

    .dish-card {{
      background: var(--card-bg);
      color: var(--text);
      border-radius: 14px;
      overflow: hidden;
      box-shadow: var(--shadow);
      display: flex;
      flex-direction: column;
      border: 1px solid rgba(0, 0, 0, 0.06);
    }}

    .dish-thumb {{
      width: 100%;
      aspect-ratio: 16 / 10;
      background: #DFD6C5;
      overflow: hidden;
    }}

    .dish-thumb img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .dish-body {{
      padding: 14px 16px 16px;
      display: flex;
      flex-direction: column;
      flex: 1;
      justify-content: space-between;
      gap: 10px;
    }}

    .loc-line {{
      font-size: 0.78rem;
      color: var(--muted);
      display: flex;
      align-items: center;
      gap: 4px;
    }}

    .dish-body h3 {{
      margin: 3px 0 4px;
      font-size: 1.04rem;
      color: var(--text);
    }}

    .rating-line {{
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--text);
      margin-bottom: 6px;
    }}

    .rating-star {{
      color: var(--gold);
    }}

    .dish-desc {{
      margin: 0;
      font-size: 0.84rem;
      color: var(--muted);
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}

    .dish-tags-line {{
      font-size: 0.78rem;
      color: var(--muted);
      margin-top: 6px;
    }}

    .btn-card {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      width: 100%;
      padding: 8px 14px;
      border-radius: 999px;
      border: 1px solid var(--sage);
      background: var(--white);
      color: var(--sage-dark);
      font-size: 0.82rem;
      font-weight: 700;
      transition: background 0.15s ease, color 0.15s ease;
    }}

    .btn-card:hover {{
      background: var(--sage);
      color: #FFFFFF;
    }}

    .detail-hero-band {{
      background: var(--sage);
      color: #FFFFFF;
      padding: 24px 0 32px;
    }}

    .back-pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      background: var(--cream);
      color: var(--text);
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 0.8rem;
      font-weight: 700;
      margin-bottom: 12px;
    }}

    .detail-hero-band h1 {{
      font-family: Georgia, "Times New Roman", serif;
      margin: 0 0 4px;
      font-size: clamp(1.5rem, 3vw, 2.1rem);
    }}

    .detail-sub {{
      font-size: 0.86rem;
      opacity: 0.88;
      margin-bottom: 18px;
    }}

    .detail-top-grid {{
      display: grid;
      grid-template-columns: 0.9fr 1.1fr;
      gap: 20px;
      align-items: stretch;
    }}

    @media (max-width: 820px) {{
      .detail-top-grid {{
        grid-template-columns: 1fr;
      }}
    }}

    .detail-photo {{
      border-radius: 14px;
      overflow: hidden;
      background: #D9D0BE;
      min-height: 240px;
    }}

    .detail-photo img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .detail-info-card {{
      background: var(--card-bg);
      color: var(--text);
      border-radius: 14px;
      padding: 20px;
      font-size: 0.9rem;
    }}

    .detail-info-card h3 {{
      margin: 0 0 4px;
      font-size: 0.95rem;
      color: var(--text);
    }}

    .detail-info-card p {{
      margin: 0 0 11px;
      color: var(--muted);
      font-size: 0.86rem;
    }}

    .earth-band {{
      background: var(--earth);
      color: #FFFFFF;
      padding: 26px 0 36px;
    }}

    .earth-band h2 {{
      font-family: Georgia, "Times New Roman", serif;
      font-size: 1.15rem;
      margin: 0 0 10px;
    }}

    .earth-box {{
      background: var(--card-bg);
      color: var(--text);
      border-radius: 12px;
      padding: 16px 18px;
      margin-bottom: 18px;
    }}

    .allergen-row {{
      display: grid;
      grid-template-columns: 1fr 1.6fr;
      gap: 16px;
      align-items: start;
    }}

    @media (max-width: 640px) {{
      .allergen-row {{
        grid-template-columns: 1fr;
      }}
    }}

    .allergen-label {{
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--text);
      margin-bottom: 4px;
    }}

    .allergen-val {{
      font-size: 0.84rem;
      color: var(--muted);
    }}

    .allergen-pill {{
      display: inline-block;
      padding: 3px 10px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--white);
      color: var(--text);
      font-size: 0.76rem;
      margin: 2px 4px 2px 0;
    }}

    .allergen-footnote {{
      margin-top: 10px;
      padding-top: 8px;
      border-top: 1px solid rgba(0, 0, 0, 0.06);
      font-size: 0.74rem;
      color: var(--muted);
    }}

    .bedah-sub {{
      font-size: 0.8rem;
      color: var(--muted);
      margin-bottom: 10px;
    }}

    .parts {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin: 8px 0 10px;
    }}

    .part {{
      padding: 6px 14px;
      border-radius: 999px;
      border: 1px solid #C9D1C7;
      background: #E9EEE8;
      color: var(--sage-dark);
      font-size: 0.8rem;
      font-weight: 700;
      cursor: pointer;
    }}

    .part.on, .part:hover {{
      background: var(--sage);
      color: #FFFFFF;
      border-color: var(--sage);
    }}

    #explain {{
      margin-top: 8px;
      padding-top: 8px;
      border-top: 1px solid rgba(0, 0, 0, 0.06);
      font-size: 0.84rem;
      color: var(--text);
    }}

    .score-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 10px;
      margin: 12px 0;
    }}

    .score-item {{
      background: var(--white);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 12px;
      font-size: 0.85rem;
    }}

    footer {{
      margin-top: auto;
      width: 100%;
      background: var(--charcoal);
      color: #D6D2C9;
      padding: 28px 0 34px;
      font-size: 0.84rem;
    }}

    .foot-inner {{
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
    }}

    .ai-fab {{
      position: fixed;
      right: 20px;
      bottom: 20px;
      z-index: 80;
      background: var(--sage-dark);
      color: #FFFFFF;
      border: 2px solid var(--gold);
      border-radius: 999px;
      padding: 11px 18px;
      font-weight: 800;
      font-size: 0.9rem;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.28);
      cursor: pointer;
    }}

    .ai-drawer {{
      display: none;
      position: fixed;
      right: 20px;
      bottom: 74px;
      width: 370px;
      max-width: calc(100vw - 24px);
      max-height: 75vh;
      background: var(--white);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 14px;
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.24);
      z-index: 90;
      flex-direction: column;
      overflow: hidden;
    }}

    .ai-drawer.open {{
      display: flex;
    }}

    @media (max-width: 640px) {{
      .ai-drawer {{
        right: 0;
        bottom: 0;
        width: 100vw;
        max-width: 100vw;
        max-height: 85vh;
        border-radius: 16px 16px 0 0;
      }}
    }}

    .ai-head {{
      background: var(--sage);
      color: #FFFFFF;
      padding: 12px 14px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-weight: 700;
    }}

    .ai-close {{
      background: transparent;
      border: none;
      color: #FFFFFF;
      font-size: 1.2rem;
      cursor: pointer;
    }}

    .ai-msgs {{
      padding: 12px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 8px;
      flex: 1;
      font-size: 0.88rem;
    }}

    .ai-msg {{
      padding: 9px 12px;
      border-radius: 10px;
      max-width: 90%;
      white-space: pre-wrap;
    }}

    .ai-msg.bot {{
      background: var(--cream);
      align-self: flex-start;
    }}

    .ai-msg.user {{
      background: var(--sage);
      color: #FFFFFF;
      align-self: flex-end;
    }}

    .ai-disc {{
      font-size: 0.74rem;
      color: var(--muted);
      padding: 0 12px 8px;
    }}

    .ai-form {{
      display: flex;
      gap: 6px;
      padding: 10px 12px;
      border-top: 1px solid var(--border);
      background: var(--white);
    }}

    .ai-form input {{
      flex: 1;
      min-width: 0;
      padding: 8px 10px;
      border: 1px solid var(--border);
      border-radius: 999px;
      font-size: 0.88rem;
    }}
  </style>
  {extra_head}
</head>
<body class="{esc(body_class)}">
  {navbar_html}
  {body_html}
  <footer>
    <div class="container foot-inner">
      <div>
        <div class="brand" style="margin-bottom:6px;"><span class="brand-dot">RN</span> Rasa Nusantara</div>
        <div>{foot_text}</div>
      </div>
      <div>&copy; 2026 Rasa Nusantara</div>
    </div>
  </footer>

  <button type="button" class="ai-fab" id="aiToggle" aria-expanded="false" aria-controls="aiDrawer">{esc(ai_btn_label)}</button>
  <aside class="ai-drawer" id="aiDrawer" aria-label="{esc(ai_title)}">
    <div class="ai-head">
      <span>{esc(ai_title)}</span>
      <button type="button" class="ai-close" id="aiClose" aria-label="Close">&times;</button>
    </div>
    <div class="ai-msgs" id="aiMsgs">
      <div class="ai-msg bot">{esc(ai_welcome)}</div>
    </div>
    <div class="ai-disc">{esc(ai_disclaimer)}</div>
    <form class="ai-form" id="aiForm">
      <input type="text" id="aiInput" maxlength="500" placeholder="{esc(ai_placeholder)}" required>
      <button type="submit" class="btn-sage">{esc(ai_send)}</button>
    </form>
  </aside>

  <script>
    (function() {{
      const drawer = document.getElementById("aiDrawer");
      const toggle = document.getElementById("aiToggle");
      const closeBtn = document.getElementById("aiClose");
      const form = document.getElementById("aiForm");
      const input = document.getElementById("aiInput");
      const msgs = document.getElementById("aiMsgs");
      const lang = {json.dumps(code)};

      function setOpen(open) {{
        drawer.classList.toggle("open", open);
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
        if (open) input.focus();
      }}

      toggle.addEventListener("click", () => setOpen(!drawer.classList.contains("open")));
      closeBtn.addEventListener("click", () => setOpen(false));
      document.addEventListener("keydown", (e) => {{
        if (e.key === "Escape" && drawer.classList.contains("open")) setOpen(false);
      }});

      form.addEventListener("submit", async (e) => {{
        e.preventDefault();
        const text = input.value.trim();
        if (!text) return;

        const uDiv = document.createElement("div");
        uDiv.className = "ai-msg user";
        uDiv.textContent = text;
        msgs.appendChild(uDiv);
        input.value = "";
        msgs.scrollTop = msgs.scrollHeight;

        const bDiv = document.createElement("div");
        bDiv.className = "ai-msg bot";
        bDiv.textContent = lang === "id" ? "Sedang berpikir..." : "Thinking...";
        msgs.appendChild(bDiv);
        msgs.scrollTop = msgs.scrollHeight;

        try {{
          const res = await fetch("/api/chat", {{
            method: "POST",
            headers: {{ "Content-Type": "application/json" }},
            body: JSON.stringify({{ message: text, lang: lang }})
          }});
          const data = await res.json();
          bDiv.textContent = data.reply || (lang === "id" ? "Tidak ada respons." : "No response.");
        }} catch (_) {{
          bDiv.textContent = lang === "id" ? "Gagal menghubungi server." : "Failed to reach server.";
        }}
        msgs.scrollTop = msgs.scrollHeight;
      }});
    }})();
  </script>
</body>
</html>
"""
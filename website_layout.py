import json
from pathlib import Path

from data import UI
from helpers import esc, norm_lang, tr

# Ikon tab browser: lingkaran RN, tanpa gambar (SVG inline, tidak butuh file tambahan).
FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Ccircle cx='32' cy='32' r='32' fill='%23C96B4B'/%3E"
    "%3Ctext x='32' y='33' text-anchor='middle' dominant-baseline='central' "
    "font-family='Arial,Helvetica,sans-serif' font-size='28' font-weight='800' fill='%23FFFFFF'%3ERN%3C/text%3E"
    "%3C/svg%3E"
)

LAYOUT_CSS = "\n" + (Path(__file__).resolve().parent / "templates" / "layout.css").read_text(encoding="utf-8") + "\n  "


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
        "Hi! Ask me anything about Indonesian dishes, flavor profiles, or spice levels."
        if code == "en"
        else "Halo! Tanya apa saja tentang kuliner Indonesia, profil rasa, atau tingkat pedas."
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
  <link rel="icon" type="image/svg+xml" href="{FAVICON}">
  <style>{LAYOUT_CSS}</style>
  {extra_head}
</head>
<body class="{esc(body_class)}">
  {navbar_html}
  {body_html}
  <footer>
    <div class="container foot-inner">
      <div>
        <a class="brand" href="/?lang={code}" style="margin-bottom:6px;"><span class="brand-dot">RN</span> Rasa Nusantara</a>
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
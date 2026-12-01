"""Fungsi bantu, CSS, dan pengambilan foto dari folder static/."""
import html
import os
from urllib.parse import quote

STATIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
LANGS = ("id", "en")
IMG_EXT = (".jpg", ".jpeg", ".png", ".webp")

CSS = """:root{--bg:#f5f1e8;--ink:#2b2a26;--muted:#6f6b60;--green:#4a5a45;--sage:#e8ebdf;--card:#fffdf8;--accent:#c4552d}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:'Lora',Georgia,serif;line-height:1.55}
a{color:inherit;text-decoration:none}.wrap{max-width:1100px;margin:0 auto;padding:0 24px}
nav{display:flex;align-items:center;gap:24px;padding:16px 24px;border-bottom:1px solid #e3ddcc}
nav .brand{font-weight:700;font-size:18px;margin-right:auto}nav .link{color:var(--muted);font-size:14px}
.lang{display:flex;gap:4px}.lang a{padding:4px 12px;border-radius:99px;font-size:13px;background:#fff;border:1px solid #ddd6c4}
.lang a.on{background:var(--green);color:#fff;border-color:var(--green)}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;padding:56px 0}
h1{font-size:40px;line-height:1.15;margin:0 0 12px}h2{font-size:24px;margin:32px 0 16px}.sub{color:var(--muted)}
form.search{display:flex;gap:8px;background:#fff;padding:6px;border-radius:12px;border:1px solid #e3ddcc;margin-top:24px}
form.search input{flex:1;border:0;padding:10px;font:inherit;background:none;outline:none}
.btn{background:var(--green);color:#fff;border:0;border-radius:8px;padding:10px 18px;font:inherit;cursor:pointer;display:block;text-align:center}
.photo{border-radius:16px;background:#d9c08a center/cover;min-height:240px;display:flex;align-items:center;justify-content:center}
.photo svg{width:45%;opacity:.9}
.band{background:var(--sage);padding:40px 0;text-align:center}.band h2{margin-top:0}
.chips{display:flex;gap:8px;flex-wrap:wrap}.band .chips{justify-content:center}
.chip{padding:6px 14px;border-radius:99px;background:#fff;border:1px solid #ddd6c4;font-size:13px}.chip.on{background:var(--green);color:#fff}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:var(--card);border-radius:14px;overflow:hidden;border:1px solid #eae3d2;display:flex;flex-direction:column}
.card .photo{border-radius:0;min-height:170px}.card .body{padding:16px;display:flex;flex-direction:column;gap:6px;flex:1}
.card .btn{margin-top:auto}.tag{font-size:12px;color:var(--accent)}
.detail{display:grid;grid-template-columns:1fr 1fr;gap:40px;padding:40px 0}.detail .photo{min-height:340px}
dt{font-weight:700;margin-top:14px}dd{margin:0;color:var(--muted)}
.bedah{background:var(--sage);border-radius:16px;padding:24px;margin-bottom:32px}.bedah h2{margin-top:0}
.parts{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px 0}
.part{background:#fff;border:1px solid #ddd6c4;border-radius:10px;padding:10px;font:inherit;cursor:pointer}
.part.on{background:var(--green);color:#fff;border-color:var(--green)}
#explain{background:#fff;border-radius:10px;padding:16px;color:var(--muted)}
footer{background:#2a2b27;color:#cfcbbd;padding:32px 0;margin-top:48px;font-size:14px}
@media(max-width:760px){.hero,.detail,.grid{grid-template-columns:1fr}.parts{grid-template-columns:1fr 1fr}}"""

BOWL = ('<svg viewBox="0 0 120 80" fill="none"><path d="M10 34h100c0 26-20 40-50 40S10 60 10 34z" fill="#f6efe0"/>'
        '<ellipse cx="60" cy="34" rx="50" ry="9" fill="#e9c46a"/><circle cx="45" cy="33" r="5" fill="#c4552d"/>'
        '<circle cx="66" cy="35" r="4" fill="#6a994e"/><circle cx="80" cy="32" r="4" fill="#c4552d"/></svg>')


def tr(lang, pair):
    return pair[LANGS.index(lang)]


def esc(text):
    return html.escape(str(text), quote=True)


def find_image(slug):
    """Cocokkan nama file tanpa peduli huruf besar/kecil dan ekstensi."""
    if os.path.isdir(STATIC):
        for name in os.listdir(STATIC):
            stem, ext = os.path.splitext(name)
            if stem.lower() == slug and ext.lower() in IMG_EXT:
                return name
    return None


def photo(slug):
    name = find_image(slug)
    if name:
        return f'<div class="photo" style="background-image:url(/static/{quote(name)})"></div>'
    return f'<div class="photo">{BOWL}</div>'

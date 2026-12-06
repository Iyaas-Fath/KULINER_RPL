from data import UI
from helpers import esc, norm_lang, tr


class FoodExplorer:
    """Bedah Makanan (FR3): klik komponen untuk melihat penjelasan bahan dan fungsinya."""

    def render(self, lang, dish):
        code = norm_lang(lang)
        parts = tr(code, dish.get("parts") or [])
        fallback_items = []
        for ing in (dish.get("ingredients") or [])[:5]:
            fallback_items.append((str(ing), ""))

        items = parts if parts else fallback_items
        buttons = "".join(
            f'<button type="button" class="part" data-i="{i}" aria-pressed="false">{esc(n)}</button>'
            for i, (n, _) in enumerate(items)
        )
        texts = [
            f"<b>{esc(n)}</b>" + (f"<br>{esc(d)}" if d else "")
            for n, d in items
        ]
        js_items = [
            t.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
            for t in texts
        ]
        js_array = "[" + ",".join(f'"{t}"' for t in js_items) + "]"
        title_txt = esc(tr(code, UI["bedah"]))
        sub_txt = esc(tr(code, UI["bedah_sub"]))
        hint_txt = esc(tr(code, UI["hint"]))

        return (
            f'<section class="bedah" aria-label="{title_txt}">'
            f"<h2>{title_txt}</h2>"
            f'<p class="sub">{sub_txt}</p>'
            f'<div class="parts" role="group" aria-label="{title_txt}">{buttons}</div>'
            f'<div id="explain" role="status" aria-live="polite">{hint_txt}</div>'
            f"</section>"
            f"<script>(function(){{"
            f"const T={js_array};"
            f'const btns=Array.from(document.querySelectorAll(".bedah .part"));'
            f'const box=document.getElementById("explain");'
            f'const defaultHint={hint_txt!r};'
            f"function clearSelection(){{"
            f'btns.forEach(x=>{{x.classList.remove("on");x.setAttribute("aria-pressed","false");}});'
            f'if(box)box.innerHTML=defaultHint;'
            f"}}"
            f"btns.forEach(b=>b.addEventListener('click',()=>{{"
            f"const isActive=b.classList.contains('on');"
            f"clearSelection();"
            f"if(!isActive){{"
            f"b.classList.add('on');b.setAttribute('aria-pressed','true');"
            f"const idx=Number(b.dataset.i);if(box&&T[idx]!==undefined)box.innerHTML=T[idx];"
            f"}}}}));"
            f"document.addEventListener('keydown',(e)=>{{if(e.key==='Escape')clearSelection();}});"
            f"}})();</script>"
        )
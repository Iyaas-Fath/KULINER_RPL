from data import UI
from helpers import esc, tr


class FoodExplorer:
    """Bedah Makanan: klik komponen untuk melihat penjelasan bahan dan fungsinya."""

    def render(self, lang, dish):
        parts = tr(lang, dish["parts"])
        buttons = "".join(f'<button class="part" data-i="{i}">{esc(n)}</button>' for i, (n, _) in enumerate(parts))
        texts = [f"<b>{esc(n)}</b><br>{esc(d)}" for n, d in parts]
        js = "[" + ",".join('"' + t.replace('"', '\\"') + '"' for t in texts) + "]"
        return (f'<div class="bedah"><h2>{tr(lang, UI["bedah"])}</h2><p class="sub">{tr(lang, UI["bedah_sub"])}</p>'
                f'<div class="parts">{buttons}</div><div id="explain">{tr(lang, UI["hint"])}</div></div>'
                f'<script>const T={js};document.querySelectorAll(".part").forEach(b=>b.onclick=()=>{{'
                'document.querySelectorAll(".part").forEach(x=>x.classList.remove("on"));b.classList.add("on");'
                'document.getElementById("explain").innerHTML=T[b.dataset.i];}});</script>')

from data import DISHES, UI
from helpers import esc, photo, tr
from search_bar import SearchBar


class HeroSection:
    def __init__(self):
        self.search = SearchBar()

    def render(self, lang, q=""):
        regions = "".join(f'<span class="chip">{esc(r)}</span>' for r in sorted({tr(lang, d["region"]) for d in DISHES}))
        return (f'<div class="wrap"><div class="hero"><div><h1>{tr(lang, UI["title"])}</h1>'
                f'<p class="sub">{tr(lang, UI["sub"])}</p>{self.search.render(lang, q)}</div>{photo("hero")}</div></div>'
                f'<section class="band"><div class="wrap"><h2>{tr(lang, UI["region"])}</h2><div class="chips">{regions}</div></div></section>')

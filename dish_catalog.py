from data import DISHES, UI
from dish_card import DishCard
from helpers import esc, tr
from search_bar import SearchBar


class DishCatalog:
    def __init__(self):
        self.card = DishCard()

    def render(self, lang, q=""):
        found = [d for d in DISHES if SearchBar.matches(d, lang, q)]
        cards = "".join(self.card.render(d, lang) for d in found) or f'<p>{tr(lang, UI["none"])}</p>'
        cats = "".join(f'<span class="chip {"on" if i == 0 else ""}">{esc(c)}</span>' for i, c in enumerate(tr(lang, UI["cats"])))
        return (f'<div class="wrap" id="menu"><h2>{tr(lang, UI["cat"])}</h2><div class="chips">{cats}</div>'
                f'<h2>{tr(lang, UI["pop"])}</h2><div class="grid">{cards}</div></div>')

    def others(self, lang, slug):
        return "".join(self.card.render(d, lang) for d in DISHES if d["slug"] != slug)

from data import DISHES, UI
from dish_card import DishCard
from helpers import esc, tr
from search_bar import SearchBar


class DishCatalog:
    def __init__(self, dishes=None):
        self.card = DishCard()
        self.dishes = dishes if dishes is not None else DISHES

    def _get_dishes(self, dishes=None):
        if dishes is not None:
            return dishes
        return self.dishes

    def render(self, lang, q="", dishes=None):
        items = self._get_dishes(dishes)
        found = [d for d in items if SearchBar.matches(d, lang, q)]
        cards = "".join(self.card.render(d, lang) for d in found) or f'<p>{tr(lang, UI["none"])}</p>'
        cats = "".join(
            f'<span class="chip {"on" if i == 0 else ""}">{esc(c)}</span>'
            for i, c in enumerate(tr(lang, UI["cats"]))
        )
        return (
            f'<div class="wrap" id="menu"><h2>{tr(lang, UI["cat"])}</h2><div class="chips">{cats}</div>'
            f'<h2>{tr(lang, UI["pop"])}</h2><div class="grid">{cards}</div></div>'
        )

    def others(self, lang, slug, dishes=None):
        items = self._get_dishes(dishes)
        return "".join(self.card.render(d, lang) for d in items if d["slug"] != slug)
from data import UI
from dish_catalog import DishCatalog
from food_explorer import FoodExplorer
from helpers import esc, photo, tr


class DishDetail:
    def __init__(self):
        self.explorer = FoodExplorer()
        self.catalog = DishCatalog()

    def render(self, lang, dish):
        row = lambda key, val: f'<dt>{tr(lang, UI[key])}</dt><dd>{esc(val)}</dd>'
        info = (row("story", tr(lang, dish["story"])) + row("ings", ", ".join(tr(lang, dish["ings"])))
                + row("flavor", tr(lang, dish["flavor"])) + row("spice", tr(lang, dish["spice"]))
                + row("pair", tr(lang, dish["pair"])))
        return (f'<div class="wrap"><div class="detail">{photo(dish["slug"])}<div>'
                f'<span class="tag">{esc(tr(lang, dish["region"]))}</span><h1>{esc(dish["name"])}</h1>'
                f'<span>★ {dish["rating"]}</span><dl>{info}</dl></div></div>{self.explorer.render(lang, dish)}'
                f'<a class="btn" style="display:inline-block" href="/?lang={lang}">{tr(lang, UI["back"])}</a>'
                f'<h2>{tr(lang, UI["other"])}</h2><div class="grid">{self.catalog.others(lang, dish["slug"])}</div></div>')

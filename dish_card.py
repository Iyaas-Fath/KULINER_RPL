from data import UI
from helpers import esc, photo, tr


class DishCard:
    def render(self, dish, lang):
        return (f'<article class="card">{photo(dish["slug"])}<div class="body">'
                f'<span class="tag">{esc(tr(lang, dish["region"]))}</span><strong>{esc(dish["name"])}</strong>'
                f'<span>★ {dish["rating"]}</span><small>{esc(tr(lang, dish["story"]))}</small>'
                f'<a class="btn" href="/dish/{dish["slug"]}?lang={lang}">{tr(lang, UI["detail"])}</a></div></article>')

from data import UI
from helpers import esc, tr


class SearchBar:
    def render(self, lang, q=""):
        return (f'<form class="search" action="/"><input type="hidden" name="lang" value="{lang}">'
                f'<input name="q" value="{esc(q)}" placeholder="{tr(lang, UI["ph"])}">'
                f'<button class="btn">{tr(lang, UI["go"])}</button></form>')

    @staticmethod
    def matches(dish, lang, q):
        text = " ".join([dish["name"], tr(lang, dish["region"]), *tr(lang, dish["ings"])])
        return q.lower() in text.lower()

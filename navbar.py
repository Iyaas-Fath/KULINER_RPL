from data import UI
from helpers import LANGS, tr


class Navbar:
    def render(self, lang, path):
        switch = "".join(f'<a class="{"on" if c == lang else ""}" href="{path}?lang={c}">{c.upper()}</a>' for c in LANGS)
        return (f'<nav><a class="brand" href="/?lang={lang}">Rasa Nusantara</a>'
                f'<a class="link" href="/?lang={lang}">{tr(lang, UI["home"])}</a>'
                f'<a class="link" href="/?lang={lang}#menu">{tr(lang, UI["menu"])}</a><div class="lang">{switch}</div></nav>')

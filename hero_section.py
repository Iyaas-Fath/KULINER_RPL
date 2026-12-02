from data import DISHES, UI
from helpers import esc, home_link, photo, tr


class HeroSection:
    def render_search_bar(self, lang, query):
        return (
            f'<form class="search" action="/"><input type="hidden" name="lang" value="{lang}">'
            f'<input name="q" value="{esc(query)}" placeholder="{tr(lang, UI["ph"])}">'
            f'<button class="btn">{tr(lang, UI["go"])}</button></form>'
        )

    def render_region_chips(self, lang, selected_region, query, category):
        """Klik chip untuk memfilter hidangan; klik lagi chip yang aktif untuk membatalkan."""
        chips = []
        for region in sorted({tr(lang, dish["region"]) for dish in DISHES}):
            is_selected = region == selected_region
            link = home_link(lang, q=query, region="" if is_selected else region, category=category)
            chips.append(
                f'<a class="chip{" on" if is_selected else ""}" href="{link}">{esc(region)}</a>'
            )
        return "".join(chips)

    def render(self, lang, query="", selected_region="", category=""):
        region_chips = self.render_region_chips(lang, selected_region, query, category)
        return (
            f'<div class="wrap"><div class="hero"><div><h1>{tr(lang, UI["title"])}</h1>'
            f'<p class="sub">{tr(lang, UI["sub"])}</p>{self.render_search_bar(lang, query)}</div>'
            f'{photo("hero", "Rasa Nusantara")}</div></div>'
            f'<section class="band"><div class="wrap"><h2>{tr(lang, UI["region"])}</h2>'
            f'<div class="chips">{region_chips}</div></div></section>'
        )

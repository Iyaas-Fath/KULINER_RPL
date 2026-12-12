from urllib.parse import parse_qs, urlencode, urlparse
from data import UI
from helpers import esc, norm_lang, tr


def _url_with_lang(current_path: str, target_lang: str) -> str:
    parsed = urlparse(current_path or "/")
    params = {k: v[-1] for k, v in parse_qs(parsed.query).items() if v}
    params["lang"] = norm_lang(target_lang)
    query = urlencode(params)
    return f"{parsed.path or '/'}?{query}"


def render_food_select(code: str, selected: str, select_id: str = "") -> str:
    sel = (selected or "").strip().lower()
    opts = [f'<option value=""{" selected" if not sel else ""}>{esc(tr(code, UI["food_all"]))}</option>']
    for value, lbl_id, lbl_en in UI["food_opts"]:
        label = lbl_id if code == "id" else lbl_en
        mark = " selected" if sel == value else ""
        opts.append(f'<option value="{value}"{mark}>{esc(label)}</option>')
    id_attr = f' id="{select_id}"' if select_id else ""
    return f'<select name="food" class="food-select"{id_attr} onchange="this.form.submit()" aria-label="{esc(tr(code, UI["food_label"]))}">{"".join(opts)}</select>'


def render_navbar(
    lang: str,
    current_path: str = "/",
    active_page: str = "home",
    search_query: str = "",
    show_search: bool = False,
    food: str = "",
) -> str:
    code = norm_lang(lang)
    home_lbl = esc(tr(code, UI["home"]))
    menu_lbl = esc(tr(code, UI["menu"]))
    tm_lbl = "Taste Matcher"

    id_href = esc(_url_with_lang(current_path, "id"))
    en_href = esc(_url_with_lang(current_path, "en"))

    def cls(name: str) -> str:
        return ' class="active"' if active_page == name else ""

    search_box = ""
    if show_search:
        search_box = (
            f'<form class="nav-search" method="get" action="/menu">'
            f'<input type="hidden" name="lang" value="{code}">'
            f'{render_food_select(code, food, "foodSelectNav")}'
            f"</form>"
        )

    return f"""
    <header class="navbar">
      <div class="container nav-inner">
        <div style="display:flex;align-items:center;gap:18px;flex-wrap:wrap;">
          <a class="brand" href="/?lang={code}"><span class="brand-dot">RN</span> Rasa Nusantara</a>
          <nav class="nav-links" aria-label="Primary Navigation">
            <a href="/?lang={code}"{cls("home")}>{home_lbl}</a>
            <a href="/menu?lang={code}"{cls("menu")}>{menu_lbl}</a>
            <a href="/taste-matcher?lang={code}"{cls("taste")}>{tm_lbl}</a>
          </nav>
        </div>
        {search_box}
        <div class="lang-switch" role="group" aria-label="Language Switcher">
          <a href="{id_href}" class="{"active" if code == "id" else ""}">ID</a>
          <a href="{en_href}" class="{"active" if code == "en" else ""}">EN</a>
        </div>
      </div>
    </header>
    """
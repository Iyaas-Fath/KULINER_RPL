from data import UI
from helpers import CSS, tr
from navbar import Navbar


class WebsiteLayout:
    def __init__(self):
        self.navbar = Navbar()

    def render(self, lang, body, path):
        return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Rasa Nusantara</title>'
                '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@400;700&display=swap" rel="stylesheet">'
                f'<style>{CSS}</style></head><body>{self.navbar.render(lang, path)}{body}'
                f'<footer><div class="wrap">Rasa Nusantara - {tr(lang, UI["foot"])}</div></footer></body></html>')

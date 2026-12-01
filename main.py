"""Rasa Nusantara - FR1 multi-bahasa, FR2 katalog & detail, FR3 bedah makanan.

Jalankan: python main.py, lalu buka http://localhost:8000
"""
import mimetypes
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from data import DISHES
from dish_catalog import DishCatalog
from dish_detail import DishDetail
from helpers import LANGS, STATIC, find_image
from hero_section import HeroSection
from website_layout import WebsiteLayout


class main(BaseHTTPRequestHandler):
    layout = WebsiteLayout()
    hero = HeroSection()
    catalog = DishCatalog()
    detail = DishDetail()

    def send(self, code, content, ctype="text/html; charset=utf-8"):
        data = content if isinstance(content, bytes) else content.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlparse(self.path)
        query = parse_qs(url.query)
        lang = query.get("lang", ["id"])[0]
        lang = lang if lang in LANGS else "id"
        if url.path == "/":
            q = query.get("q", [""])[0].strip()
            self.send(200, self.layout.render(lang, self.hero.render(lang, q) + self.catalog.render(lang, q), "/"))
        elif url.path.startswith("/dish/"):
            slug = url.path[len("/dish/"):]
            dish = next((d for d in DISHES if d["slug"] == slug), None)
            if dish:
                self.send(200, self.layout.render(lang, self.detail.render(lang, dish), url.path))
            else:
                self.send(404, "Not found")
        elif url.path.startswith("/static/"):
            # basename mencegah akses file di luar folder static.
            path = os.path.join(STATIC, os.path.basename(url.path))
            if os.path.isfile(path):
                with open(path, "rb") as f:
                    self.send(200, f.read(), mimetypes.guess_type(path)[0] or "application/octet-stream")
            else:
                self.send(404, "Not found")
        else:
            self.send(404, "Not found")

    def log_message(self, fmt, *args):
        pass

    @staticmethod
    def run(host="localhost", port=8000):
        os.makedirs(STATIC, exist_ok=True)
        missing = [s for s in ["hero"] + [d["slug"] for d in DISHES] if not find_image(s)]
        if missing:
            print("Foto belum ada di static/:", ", ".join(missing))
        server = HTTPServer((host, port), main)
        print(f"Rasa Nusantara berjalan di http://{host}:{port} (Ctrl+C untuk berhenti)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            server.server_close()


if __name__ == "__main__":
    main.run()

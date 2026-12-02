"""Rasa Nusantara - FR1 sampai FR5.

Jalankan: python main.py, lalu buka http://localhost:8000
Untuk chatbot (FR5): set GROQ_API_KEY sebelum menjalankan.
"""
import gzip
import json
import mimetypes
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from chat_assistant import ChatAssistant
from data import DISHES
from dish_catalog import DishCatalog
from dish_detail import DishDetail
from helpers import LANGS, STATIC, find_image
from hero_section import HeroSection
from taste_matcher import TasteMatcher
from website_layout import WebsiteLayout

HOST = "localhost"
PORT = 8000
MAX_REQUEST_BODY_BYTES = 10_000
DISH_PATH_PREFIX = "/dish/"
STATIC_PATH_PREFIX = "/static/"
STATIC_CACHE_CONTROL = "public, max-age=3600"
MIN_GZIP_BYTES = 1024
COMPRESSIBLE_TYPES = ("text/", "application/json")


class Main(BaseHTTPRequestHandler):
    chat_assistant = ChatAssistant()
    layout = WebsiteLayout(chat_assistant)
    hero = HeroSection()
    catalog = DishCatalog()
    detail = DishDetail(catalog)
    matcher = TasteMatcher()

    def send_body(self, status, content, content_type, cache_control=None):
        data = content if isinstance(content, bytes) else content.encode("utf-8")
        should_compress = (
            len(data) >= MIN_GZIP_BYTES
            and content_type.startswith(COMPRESSIBLE_TYPES)
            and "gzip" in self.headers.get("Accept-Encoding", "")
        )
        if should_compress:
            data = gzip.compress(data)
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        if should_compress:
            self.send_header("Content-Encoding", "gzip")
        if cache_control:
            self.send_header("Cache-Control", cache_control)
        self.end_headers()
        self.wfile.write(data)

    def send_html(self, status, content):
        self.send_body(status, content, "text/html; charset=utf-8")

    def send_json(self, status, payload):
        self.send_body(status, json.dumps(payload), "application/json; charset=utf-8")

    @staticmethod
    def pick_language(raw_lang):
        return raw_lang if raw_lang in LANGS else "id"

    def serve_static(self, request_path):
        # basename mencegah akses file di luar folder static.
        file_path = os.path.join(STATIC, os.path.basename(request_path))
        if not os.path.isfile(file_path):
            return self.send_html(HTTPStatus.NOT_FOUND, "Not found")
        with open(file_path, "rb") as image_file:
            content_type = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
            self.send_body(HTTPStatus.OK, image_file.read(), content_type, STATIC_CACHE_CONTROL)

    def do_GET(self):
        url = urlparse(self.path)
        query = parse_qs(url.query)
        lang = self.pick_language(query.get("lang", ["id"])[0])

        if url.path == "/":
            search_text = query.get("q", [""])[0].strip()
            region = query.get("region", [""])[0].strip()
            category = query.get("category", [""])[0].strip()
            body = (self.hero.render(lang, search_text, region, category)
                    + self.catalog.render(lang, search_text, region, category))
            return self.send_html(HTTPStatus.OK, self.layout.render(lang, body, url.path))
        if url.path == "/taste-matcher":
            return self.send_html(HTTPStatus.OK, self.layout.render(lang, self.matcher.render(lang, query), url.path))
        if url.path.startswith(DISH_PATH_PREFIX):
            slug = url.path[len(DISH_PATH_PREFIX):]
            dish = next((item for item in DISHES if item["slug"] == slug), None)
            if dish:
                return self.send_html(HTTPStatus.OK, self.layout.render(lang, self.detail.render(lang, dish), url.path))
        if url.path.startswith(STATIC_PATH_PREFIX):
            return self.serve_static(url.path[len(STATIC_PATH_PREFIX):])
        self.send_html(HTTPStatus.NOT_FOUND, "Not found")

    def do_POST(self):
        if urlparse(self.path).path != "/api/chat":
            return self.send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
        length = int(self.headers.get("Content-Length") or 0)
        if not 0 < length <= MAX_REQUEST_BODY_BYTES:
            return self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid request size"})
        try:
            payload = json.loads(self.rfile.read(length))
        except ValueError:
            return self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON"})
        if not isinstance(payload, dict):
            return self.send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON"})
        status, response = self.chat_assistant.ask(
            payload.get("message"), self.pick_language(payload.get("lang")), payload.get("history"))
        self.send_json(status, response)

    def log_message(self, format, *args):
        pass

    @staticmethod
    def run(host=HOST, port=PORT):
        os.makedirs(STATIC, exist_ok=True)
        missing_photos = [slug for slug in ["hero", *(dish["slug"] for dish in DISHES)] if not find_image(slug)]
        if missing_photos:
            print("Foto belum ada di static/:", ", ".join(missing_photos))
        if not os.environ.get("GROQ_API_KEY"):
            print("GROQ_API_KEY belum diatur: chatbot (FR5) belum aktif.")
        # Threading: chat ke Groq bisa lama dan tidak boleh memblokir halaman lain.
        server = ThreadingHTTPServer((host, port), Main)
        print(f"Rasa Nusantara berjalan di http://{host}:{port} (Ctrl+C untuk berhenti)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            server.server_close()


if __name__ == "__main__":
    Main.run()

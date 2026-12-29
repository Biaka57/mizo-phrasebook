"""Local Mizo and English phrase search, using only the standard library."""
import json
import unicodedata
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).parent
PAIRS = json.loads((ROOT / "phrases.json").read_text(encoding="utf-8"))


def fold(text):
    chars = unicodedata.normalize("NFD", text.casefold())
    return " ".join("".join(c for c in chars if not unicodedata.combining(c)
                            and c not in "'’?.!," ).split())


def search(query):
    term = fold(query)
    if query.strip() and not term:
        return []
    return [{"mizo": mz, "english": en} for mz, en in PAIRS
            if term in fold(mz) or term in fold(en)]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            body = (ROOT / "index.html").read_bytes()
            mime = "text/html"
        elif url.path == "/phrases.json":
            body = json.dumps(PAIRS, ensure_ascii=False).encode()
            mime = "application/json"
        elif url.path == "/api/search":
            query = parse_qs(url.query).get("q", [""])[0]
            body = json.dumps(search(query), ensure_ascii=False).encode()
            mime = "application/json"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), Handler) as server:
        print("Open http://127.0.0.1:8000")
        server.serve_forever()

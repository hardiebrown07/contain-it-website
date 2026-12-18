#!/usr/bin/env python3
"""Local preview server. Serves /storages from storages.html, matching the clean URLs used in production."""
import http.server
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def translate_path(self, path):
        clean = path.split("?")[0].split("#")[0]
        if clean != "/" and not os.path.splitext(clean)[1]:
            candidate = os.path.join(ROOT, clean.strip("/") + ".html")
            if os.path.isfile(candidate):
                path = clean + ".html"
        return super().translate_path(path)


if __name__ == "__main__":
    print(f"Serving on http://localhost:{PORT}")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()

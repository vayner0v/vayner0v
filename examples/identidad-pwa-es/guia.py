"""Ejercicio local para inspeccionar manifiestos con Chrome. Requiere Python 3."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


PAGES = {
    "/": ("Guía de barrio", "/compartido.webmanifest"),
    "/fichas/plaza": ("Ficha de la plaza", "/compartido.webmanifest"),
    "/fichas/teatro": ("Ficha del teatro", "/compartido.webmanifest"),
    "/mapa/": ("Mapa del barrio", "/mapa.webmanifest"),
    "/agenda/": ("Agenda del barrio", "/agenda.webmanifest"),
}

COMMON = {"name": "Guía de barrio", "display": "standalone", "scope": "/"}
MANIFESTS = {
    "/compartido.webmanifest": {**COMMON, "start_url": "/"},
    "/mapa.webmanifest": {**COMMON, "id": "/", "start_url": "/mapa/"},
    "/agenda.webmanifest": {**COMMON, "id": "/", "start_url": "/agenda/"},
}


class GuideHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in MANIFESTS:
            self.respond("application/manifest+json", json.dumps(MANIFESTS[self.path]))
        elif self.path in PAGES:
            title, manifest = PAGES[self.path]
            links = "".join(
                f'<li><a href="{path}">{name}</a></li>'
                for path, (name, _) in PAGES.items()
                if path != "/"
            )
            self.respond(
                "text/html",
                f'<!doctype html><html lang="es"><meta charset="utf-8">'
                f'<title>{title}</title><link rel="manifest" href="{manifest}">'
                f"<main><h1>{title}</h1><nav><ul>{links}</ul></nav></main></html>",
            )
        else:
            self.send_error(404)

    def respond(self, media_type, text):
        data = text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", f"{media_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), GuideHandler) as server:
        print(f"Abre http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

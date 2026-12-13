"""Quattro vecchi link per il collaudo di una migrazione. Richiede Python 3.7 o successivo."""

from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


# Due di queste destinazioni sono intenzionalmente sbagliate.
REDIRECTS = {
    "/it/vecchio/statuto": "/it/documenti/statuto",
    "/it/vecchio/quote": "/de/mitgliedsbeitrag",
    "/it/vecchio/verbale-2025": "/it/",
}

START = """
<p>La vostra associazione ha appena cambiato sito. Provate i quattro link
salvati prima del trasloco. Dopo ogni prova tornate qui con «Torna alle prove».</p>
<ol>
  <li><a href="/it/vecchio/statuto">Statuto</a> — Chi può votare in assemblea?</li>
  <li><a href="/it/vecchio/quote">Quote sociali</a> — Trovate in italiano la quota annua di un socio attivo.</li>
  <li><a href="/it/vecchio/verbale-2025">Verbale 2025</a> — Quale acquisto è stato approvato?</li>
  <li><a href="/it/vecchio/turni-2019">Turni 2019</a> — L'elenco è stato ritirato senza sostituto. Si capisce?</li>
</ol>
"""

PAGES = {
    "/": ("it", "Quattro vecchi link da provare", START),
    "/it/": ("it", "Associazione del Cortile", "<p>Benvenuti sul sito dell’associazione.</p>"),
    "/it/documenti/statuto": (
        "it", "Statuto sociale", "<p>Art. 8. Possono votare i soci attivi.</p>"
    ),
    "/de/mitgliedsbeitrag": (
        "de", "Mitgliedsbeitrag", "<p>Der Jahresbeitrag für Aktivmitglieder beträgt 30 Franken.</p>"
    ),
    "/it/soci/quote": (
        "it", "Quote sociali", "<p>La quota annuale dei soci attivi è di 30 franchi.</p>"
    ),
    "/it/archivio/verbale-2025": (
        "it", "Verbale dell’assemblea 2025", "<p>I soci hanno approvato l’acquisto di un proiettore.</p>"
    ),
}

RETIRED = "/it/vecchio/turni-2019"
STYLE = """
body { max-width: 42rem; margin: 3rem auto; padding: 0 1.2rem; color: #172e36;
       background: #fff; font: 1.1rem/1.6 "Atkinson Hyperlegible Next", Arial, sans-serif; }
h1 { line-height: 1.2; } a { color: #145378; } li { margin: .8rem 0; }
a:focus-visible { outline: 3px solid #a1490e; outline-offset: 3px; }
"""


class ExerciseHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.serve(send_body=True)

    def do_HEAD(self):
        self.serve(send_body=False)

    def serve(self, send_body):
        path = urlsplit(self.path).path
        if path in REDIRECTS:
            self.send_response(301)
            self.send_header("Location", REDIRECTS[path])
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return

        if path == RETIRED:
            status = 410
            lang = "it"
            title = "Turni del 2019 ritirati"
            content = "<p>L’elenco è stato ritirato. Non esiste un elenco sostitutivo per il 2019.</p>"
        elif path in PAGES:
            status = 200
            lang, title, content = PAGES[path]
        else:
            status = 404
            lang = "it"
            title = "Pagina non trovata"
            content = "<p>Questo indirizzo non compare nella prova.</p>"

        back = '<p lang="it"><a href="/">Torna alle prove</a></p>' if path != "/" else ""
        html = f"""<!doctype html>
<html lang="{lang}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><style>{STYLE}</style></head>
<body><main><h1>{escape(title)}</h1>{content}{back}</main></body></html>"""
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if send_body:
            self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), ExerciseHandler) as server:
        print(f"Apri http://127.0.0.1:{server.server_port}/  (Ctrl+C per chiudere)", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

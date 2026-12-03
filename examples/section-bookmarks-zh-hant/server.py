"""Run a fictional museum's bookmark exercise on your own computer."""
import argparse
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit


REDIRECTS = {
    "/v1/visit": "/museum",
    "/v1/ticket-info": "/museum#admission",
    "/v1/guide": "/museum-alias",
}

STYLE = """
* { box-sizing: border-box }
html { color-scheme: light }
body { margin: 0; padding: 1.5rem; font: 1.05rem/1.8 system-ui, sans-serif;
       color: #182f2f; background: #faf9f4; }
main { max-width: 39rem; margin: auto }
a { color: #00595d; text-underline-offset: .2em }
h1, h2 { line-height: 1.35 }
li { margin: .65rem 0 }
section { padding: .6rem 1rem; margin: 2.5rem 0; border-left: 3px solid #a3b8b3 }
:target { outline: 3px solid #00766c; outline-offset: 4px; scroll-margin-top: 2rem }
footer { margin: 3rem 0 30vh }
"""

INDEX = """
<h1>舊書籤會帶你到哪一段？</h1>
<p>這是一座虛構博物館的改版練習。請想像你要把開放時間或票價寄給一位朋友。
先選一個舊書籤，再看網址列與畫面上的綠框。綠框表示瀏覽器找到了對應的段落。</p>
<ol>
<li><a href="/v1/visit#hours">舊參觀頁的「開放時間」</a></li>
<li><a href="/v1/visit#tickets">舊參觀頁的「票價」</a></li>
<li>固定導向票價的舊路徑：試試<a href="/v1/ticket-info#hours">原本要看開放時間的書籤</a>，或<a href="/v1/ticket-info">沒有指定段落的舊網址</a>。</li>
<li>保留舊段落名稱的版本：分別試試<a href="/v1/guide#tickets">票價</a>和<a href="/v1/guide#hours">開放時間</a>。</li>
</ol>
"""

def museum_page(keep_old_id):
    ticket_section = '<section id="tickets">' if keep_old_id else "<section>"
    return f"""
<h1>參觀指南</h1>
<p>這是示範用的博物館。想確認朋友點開連結會看到哪一段，可以先找出有綠框的標題或區塊。</p>
<nav aria-label="本頁目錄"><a href="#hours">開放時間</a>　<a href="#admission">票價</a></nav>
<section><h2 id="hours">開放時間</h2><p>週二至週日，上午十點到下午五點。週一休館。</p></section>
{ticket_section}<h2 id="admission">票價</h2><p>常設展免費。特展票請在一樓服務台領取。</p></section>
<footer><a href="/">回到舊書籤清單</a></footer>
"""

def document(title, body):
    return f"""<!doctype html>
<html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><style>{STYLE}</style><main>{body}</main></html>""".encode("utf-8")


class MuseumHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path in REDIRECTS:
            self.send_response(301)
            self.send_header("Location", REDIRECTS[path])
            payload = b""
        elif path in ("/", "/museum", "/museum-alias"):
            if path == "/":
                payload = document("舊書籤練習", INDEX)
            else:
                payload = document("參觀指南", museum_page(path == "/museum-alias"))
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
        else:
            self.send_error(404)
            return
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    with HTTPServer(("127.0.0.1", parser.parse_args().port), MuseumHandler) as server:
        print(f"http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

"""本機練習：比較瀏覽器的動態效果偏好與伺服器收到的請求標頭。"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HINT = "Sec-CH-Prefers-Reduced-Motion"
STEPS = {
    "/": ("第一步：先看原本的請求", "/opt-in", "進入第二步"),
    "/opt-in": ("第二步：伺服器開始詢問", "/after", "進入第三步"),
    "/after": ("第三步：檢查下一次請求", None, None),
}


class MotionLesson(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in STEPS:
            self.send_error(404)
            return

        title, next_path, next_label = STEPS[self.path]
        value = self.headers.get(HINT)
        if value is None:
            received = "未收到"
        elif value in ("reduce", "no-preference"):
            received = value
        else:
            received = "無法辨識的值"

        opt_in = self.path == "/opt-in"
        response_hint = HINT if opt_in else "未設定"
        if next_path:
            onward = f'<p><a href="{next_path}">{next_label}</a></p>'
        else:
            onward = "<p>請將這一頁與第二步的紀錄放在一起比較。</p>"
        page = f"""<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><link rel="icon" href="data:,">
<style>body{{max-width:42rem;margin:2rem auto;padding:0 1rem;font:1.1rem/1.65 system-ui}}
dt{{margin-top:1em}}dd{{margin:0}}code{{overflow-wrap:anywhere}}</style></head>
<body><main><h1>{title}</h1><dl>
<dt>這次請求：伺服器收到的 <code>{HINT}</code></dt><dd id="received">{received}</dd>
<dt>這次回應：伺服器設定的 <code>Accept-CH</code></dt><dd id="offered">{response_hint}</dd>
<dt>現在：瀏覽器的 <code>prefers-reduced-motion</code> 媒體查詢結果</dt>
<dd id="local">尚未執行媒體查詢</dd></dl>{onward}</main>
<script>
if (window.matchMedia) {{
  let value = "無法判斷";
  for (const preference of ["reduce", "no-preference"]) {{
    if (window.matchMedia("(prefers-reduced-motion: " + preference + ")").matches) {{
      value = preference;
      break;
    }}
  }}
  document.getElementById("local").textContent = value;
}}
</script></body></html>""".encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.send_header("Cache-Control", "no-store")
        if opt_in:
            self.send_header("Accept-CH", HINT)
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, format, *args):
        pass  # Do not keep a request log for the exercise.


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), MotionLesson) as server:
        print(f"http://127.0.0.1:{server.server_port}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

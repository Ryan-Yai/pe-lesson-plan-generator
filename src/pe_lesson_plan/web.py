"""Minimal web UI (standard library only).

Run:
    python -m pe_lesson_plan.web
Then open http://127.0.0.1:8000, fill in grade / sport / lesson count /
requirements, and download the generated .docx.

No database, no accounts, no external services.
"""

from __future__ import annotations

import html
import io
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from pe_lesson_plan import export_docx, generate_unit, list_sports  # noqa: E402

FORM = """<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>体育教案批量生成器</title>
<style>
body{font-family:system-ui,sans-serif;max-width:640px;margin:40px auto;padding:0 16px;line-height:1.6}
label{display:block;margin:12px 0 4px;font-weight:600}
input,select,textarea{width:100%;padding:8px;font-size:16px}
button{margin-top:16px;padding:10px 20px;font-size:16px;cursor:pointer}
</style></head><body>
<h1>体育教案批量生成器</h1>
<p>输入年级、项目、课时与教学要求，生成一套循序渐进的单元教案，导出 Word（.docx）。</p>
<form method="post" action="/generate">
<label>年级（1-12）</label><input name="grade" type="number" min="1" max="12" value="8" required>
<label>运动项目</label><select name="sport">__OPTIONS__</select>
<label>课时数（1-20）</label><input name="lessons" type="number" min="1" max="20" value="8" required>
<label>每课时分钟（30-60）</label><input name="duration" type="number" min="30" max="60" value="40">
<label>班级人数</label><input name="class_size" type="number" min="1" max="80" value="40">
<label>教学要求</label><textarea name="requirements" rows="3" placeholder="例如：重点练脚内侧踢地滚球，兼顾体能"></textarea>
<button type="submit">生成并下载 .docx</button>
</form>
<p><small>开源项目 pe-lesson-plan-generator · 仅本地运行，不上传任何数据。</small></p>
</body></html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return
        options = "".join(
            f'<option value="{html.escape(s)}">{html.escape(s)}</option>' for s in list_sports()
        )
        body = FORM.replace("__OPTIONS__", options).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/generate":
            self.send_error(404)
            return
        length = int(self.headers.get("Content-Length", 0))
        data = parse_qs(self.rfile.read(length).decode("utf-8"))
        try:
            plan = generate_unit(
                grade=int(data["grade"][0]),
                sport=data["sport"][0],
                lesson_count=int(data["lessons"][0]),
                requirements=data.get("requirements", [""])[0],
                duration_minutes=int(data.get("duration", ["40"])[0]),
                class_size=int(data.get("class_size", ["40"])[0]),
            )
        except (ValueError, KeyError) as exc:
            self.send_error(400, str(exc))
            return
        buf = io.BytesIO()
        # python-docx needs a real file path; write to a temp file first.
        import tempfile

        with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as tmp:
            export_docx(plan, tmp.name)
            buf.write(Path(tmp.name).read_bytes())
        body = buf.getvalue()
        self.send_response(200)
        self.send_header("Content-Type", "application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        self.send_header("Content-Disposition", 'attachment; filename="unit.docx"')
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):  # keep the console quiet
        pass


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Open http://127.0.0.1:8000")
    server.serve_forever()


if __name__ == "__main__":
    main()

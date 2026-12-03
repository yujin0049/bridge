#!/usr/bin/env python3
"""
bridge_local_dashboard.py
yujin0049/bridge 로컬 PC 자동 동기화(git pull) + 실시간 웹 대시보드 (표준 라이브러리 전용)

사용법:
  cd <로컬 bridge 폴더>
  python3 bridge_local_dashboard.py      (Windows: py -3 bridge_local_dashboard.py)
  브라우저에서 http://localhost:8787 열기

2026-12-03 PC 클로드 수정(동작 동일): Windows 한글 git 출력 깨짐 방지(utf-8 decode),
git 로그인 창으로 멈추지 않게 GIT_TERMINAL_PROMPT=0. 127.0.0.1 전용 바인딩은 원본 그대로.
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import html
import json
import os
import subprocess
import threading
import time
from pathlib import Path

PORT = int(os.environ.get("BRIDGE_DASH_PORT", "8787"))
PULL_INTERVAL_SEC = int(os.environ.get("BRIDGE_PULL_INTERVAL", "300"))
REPO_DIR = Path(os.environ.get("BRIDGE_REPO_DIR", Path(__file__).resolve().parent)).resolve()

sync_status = {
    "last_pull_at": "대기 중",
    "last_result": "시작 전",
    "head_commit": "-",
}


def run_git(args):
    return subprocess.run(
        ["git", *args],
        cwd=REPO_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )


def sync_once():
    try:
        res = run_git(["pull", "--ff-only"])
        head = run_git(["rev-parse", "--short", "HEAD"])
        sync_status["last_pull_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        sync_status["head_commit"] = head.stdout.strip() if head.returncode == 0 else "?"
        if res.returncode == 0:
            out = res.stdout.strip() or "Already up to date."
            sync_status["last_result"] = f"OK: {out}"
        else:
            err = (res.stderr or res.stdout).strip()
            sync_status["last_result"] = f"ERR: {err[:180]}"
    except Exception as exc:
        sync_status["last_pull_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        sync_status["last_result"] = f"EXC: {exc}"


def auto_sync_loop():
    while True:
        sync_once()
        time.sleep(PULL_INTERVAL_SEC)


def read_text(rel_path, max_chars=12000):
    p = REPO_DIR / rel_path
    if not p.exists():
        return f"(파일 없음: {rel_path})"
    text = p.read_text(encoding="utf-8", errors="replace")
    return text[:max_chars]


def list_inbox_tasks():
    inbox = REPO_DIR / "tasks" / "inbox"
    if not inbox.exists():
        return []
    files = sorted(inbox.glob("TASK-*.md"), reverse=True)
    items = []
    for f in files[:25]:
        first_line = ""
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.strip():
                first_line = line.strip()[:120]
                break
        items.append({"name": f.name, "preview": first_line})
    return items


HTML_PAGE = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>yujin0049/bridge 로컬 대시보드</title>
<style>
  body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background:#0f1117; color:#e6edf3; margin:0; padding:20px; }
  .top { display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:12px; border-bottom:1px solid #262c36; padding-bottom:14px; margin-bottom:18px; }
  .badge { background:#1f2937; border:1px solid #374151; padding:6px 10px; border-radius:8px; font-size:13px; }
  button { background:#2563eb; color:#fff; border:0; border-radius:8px; padding:8px 14px; cursor:pointer; font-weight:600; }
  button:hover { background:#1d4ed8; }
  .grid { display:grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap:16px; }
  .card { background:#161b22; border:1px solid #262c36; border-radius:12px; padding:16px; }
  h2 { margin:0 0 10px 0; font-size:16px; color:#93c5fd; }
  pre { white-space:pre-wrap; word-break:break-word; font-size:12.5px; line-height:1.5; max-height:420px; overflow:auto; background:#0d1117; padding:12px; border-radius:8px; border:1px solid #21262d; }
  ul { list-style:none; padding:0; margin:0; max-height:420px; overflow:auto; }
  li { padding:8px 10px; border-bottom:1px solid #21262d; font-size:13px; }
  .task-name { font-weight:600; color:#fbbf24; }
</style>
</head>
<body>
  <div class="top">
    <div>
      <strong style="font-size:18px;">🧭 yujin0049/bridge 로컬 대시보드</strong>
      <div style="font-size:12px;color:#9ca3af;margin-top:4px;">경로: __REPO__</div>
    </div>
    <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
      <span class="badge">HEAD: __HEAD__</span>
      <span class="badge">동기화: __LAST_AT__ (__LAST_RES__)</span>
      <button onclick="fetch('/api/sync',{method:'POST'}).then(()=>location.reload())">지금 Pull</button>
    </div>
  </div>
  <div class="grid">
    <div class="card">
      <h2>📌 STATE.md (최신 현황)</h2>
      <pre>__STATE__</pre>
    </div>
    <div class="card">
      <h2>📥 tasks/inbox/ (대기·진행 태스크)</h2>
      <ul>__TASKS__</ul>
    </div>
    <div class="card">
      <h2>🤝 HANDOFF.md (최근 인수인계)</h2>
      <pre>__HANDOFF__</pre>
    </div>
  </div>
<script>setTimeout(()=>location.reload(), 60000);</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/status":
            payload = json.dumps(sync_status, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(payload)
            return

        tasks_html = "".join(
            f"<li><div class='task-name'>{html.escape(t['name'])}</div><div>{html.escape(t['preview'])}</div></li>"
            for t in list_inbox_tasks()
        ) or "<li>태스크 없음</li>"

        handoff_text = read_text("HANDOFF.md", max_chars=24000)
        if len(handoff_text) > 9000:
            handoff_text = "...(앞부분 생략)...\n\n" + handoff_text[-9000:]

        page = (
            HTML_PAGE.replace("__REPO__", html.escape(str(REPO_DIR)))
            .replace("__HEAD__", html.escape(sync_status["head_commit"]))
            .replace("__LAST_AT__", html.escape(sync_status["last_pull_at"]))
            .replace("__LAST_RES__", html.escape(sync_status["last_result"]))
            .replace("__STATE__", html.escape(read_text("STATE.md", 10000)))
            .replace("__TASKS__", tasks_html)
            .replace("__HANDOFF__", html.escape(handoff_text))
        )
        body = page.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path == "/api/sync":
            sync_once()
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(sync_status, ensure_ascii=False).encode("utf-8"))
            return
        self.send_response(404)
        self.end_headers()

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    t = threading.Thread(target=auto_sync_loop, daemon=True)
    t.start()
    print(f"Bridge dashboard running at http://localhost:{PORT} (repo={REPO_DIR})")
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()

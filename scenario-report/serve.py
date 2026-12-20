#!/usr/bin/env python3
"""Serves the scenario report page, and lets its button set control.json.

  python3 scenario-report/serve.py [robot checkout] [port]   # then open http://localhost:8765/

The robot code's Run Scenarios writes data.json to <robot checkout>/logs/scenario-report/ and reads
control.json there. The robot checkout defaults to ../2026CampClaude next to this repo.
"""
import http.server
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROBOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "2026CampClaude"))
REPORT = os.path.join(ROBOT, "logs", "scenario-report")
CONTROL = os.path.join(REPORT, "control.json")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)

    def translate_path(self, path):
        # The page comes from this folder; the report files come from the robot checkout.
        name = path.split("?", 1)[0].split("#", 1)[0].lstrip("/")
        if name in ("data.json", "control.json"):
            return os.path.join(REPORT, name)
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_POST(self):
        if self.path != "/control":
            self.send_error(404)
            return
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        keep = bool(body.get("keepRunning"))
        os.makedirs(REPORT, exist_ok=True)
        tmp = CONTROL + ".tmp"
        with open(tmp, "w") as f:
            json.dump({"keepRunning": keep}, f)
        os.replace(tmp, CONTROL)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"keepRunning": keep}).encode())

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    if not os.path.isdir(ROBOT):
        sys.exit(f"error: can't find the robot checkout {ROBOT}; pass its path as the first argument")
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8765
    print(f"Reading reports from {REPORT}. Open http://localhost:{port}/")
    http.server.ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()

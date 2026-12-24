"""generate.py against a local stand-in for the API."""
import argparse
import http.server
import json
import threading

import config as C
import generate


class Api(http.server.BaseHTTPRequestHandler):
    calls = 0

    def _send(self, code, o):
        b = json.dumps(o).encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        self._send(200, {"data": [{"id": m, "pricing": {"prompt": "0.000001", "completion": "0.000002"}} for m in ("x/a", "x/b", "x/h")]})

    def do_POST(self):
        type(self).calls += 1
        q = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if type(self).calls == 1:           # one transient failure
            return self._send(429, {})
        self._send(200, {"model": q["model"] + "-v1", "choices": [{"finish_reason": "stop", "message": {"content": "notes " + q["messages"][0]["content"][-20:]}}],
                         "usage": {"prompt_tokens": 10, "completion_tokens": 5}})

    def log_message(self, *a):
        pass


def test_run_resumes_and_records(tmp_path, monkeypatch):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Api)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setattr(C, "OPENROUTER", f"http://127.0.0.1:{srv.server_port}")
    monkeypatch.setattr(C, "GENERATORS", {"x/a": {"era": "2024"}, "x/b": {"era": "2026"}})
    monkeypatch.setattr(C, "HELPER", "x/h")
    src = tmp_path / "s.jsonl"
    src.write_text("".join(json.dumps(dict(source=str(i), passage=f"passage number {i}")) + "\n" for i in range(4)))
    a = argparse.Namespace(sources=src, manifest=tmp_path / "m.jsonl", models=None, per_cell=3, max_usd=1, jobs=4, dry_run=False)
    generate.run(argparse.Namespace(**{**vars(a), "max_usd": 0}))
    assert generate.read(a.manifest) == [] and Api.calls == 0          # the default budget spends nothing
    generate.run(a)
    rows = generate.read(a.manifest)
    main = [r for r in rows if not r["mode"].startswith("prep_")]
    assert len(main) == 2 * 5 * 3 and {r["served"] for r in main} == {"x/a-v1", "x/b-v1"}
    helper = {(r["source"], r["mode"]): r["output"] for r in rows if r["mode"].startswith("prep_")}
    for r in main:
        if r["mode"] == "drafting":
            assert helper[r["source"], "prep_disclosure"] in r["prompt"]
            assert "passage number" not in r["prompt"].split("\n\n")[0]
    n = Api.calls
    generate.run(a)
    assert Api.calls == n                                              # nothing is paid for twice
    srv.shutdown()


def test_overlap():
    s = " ".join("abcdefghijklmnop")
    assert generate.overlap(s, s) == 1 and generate.overlap(s, "q r s t u v w x y z") == 0

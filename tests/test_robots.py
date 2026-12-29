"""Offline checks: closed addresses are not read. Uses a small server on this machine."""
import json
import os
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from radar import http, run, sources


def serve(pages):
    asked = []

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            asked.append(self.path)
            status, headers, body = pages.get(self.path, (404, {}, ""))
            self.send_response(status)
            for k, v in headers.items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body.encode())

        def log_message(self, *_):
            pass

    s = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{s.server_port}", asked


def raises(kind, url):
    try:
        http.get(url, retries=0)
    except kind:
        return True
    return False


def test_get():
    other, other_asked = serve({"/robots.txt": (200, {}, "User-agent: *\nDisallow: /"), "/jobs": (200, {}, "x")})
    at, asked = serve({"/robots.txt": (200, {}, "User-agent: *\nDisallow: /no"), "/yes": (200, {}, "ok"),
                       "/no": (200, {}, "x"), "/moved": (302, {"Location": other + "/jobs"}, "")})
    assert http.get(at + "/yes") == b"ok"
    assert raises(http.Closed, at + "/no") and "/no" not in asked
    assert raises(http.Closed, at + "/moved") and "/jobs" not in other_asked   # a redirect is checked too
    assert asked.count("/robots.txt") == 1
    http.ROBOTS_ANYWAY[at + "/no"] = "test"
    assert http.get(at + "/no") == b"x"
    del http.ROBOTS_ANYWAY[at + "/no"]
    busy, _ = serve({"/robots.txt": (429, {}, ""), "/a": (200, {}, "x")})
    assert raises(http.Throttled, busy + "/a")
    broken, _ = serve({"/robots.txt": (503, {}, ""), "/a": (200, {}, "x")})
    assert raises(RuntimeError, broken + "/a")


def test_run_site():
    at, asked = serve({"/robots.txt": (200, {}, "User-agent: *\nDisallow: /shut"), "/open": (200, {}, "[]")})
    here = os.getcwd()
    os.chdir(tempfile.mkdtemp())
    try:
        os.makedirs("data/companies")
        with open("data/companies/t.txt", "w") as f:
            f.write("open\nshut\n")
        sources.SITES["t"] = (lambda slug: f"{at}/{slug}", lambda slug, raw: json.loads(raw), {})
        stats = {}
        run.run_site("t", None, 30, 2, 0, stats, [])
        assert (stats["t"]["checked"], stats["t"]["closed"], stats["t"]["errors"]) == (1, 1, 0), stats
        assert "/shut" not in asked
        assert run.load_json("data/state/t.json", {})["shut"] == [run.DAY, 0]   # not counted as a failure
    finally:
        del sources.SITES["t"]
        os.chdir(here)


def test_a_block_is_not_gone():
    """Many companies in use fail in a row: the site blocks us, they did not all leave."""
    pages = {f"/c{n:02}": (200 if n < 5 else 403, {}, "[]") for n in range(60)}
    at, asked = serve(pages)
    here = os.getcwd()
    os.chdir(tempfile.mkdtemp())
    try:
        os.makedirs("data/companies")
        with open("data/companies/t.txt", "w") as f:
            f.write("".join(f"c{n:02}\n" for n in range(60)) + "left\n")
        before = {**{f"c{n:02}": [run.DAY - 1, 0] for n in range(60)}, "left": [run.DAY - 1, 0]}
        run.save_json("data/state/t.json", before)
        sources.SITES["t"] = (lambda slug: f"{at}/{slug}", lambda slug, raw: json.loads(raw), {})
        stats = {}
        run.run_site("t", None, 30, 1, 0, stats, [])
        state = run.load_json("data/state/t.json", {})
        assert stats["t"]["checked"] == 5 and stats["t"]["gone"] == 0, stats
        assert "in a row" in stats["t"]["stopped"], stats
        assert sum(s != before[k] for k, s in state.items()) == 5 and len(asked) < 40, state   # the rest waits
        # single companies that leave are still recorded
        pages.update({f"/c{n:02}": (200, {}, "[]") for n in range(60) if n != 7})
        run.run_site("t", None, 30, 1, 0, stats, [])
        state = run.load_json("data/state/t.json", {})
        assert stats["t"]["gone"] == 2 and state["c07"][1] == 1 and state["left"][1] == 1, stats
    finally:
        del sources.SITES["t"]
        os.chdir(here)


if __name__ == "__main__":
    test_get()
    test_run_site()
    test_a_block_is_not_gone()
    print("robots checks passed")

import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .limiter import TokenBucket


class LabServer:
    def __init__(self, limit=5, window_seconds=2.0, clock=None):
        self.limiter = TokenBucket(limit, window_seconds, clock=clock) if clock else TokenBucket(limit, window_seconds)
        self.started = 0
        self.rejected = 0
        parent = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                allowed, wait = parent.limiter.allow()
                limit, remaining, window = parent.limiter.snapshot()
                headers = {
                    "X-RateLimit-Limit": str(limit),
                    "X-RateLimit-Remaining": str(remaining),
                    "X-RateLimit-Window": str(window),
                }
                if allowed:
                    parent.started += 1
                    status, body = 200, b'{"ok":true}'
                else:
                    parent.rejected += 1
                    status, body = 429, b'{"error":"rate_limited"}'
                    headers["Retry-After"] = str(max(1, int(wait + 0.999)))
                self.send_response(status)
                for key, value in headers.items():
                    self.send_header(key, value)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, fmt, *args):
                return

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.httpd.serve_forever, daemon=True)

    @property
    def url(self):
        host, port = self.httpd.server_address[:2]
        return f"http://{host}:{port}/api/items"

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *exc_info):
        self.httpd.shutdown()
        self.httpd.server_close()
        self.thread.join(timeout=2)

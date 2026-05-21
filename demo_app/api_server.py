from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json

PRODUCTS = ["robot dog", "robot arm", "sensor kit", "battery pack", "developer board"]

class DemoAPIHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            self._send_json(200, {"status": "ok"})
        elif parsed.path == "/api/products":
            keyword = parse_qs(parsed.query).get("keyword", [""])[0].lower()
            matched = [p for p in PRODUCTS if keyword in p]
            self._send_json(200, {"count": len(matched), "items": matched})
        else:
            self._send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/api/login":
            self._send_json(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        data = json.loads(body or "{}")
        if data.get("username") == "student" and data.get("password") == "Password123":
            self._send_json(200, {"message": "Login successful", "token": "demo-token"})
        else:
            self._send_json(401, {"message": "Invalid username or password"})

    def log_message(self, format, *args):
        return

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), DemoAPIHandler)
    print("Demo API running at http://127.0.0.1:8000")
    server.serve_forever()

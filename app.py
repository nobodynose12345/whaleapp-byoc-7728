#!/usr/bin/env python3
"""Tiny HTTP server — returns 'Hello from relocated WhaleApp' on GET /."""

from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8080


class WhaleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            body = b"Hello from relocated WhaleApp"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, fmt, *args):  # suppress default stderr logging
        print(f"[WhaleApp] {self.address_string()} - {fmt % args}")


if __name__ == "__main__":
    server = HTTPServer(("", PORT), WhaleHandler)
    print(f"WhaleApp listening on port {PORT} …")
    server.serve_forever()

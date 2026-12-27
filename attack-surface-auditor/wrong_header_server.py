from http.server import HTTPServer, SimpleHTTPRequestHandler

class TestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("X-Content-Type-Options", "wrong-value")
        self.send_header("Content-Security-Policy", "default-src 'self'")
        super().end_headers()

server = HTTPServer(("127.0.0.1", 8002), TestHandler)

print("Test server running on port 8002")
server.serve_forever()

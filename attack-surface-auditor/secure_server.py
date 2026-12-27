from http.server import HTTPServer, SimpleHTTPRequestHandler

class SecureHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'")
        super().end_headers()

server = HTTPServer(("127.0.0.1", 8001), SecureHandler)

print("Server running on port 8001")
server.serve_forever()

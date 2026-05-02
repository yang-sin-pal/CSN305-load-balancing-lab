from http.server import BaseHTTPRequestHandler, HTTPServer
import sys
import time
import random

PORT = int(sys.argv[1])
INSTANCE = sys.argv[2]

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Simulate processing delay (0 → 3 seconds)
        delay = random.uniform(0, 3)
        print(f"Instance {INSTANCE} sleeping for {delay:.2f}s")
        time.sleep(delay)

        self.send_response(200)
        self.end_headers()
        message = f"Hello from instance {INSTANCE} (delay {delay:.2f}s)"
        self.wfile.write(message.encode())

server = HTTPServer(("localhost", PORT), Handler)
print(f"Running instance {INSTANCE} on port {PORT}")
server.serve_forever()
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class Receiver(BaseHTTPRequestHandler):
    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        for alert in data.get("alerts", []):
            print(
                f"[{alert['status'].upper()}] "
                f"{alert['labels'].get('alertname')} "
                f"{alert['annotations'].get('summary', '')}",
                flush=True
            )
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

HTTPServer(("0.0.0.0", 8080), Receiver).serve_forever()

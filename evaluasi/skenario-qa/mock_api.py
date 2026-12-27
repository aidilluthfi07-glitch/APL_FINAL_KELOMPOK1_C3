"""
Mock API untuk T28 / QA-03.
Mensimulasikan PaymentCallbackService -> PaymentHistoryService -> pembukaan KRS.
Bukan API pembayaran UMI dan tidak terhubung ke bank/QRIS sungguhan.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock
import json
import time

transactions = set()
lock = Lock()
stats = {"received": 0, "unique": 0, "duplicates": 0, "invalid": 0}

class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self.send_json(200, {"status": "ok", "service": "mock-payment-callback"})
        elif self.path == "/stats":
            with lock:
                snapshot = dict(stats)
            self.send_json(200, snapshot)
        else:
            self.send_json(404, {"error": "not_found"})

    def do_POST(self):
        if self.path != "/webhook":
            self.send_json(404, {"error": "not_found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length) or b"{}")
        except (ValueError, json.JSONDecodeError):
            with lock:
                stats["invalid"] += 1
            self.send_json(400, {"error": "invalid_json"})
            return

        transaction_id = payload.get("transaction_id")
        if not transaction_id or payload.get("status") != "PAID":
            with lock:
                stats["invalid"] += 1
            self.send_json(400, {"error": "transaction_id dan status PAID wajib"})
            return

        # Simulasi validasi callback, pencatatan idempoten, dan pembukaan KRS.
        # Tidak melakukan verifikasi RSA-SHA256 sungguhan.
        time.sleep(0.005)

        with lock:
            stats["received"] += 1
            if transaction_id in transactions:
                stats["duplicates"] += 1
                duplicate = True
            else:
                transactions.add(transaction_id)
                stats["unique"] += 1
                duplicate = False

        self.send_json(200, {
            "accepted": True,
            "transaction_id": transaction_id,
            "duplicate": duplicate,
            "payment_status": "LUNAS",
            "krs_open": True
        })

    def log_message(self, fmt, *args):
        return

if __name__ == "__main__":
    host, port = "127.0.0.1", 8080
    print(f"Mock API aktif di http://{host}:{port}")
    print("Endpoint: GET /health | POST /webhook | GET /stats")
    ThreadingHTTPServer((host, port), Handler).serve_forever()

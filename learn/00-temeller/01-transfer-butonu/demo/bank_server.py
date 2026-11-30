"""
Lesson 01 demo: a tiny "bank" API server.

Normal mode:  python3 bank_server.py
Flaky mode:   python3 bank_server.py --drop-response

Flaky mode simulates a network failure: the server MOVES THE MONEY,
then the connection drops before the client receives the answer.
"""

import argparse
import json
import time
import uuid
from decimal import Decimal, InvalidOperation
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Our "database": just a dictionary in memory. (A real bank uses a database - Lesson 05.)
ACCOUNTS = {
    "alice": Decimal("1000.00"),
    "bob": Decimal("250.00"),
}

DROP_RESPONSE = False


def log(step, message):
    print(f"[{time.strftime('%H:%M:%S')}] {step:<12} {message}", flush=True)


class BankHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/balances":
            self.send_json(200, {name: str(balance) for name, balance in ACCOUNTS.items()})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/transfer":
            return self.send_json(404, {"error": "not found"})

        request_id = uuid.uuid4().hex[:8]

        # STEP 1 - RECEIVE: read the raw bytes the client sent.
        length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(length)
        log("1-RECEIVE", f"req={request_id} body={raw_body.decode()}")

        # STEP 2 - PARSE: turn the JSON text into Python values.
        try:
            body = json.loads(raw_body, parse_float=Decimal)
            sender = body["from"]
            receiver = body["to"]
            amount = Decimal(str(body["amount"]))
        except (json.JSONDecodeError, KeyError, InvalidOperation):
            log("2-PARSE", f"req={request_id} REJECTED: malformed request")
            return self.send_json(400, {"error": "malformed request"})
        log("2-PARSE", f"req={request_id} {sender} -> {receiver}: {amount}")

        # STEP 3 - AUTH: is the caller really the sender? (toy token check)
        token = self.headers.get("Authorization")
        if token != f"Bearer {sender}-token":
            log("3-AUTH", f"req={request_id} REJECTED: bad token")
            return self.send_json(401, {"error": "unauthorized"})
        log("3-AUTH", f"req={request_id} ok, caller is {sender}")

        # STEP 4 - VALIDATE: business rules.
        if sender not in ACCOUNTS or receiver not in ACCOUNTS:
            log("4-VALIDATE", f"req={request_id} REJECTED: unknown account")
            return self.send_json(404, {"error": "unknown account"})
        if amount <= 0:
            log("4-VALIDATE", f"req={request_id} REJECTED: amount must be positive")
            return self.send_json(400, {"error": "amount must be positive"})
        if ACCOUNTS[sender] < amount:
            log("4-VALIDATE", f"req={request_id} REJECTED: insufficient funds")
            return self.send_json(422, {"error": "insufficient funds"})
        log("4-VALIDATE", f"req={request_id} ok")

        # STEP 5 - COMMIT: actually move the money.
        ACCOUNTS[sender] -= amount
        ACCOUNTS[receiver] += amount
        log("5-COMMIT", f"req={request_id} MONEY MOVED. balances={dict((k, str(v)) for k, v in ACCOUNTS.items())}")

        # STEP 6 - RESPOND: tell the client it worked.
        if DROP_RESPONSE:
            log("6-RESPOND", f"req={request_id} !!! NETWORK FAILURE: connection dropped, client gets NO answer")
            self.close_connection = True
            return
        log("6-RESPOND", f"req={request_id} 200 OK sent")
        return self.send_json(200, {"status": "completed", "request_id": request_id})

    def send_json(self, status, payload):
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass  # silence the default access log; we print our own step-by-step log


def main():
    global DROP_RESPONSE
    parser = argparse.ArgumentParser()
    parser.add_argument("--drop-response", action="store_true")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    DROP_RESPONSE = args.drop_response

    mode = "FLAKY (responses dropped)" if DROP_RESPONSE else "normal"
    print(f"Bank server running on http://localhost:{args.port}  mode={mode}", flush=True)
    ThreadingHTTPServer(("localhost", args.port), BankHandler).serve_forever()


if __name__ == "__main__":
    main()

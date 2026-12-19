"""Authenticated internal RPC. No open host port, no writable commands under /share."""
import hmac
import json
import re
import time
from protocol import PROTOCOL, KEY
from pairing import automatic, pairing
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer



def authenticate(data,signature,key,used,now):
    if len(key)!=32 or not hmac.compare_digest(hmac.digest(key,data,"sha256").hex(),signature):
        raise ValueError
    req=json.loads(data)
    if not isinstance(req,dict) or not re.fullmatch("[a-f0-9]{32}",str(req.get("nonce",""))):raise ValueError
    if abs(now-int(req["time"]))>15 or req["nonce"] in used:raise ValueError
    for nonce,stamp in list(used.items()):
        if now-stamp>35:del used[nonce]
    used[req["nonce"]]=now
    return req

class ResponseHandler(BaseHTTPRequestHandler):
    """Only treat peer disconnects as expected during response delivery."""

    def respond(self, status, body=b"", headers=None):
        try:
            if status == 403:
                self.send_error(status)
                return
            self.send_response(status)
            for name, value in (headers or {}).items():
                self.send_header(name, value)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if body:
                self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            # The peer left. Never retry a write or send a second response.
            self.close_connection = True


def serve(submit,stop):
    used={}
    from threading import Lock
    mutex=Lock()
    class Internal(ResponseHandler):
        timeout=5
        def log_message(self,*args):pass
        def do_POST(self):
            status, body, headers = self._prepare()
            self.respond(status, body, headers)

        def _prepare(self):
            try:
                n = int(self.headers.get("Content-Length", 0))
                if self.path not in ("/rpc", "/pair", "/pair-auto") or not 1 <= n <= 2048:
                    raise ValueError
                data = self.rfile.read(n)
                if len(data) != n or KEY.is_symlink():
                    raise ValueError
                key = KEY.read_bytes()
                if self.path in ("/pair", "/pair-auto"):
                    channel = automatic if self.path == "/pair-auto" else pairing
                    encrypted = channel.redeem(data, key)
                    return 200, encrypted, {"Content-Type": "application/octet-stream",
                                            "Cache-Control": "no-store"}
                with mutex:
                    req = authenticate(data, self.headers.get("X-Companion", ""),
                                       key, used, int(time.time()))
                if req.get("protocol") != PROTOCOL:
                    raise ValueError
            except (OSError, ValueError, TypeError, KeyError, OverflowError):
                return 403, None, {}
            answer = "pong" if req.get("action") == "ping" else submit(req)
            body = json.dumps(dict(protocol=PROTOCOL, result=answer, nonce=req["nonce"])).encode()
            return 200, body, {"Content-Type": "application/json",
                               "X-Companion": hmac.digest(key, body, "sha256").hex()}

    with ThreadingHTTPServer(("0.0.0.0",8101),Internal) as http:
        http.timeout=0.5
        while not stop.is_set():http.handle_request()

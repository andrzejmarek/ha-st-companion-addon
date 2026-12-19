"""Authenticated internal RPC. No open host port, no writable commands under /share."""
import hmac
import json
import re
import time
from protocol import PROTOCOL, KEY
from pairing import pairing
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

def serve(submit,stop):
    used={}
    from threading import Lock
    mutex=Lock()
    class Internal(BaseHTTPRequestHandler):
        timeout=5
        def log_message(self,*args):pass
        def do_POST(self):
            try:
                n=int(self.headers.get("Content-Length",0))
                if self.path not in ("/rpc", "/pair") or not 1<=n<=2048:raise ValueError
                data=self.rfile.read(n)
                if KEY.is_symlink():raise ValueError
                key=KEY.read_bytes()
                if self.path == "/pair":
                    encrypted = pairing.redeem(data, key)
                    self.send_response(200)
                    self.send_header("Content-Type","application/octet-stream")
                    self.send_header("Cache-Control","no-store")
                    self.send_header("Content-Length",str(len(encrypted)))
                    self.end_headers()
                    self.wfile.write(encrypted)
                    return
                with mutex:
                    req=authenticate(data,self.headers.get("X-Companion",""),key,used,int(time.time()))
                if req.get("protocol")!=PROTOCOL: raise ValueError
                answer="pong" if req.get("action")=="ping" else submit(req)
                body=json.dumps(dict(protocol=PROTOCOL,result=answer,nonce=req["nonce"])).encode()
            except (OSError,ValueError,TypeError,KeyError,OverflowError,UnicodeError):
                self.send_error(403)
                return
            self.send_response(200)
            self.send_header("Content-Type","application/json")
            self.send_header("X-Companion",hmac.digest(key,body,"sha256").hex())
            self.send_header("Content-Length",str(len(body)))
            self.end_headers()
            self.wfile.write(body)
    with ThreadingHTTPServer(("0.0.0.0",8101),Internal) as http:
        http.timeout=0.5
        while not stop.is_set():http.handle_request()

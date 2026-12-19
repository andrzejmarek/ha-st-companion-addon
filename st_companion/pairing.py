"""One-time local pairing. Only encrypted challenges travel over the app network."""
import os
import threading
import time

from cryptography.fernet import Fernet, InvalidToken

from protocol import HOST, KEY

LIFETIME = 300


def initialize(path=KEY):
    if path.is_symlink():
        raise ValueError("Invalid app key")
    if not path.exists():
        with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as file:
            file.write(os.urandom(32))
            file.flush()
            os.fsync(file.fileno())
    if not path.is_file() or path.stat().st_size != 32:
        raise ValueError("Invalid app key")


class Pairing:
    def __init__(self):
        self.lock = threading.Lock()
        self.pending = None
        self.expires = 0

    def issue(self, host):
        if not HOST.fullmatch(host):
            raise ValueError("Unexpected app host")
        with self.lock:
            code = Fernet.generate_key()
            self.pending = Fernet(code)
            self.expires = time.monotonic() + LIFETIME
            return host + "." + code.decode()

    def stage(self, ticket):
        with self.lock:
            self.pending = Fernet(ticket)
            self.expires = time.monotonic() + 30

    def redeem(self, request, key):
        with self.lock:
            if time.monotonic() >= self.expires:
                self.pending = None
            if self.pending is None or len(key) != 32:
                raise ValueError
            try:
                payload = self.pending.decrypt(request, ttl=30)
            except InvalidToken:
                raise ValueError from None
            if len(payload) != 36 or not payload.startswith(b"ST1?"):
                raise ValueError
            response = self.pending.encrypt(b"ST1!" + payload[4:] + key)
            self.pending = None
            return response


pairing = Pairing()
automatic = Pairing()

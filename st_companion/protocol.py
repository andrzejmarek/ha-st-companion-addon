"""Protocol 1. Authenticate the host and the complete state before discovery."""
import hmac
import json
from pathlib import Path
import re
import socket

VERSION = "0.7.0"
PROTOCOL = 1
IMPORTED = Path("/config/st_companion.key")
KEY = IMPORTED if IMPORTED.exists() else Path("/data/st_companion.key")
HOST = re.compile(r"(?:local|[0-9a-f]{8})-st-companion")


def signed_snapshot(payload, hostname, key):
    if not HOST.fullmatch(hostname) or len(key) != 32:
        raise ValueError("Invalid app identity or pairing key")
    data = dict(payload, protocol=PROTOCOL, app_version=VERSION, hostname=hostname)
    raw = json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    return dict(data, signature=hmac.digest(key, raw, "sha256").hex())


def publishable(payload):
    host = socket.gethostname().lower().replace("_", "-")
    if KEY.is_symlink() or not KEY.is_file():
        return dict(payload, protocol=PROTOCOL, app_version=VERSION, hostname=host)
    return signed_snapshot(payload, host, KEY.read_bytes())

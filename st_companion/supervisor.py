"""Supervisor discovery and transient pairing tickets. No general command input."""
import http.client
import json
import os
import re
import time

from pairing import automatic


def announce():
    token = os.environ.get("SUPERVISOR_TOKEN")
    if not token:
        return
    # Supervisor de-duplicates the same app, service and configuration.
    body = json.dumps({"service": "st_companion", "config": {"protocol": 1}})
    for delay in (0, 5, 20):
        if delay:
            time.sleep(delay)
        conn = http.client.HTTPConnection("supervisor", timeout=8)
        try:
            conn.request("POST", "/discovery", body, {
                "Authorization": "Bearer " + token, "Content-Type": "application/json"})
            with conn.getresponse() as response:
                if 200 <= response.status < 300:
                    return
                if response.status in (400, 401, 403, 404):
                    break
        except (OSError, http.client.HTTPException):
            pass
        finally:
            conn.close()
    print("Supervisor discovery unavailable. Add ST Companion in Devices & services.")


def listen(fd=0):
    """Use a private descriptor so a blocked reader never holds a Python stdio lock."""
    try:
        with os.fdopen(os.dup(fd), "rb") as stream:
            while line := stream.readline(128):
                if not line.endswith(b"\n"):
                    while line and not line.endswith(b"\n"):
                        line = stream.readline(128)
                    continue
                if re.fullmatch(rb"STC1:[A-Za-z0-9_-]{43}=\n", line):
                    automatic.stage(line[5:-1])
    except OSError:
        print("Supervisor input unavailable. Use manual pairing.")

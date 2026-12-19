"""Signal an atomic snapshot replacement. Only the signed RPC listener can wait."""
import secrets
import threading
import time


class Updates:
    def __init__(self):
        self.condition = threading.Condition()
        self.version = ""
        self.published = 0
        self.last_ack = None
        self.ack_version = ""

    def publish(self, version):
        with self.condition:
            self.version = version
            self.published = time.monotonic()
            self.condition.notify_all()

    def watch(self, version, timeout=22):
        with self.condition:
            if version and version == self.version and self.ack_version != version:
                self.ack_version = version
                self.last_ack = (time.time(), round((time.monotonic() - self.published)*1000))
            self.condition.wait_for(lambda: version != self.version, timeout)
            return self.version

    @staticmethod
    def new_version():
        return secrets.token_hex(12)

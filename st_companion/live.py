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
        self.waiters = {}

    def publish(self, version):
        with self.condition:
            self.version = version
            self.published = time.monotonic()
            self.condition.notify_all()

    def release(self, watch_id):
        """End one signed long poll without publishing a change to other clients."""
        with self.condition:
            event = self.waiters.get(watch_id)
            if event is not None:
                event.set()
                self.condition.notify_all()

    def watch(self, version, timeout=22, *, watch_id=None):
        with self.condition:
            if version and version == self.version and self.ack_version != version:
                self.ack_version = version
                self.last_ack = (time.time(), round((time.monotonic() - self.published)*1000))
            if watch_id is not None and watch_id in self.waiters:
                return "invalid"
            released = threading.Event()
            if watch_id is not None:
                self.waiters[watch_id] = released
            try:
                self.condition.wait_for(lambda: version != self.version or released.is_set(), timeout)
                return self.version
            finally:
                self.waiters.pop(watch_id, None)

    @staticmethod
    def new_version():
        return secrets.token_hex(12)

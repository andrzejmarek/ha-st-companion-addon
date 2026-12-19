"""Simulate peer disconnects without exposing a network listener."""
import hmac
import io
import json
from pathlib import Path
import sys
import time
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "st_companion"))
import transport


class DisconnectTests(unittest.TestCase):
    def setUp(self):
        self.submit = Mock(return_value="a" * 24)
        with patch.object(transport, "ThreadingHTTPServer") as server:
            transport.serve(self.submit, Mock())
            handler = server.call_args.args[1]
        self.req = handler.__new__(handler)
        self.req.path = "/rpc"
        data = json.dumps(dict(action="watch", nonce="b"*32, protocol=1,
                               time=int(time.time()))).encode()
        self.req.headers = {"Content-Length": str(len(data)),
                            "X-Companion": hmac.digest(bytes(32), data, "sha256").hex()}
        self.req.rfile = io.BytesIO(data)
        self.req.wfile = Mock()
        self.req.send_header = Mock()
        self.req.send_response = Mock()
        self.req.end_headers = Mock()
        self.req.send_error = Mock()
        self.req.close_connection = False
        key = patch.object(transport, "KEY")
        fake = key.start()
        self.addCleanup(key.stop)
        fake.is_symlink.return_value = False
        fake.read_bytes.return_value = bytes(32)

    def test_broken_pipe_during_body(self):
        self.req.wfile.write.side_effect = BrokenPipeError(32, "Broken pipe")
        self.req.do_POST()
        self.assertTrue(self.req.close_connection)
        self.submit.assert_called_once()
        self.req.send_error.assert_not_called()

    def test_reset_during_pair_headers(self):
        self.req.path = "/pair"
        self.req.end_headers.side_effect = ConnectionResetError()
        with patch.object(transport.pairing, "redeem", return_value=b"response") as redeem:
            self.req.do_POST()
            redeem.assert_called_once()
        self.req.send_error.assert_not_called()
        self.assertTrue(self.req.close_connection)

    def test_invalid_signature_with_disconnected_client(self):
        self.req.headers["X-Companion"] = ""
        self.req.send_error.side_effect = ConnectionAbortedError()
        self.req.do_POST()
        self.req.send_error.assert_called_once_with(403)
        self.submit.assert_not_called()
        self.assertTrue(self.req.close_connection)

    def test_other_write_errors_are_visible(self):
        self.req.wfile.write.side_effect = OSError("unexpected")
        with self.assertRaisesRegex(OSError, "unexpected"):
            self.req.do_POST()
        self.submit.assert_called_once()


class WatchTests(unittest.TestCase):
    def test_release_is_scoped_and_cleanup_is_guaranteed(self):
        from concurrent.futures import ThreadPoolExecutor
        from test_050 import main
        from live import Updates
        updates = Updates()
        ver = "1" * 24
        updates.publish(ver)
        with patch.object(main, "updates", updates), ThreadPoolExecutor(2) as pool:
            try:
                first, second = [pool.submit(main.submit, dict(action="watch", version=ver,
                                                               watch_id=k*32)) for k in "ab"]
                deadline = time.monotonic() + 2
                while len(updates.waiters) != 2 and time.monotonic() < deadline:
                    time.sleep(.005)
                self.assertEqual(len(updates.waiters), 2)
                self.assertEqual(main.submit(dict(action="unwatch")), "invalid")
                self.assertEqual(main.submit(dict(action="unwatch", watch_id=[])), "invalid")
                self.assertEqual(main.submit(dict(action="unwatch", watch_id="a"*32)), "released")
                self.assertEqual(first.result(1), ver)
                self.assertFalse(second.done())
            finally:
                updates.publish("2"*24)
            self.assertEqual(second.result(1), "2"*24)
            self.assertEqual(main.submit(dict(action="watch", version=ver)), "2"*24)
            self.assertEqual(updates.watch("2"*24, 0, watch_id="b"*32), "2"*24)
            self.assertFalse(updates.waiters)

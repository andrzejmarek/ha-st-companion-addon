import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from cryptography.fernet import Fernet

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"st_companion"))
import supervisor
from pairing import Pairing


class Tickets(unittest.TestCase):
    def setUp(self):
        self.auto = Pairing()
        self.enterContext(patch.object(supervisor,"automatic",self.auto))
        self.ticket = Fernet.generate_key()
        self.msg = b"STC1:"+self.ticket+b"\n"
        self.cipher = Fernet(self.ticket)

    def send(self,data):
        r,w = os.pipe()
        with os.fdopen(w,"wb") as stream:
            stream.write(data)
        try:
            supervisor.listen(r)
        finally:
            os.close(r)

    def test_auto_separate_single_use(self):
        manual = Pairing()
        code = manual.issue("local-st-companion")
        self.send(self.msg)
        req = self.cipher.encrypt(b"ST1?"+bytes(32))
        key = os.urandom(32)
        with self.assertRaises(ValueError):
            manual.redeem(req,key)
        self.assertEqual(self.cipher.decrypt(self.auto.redeem(req,key)),b"ST1!"+bytes(32)+key)
        with self.assertRaises(ValueError):
            self.auto.redeem(req,key)
        manual.redeem(Fernet(code.split(".")[1].encode()).encrypt(b"ST1?"+bytes(32)),key)

    def test_invalid_frame(self):
        self.send(b"junk\n"+b"x"*128+self.msg+b"STC1:?\n"+self.msg[:-1])
        self.assertIsNone(self.auto.pending)

    def test_expiry(self):
        self.send(self.msg)
        with patch("pairing.time.monotonic",return_value=self.auto.expires+1):
            with self.assertRaises(ValueError):
                self.auto.redeem(self.cipher.encrypt(b"ST1?"+bytes(32)),bytes(32))

    def test_discovery_no_keys(self):
        with patch.dict(os.environ, SUPERVISOR_TOKEN="fake"), patch("supervisor.http.client.HTTPConnection") as conn:
            conn.return_value.getresponse.return_value.__enter__.return_value.status = 200
            supervisor.announce()
            args = conn.return_value.request.call_args.args
            self.assertEqual(args[:2],("POST","/discovery"))
            self.assertEqual(supervisor.json.loads(args[2]),{"service":"st_companion","config":{"protocol":1}})

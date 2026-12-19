import json
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "st_companion")]
from pairing import Pairing, initialize
from cryptography.fernet import Fernet
from restore import first_start
from protocol import signed_snapshot


class Release(unittest.TestCase):
    def test_pair_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"st_companion.key"
            initialize(path)
            key=path.read_bytes()
            initialize(path)
            self.assertEqual(key,path.read_bytes())
            self.assertEqual(path.stat().st_mode & 0o777,0o600)
            p=Pairing()
            f=Fernet(p.issue("local-st-companion").split(".")[1].encode())
            request=f.encrypt(b"ST1?"+bytes(32))
            with self.assertRaises(ValueError):
                p.redeem(b"invalid", key)
            self.assertEqual(f.decrypt(p.redeem(request,key)),b"ST1!"+bytes(32)+key)
            with self.assertRaises(ValueError):
                p.redeem(request,key)
            p.issue("local-st-companion")
            p.expires=0
            with self.assertRaises(ValueError):
                p.redeem(request,key)

    def test_restore(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            source=root/"import"
            data=root/"data"
            data.mkdir()
            (source/"cli").mkdir(parents=True)
            s=source/"bridge.json"
            s.write_text('{"selected":[],"catalog":{},"checks":{"a":1}}')
            first_start(root,data)
            self.assertFalse((data/"bridge.json").exists())
            (source/"READY").touch()
            with self.assertRaises(ValueError):
                first_start(root,data)
            s.write_text('{"selected":[],"catalog":{}}')
            (source/"link").symlink_to(s)
            with self.assertRaises(ValueError):
                first_start(root,data)
            (source/"link").unlink()
            first_start(root,data)
            s.write_text("invalid")
            first_start(root,data)
            self.assertEqual(json.loads((data/"bridge.json").read_text())["selected"],[])

    @patch("protocol.VERSION", "0.6.0")
    def test_wire(self):
        data=signed_snapshot({"name":"ź","devices":{}},"abcd1234-st-companion",bytes(32))
        self.assertEqual(data["signature"],"0477788d3f510899daf8c89922c2fa1981ab9ffc886fba0bffce792741ed8413")
        with self.assertRaises(ValueError):
            signed_snapshot({}, "unknown", bytes(32))

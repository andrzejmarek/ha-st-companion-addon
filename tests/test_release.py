import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "st_companion")]
from pair import pair
from restore import first_start
from protocol import signed_snapshot


class Release(unittest.TestCase):
    def test_pair_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in (".storage","abcd1234_st_companion"):
                (root/name).mkdir()
            pair("abcd1234_st_companion",root,root)
            a,b = [p/"st_companion.key" for p in root.iterdir()]
            self.assertEqual(a.read_bytes(),b.read_bytes())
            self.assertEqual(a.stat().st_mode & 0o777,0o600)
            self.assertEqual(len(b.read_bytes()),32)
            with self.assertRaises(FileExistsError):
                pair("abcd1234_st_companion",root,root)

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

    def test_wire(self):
        data=signed_snapshot({"name":"ź","devices":{}},"abcd1234-st-companion",bytes(32))
        self.assertEqual(data["signature"],"0477788d3f510899daf8c89922c2fa1981ab9ffc886fba0bffce792741ed8413")
        with self.assertRaises(ValueError):
            signed_snapshot({}, "unknown", bytes(32))

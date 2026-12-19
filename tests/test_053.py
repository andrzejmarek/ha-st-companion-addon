"""Companion 0.5.3. Everything here runs offline."""
import importlib.util
import json
from pathlib import Path
import struct
import sys
import tempfile
import time
from types import SimpleNamespace as NS
import unittest
from unittest.mock import patch, Mock

from test_050 import main, KEY, oven
import test_051 as fixture
from test_051 import OTHER
import test_052 as verify

ROOT = Path(__file__).resolve().parents[1]
COMP = ROOT / "custom_components" / "st_companion"


class Adaptive(unittest.TestCase):
    setUp = fixture.LampQueue.setUp
    send_tracked = verify.Verification.send_tracked

    def test_device_specific(self):
        for result in ["matched"] * 10:
            main.learn_delay(KEY, {"control":"main.lamp"}, result)
        self.assertEqual(main.verification_delay(KEY), 300)
        self.assertEqual(main.verification_delay(OTHER), 500)
        for _ in range(10):
            main.learn_delay(KEY, {"control":"main.lamp"}, "different")
        self.assertEqual(main.verification_delay(KEY), 1500)
        main.learn_delay(KEY, {"control":"main.lamp", "retried":True}, "matched")
        self.assertEqual(main.verification_delay(KEY), 1500)

    def test_pending_control_precedes_poll(self):
        self.send_tracked()
        main.state["cache"][OTHER]["next"] = 0
        main.cycle()
        self.assertEqual(self.cli.call_count, 1)
        self.assertLessEqual(main.worker_timeout(time.time()), .51)
        main.state["cache"][KEY]["next"] = 0
        self.cli.return_value = [oven("high"), self.rows[1]]
        main.cycle()
        self.assertEqual(main.verification_delay(KEY), 450)
        self.assertEqual(set(self.cli.call_args.args[0]), {KEY, OTHER})
        self.assertEqual(main.state["last_command"]["reads"], 1)

    def test_stale_echo(self):
        self.send_tracked()
        main.state["cache"][KEY]["next"] = 0
        main.cycle()
        self.assertEqual(main.verification_delay(KEY), 1000)
        main.state["cache"][KEY]["next"] = 0
        self.cli.return_value = [oven("high")]
        main.cycle()
        self.assertEqual(main.verification_delay(KEY), 1000)
        self.assertEqual(main.state["last_command"]["reads"], 2)
        self.assertIn("Liczba odczytów 2",main.page("health"))

    def test_blocked_worker_and_selection(self):
        self.send_tracked()
        main.handle("save", {"id":[OTHER]})
        self.assertIn(KEY, main.state["selected"])
        main.state["cache"][KEY]["next"] = 0
        main.state["after"] = time.time() + 60
        self.assertEqual(main.worker_timeout(time.time()), 1)
        main.cycle()
        self.assertEqual(self.cli.call_count, 1)

    def test_panel(self):
        with patch.object(main, "busy", True):
            self.assertIn("ha-settings-row", main.page())
            self.assertIn('id="busy"', main.page())
            self.assertNotIn('http-equiv="refresh"', main.page())
        for view in ["settings","selection","health","device."+KEY]:
            self.assertIn("<ha-tab ", main.page(view))

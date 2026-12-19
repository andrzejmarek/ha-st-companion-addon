"""Simulated CLI and HA callbacks only. No hardware or network calls."""
import asyncio
import importlib.util
import sys
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch, AsyncMock
from threading import Thread

import test_051 as fixtures
from test_050 import main, KEY, oven
from live import Updates


class Verification(unittest.TestCase):
    setUp = fixtures.LampQueue.setUp
    writes = fixtures.LampQueue.writes
    def send_tracked(self):
        main.wake.clear()
        replies = []
        req = dict(fixtures.request(True), track=True)
        client = Thread(target=lambda: replies.append(main.submit(req)), daemon=True)
        client.start()
        self.assertTrue(main.wake.wait(2))
        main.cycle()
        client.join(2)
        self.assertEqual(replies[0]["status"], "sent")
        self.assertEqual(main.submit(req), replies[0])
        return replies[0]["ticket"]

    def test_late_arrival_cannot_undo_newer_request(self):
        ts = time.monotonic_ns()
        with patch.dict(main.lamp_order, {KEY: ts}):
            old = dict(fixtures.request(False), issued_ns=ts-1, track=True)
            self.assertEqual(main.submit(old), "superseded")
            self.assertFalse(main.lamps)
            self.cli.assert_not_called()

    def test_quick_confirmation(self):
        begin = time.time()
        ticket = self.send_tracked()
        deadline = main.state["cache"][KEY]["next"]
        self.assertGreaterEqual(deadline, begin+.5)
        self.assertLessEqual(deadline, time.time()+.51)
        self.cli.return_value = [oven("high")]
        with patch("main.time.time", return_value=deadline-0.01):
            main.cycle()
        self.assertEqual(self.cli.call_count, 1)
        with patch("main.time.time", return_value=deadline+0.01):
            main.cycle()
        receipt = main.public(KEY)["lamp_receipt"]
        self.assertEqual(receipt, dict(ticket=ticket, result="matched"))
        self.assertEqual(self.cli.call_count, 2)
        metrics = main.state["last_command"]["timing"]
        self.assertGreaterEqual(metrics["wait"], 500)
        self.assertEqual(set(metrics), {"wait","send","read","total","queue"})
        for label in ["Włącz światło","Wysyłka CLI","Odczyt CLI","Razem w dodatku"]:
            self.assertIn(label, main.page("health"))

    def test_stale_first_response_no_write_retry(self):
        self.send_tracked()
        for result in ["rechecking","different"]:
            main.state["cache"][KEY]["next"] = 0
            main.cycle()
            self.assertEqual(main.public(KEY)["lamp_receipt"]["result"], result)
        self.assertNotIn(KEY, main.state["checks"])
        self.assertEqual(self.writes(), [(KEY, "high")])
        self.assertEqual(self.cli.call_count, 3)

    def test_read_failure_and_rate_limit(self):
        self.send_tracked()
        main.state["cache"][KEY]["next"] = 0
        self.cli.side_effect = main.Failure("429")
        main.cycle()
        main.cycle()
        self.assertEqual(main.public(KEY)["lamp_receipt"]["result"], "unknown")
        self.assertEqual(self.cli.call_count, 2)

    def test_local_notifications_are_not_cli_calls(self):
        bus = Updates()
        first, second = bus.new_version(), bus.new_version()
        bus.publish(first)
        with patch.object(main, "updates", bus):
            self.assertEqual(main.submit({"action":"watch","version":""}), first)
            replies = []
            reader = Thread(target=lambda: replies.append(bus.watch(first, 1)))
            reader.start()
            for _ in range(100):
                if bus.last_ack:break
                time.sleep(.002)
            self.assertIsNotNone(bus.last_ack)
            bus.publish(second)
            reader.join(1)
            self.assertEqual(replies, [second])
            self.assertEqual(main.state["calls"], 1)
            self.cli.assert_not_called()

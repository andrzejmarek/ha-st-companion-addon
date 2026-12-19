"""Regression tests for fast light.turn_on / light.turn_off. No device I/O."""
import threading
import unittest
from unittest.mock import patch
from test_050 import main, KEY, oven, DEFAULTS

OTHER = "3"*36

def request(value, key=KEY):
    return dict(action="control", device=key, control="main.lamp", value=value)

class LampQueue(unittest.TestCase):
    def setUp(self):
        save = patch("main.save")
        save.start()
        self.addCleanup(save.stop)
        mock = patch("main.cli")
        self.cli = mock.start()
        self.addCleanup(mock.stop)
        self.rows = [oven(), dict(oven(), deviceId=OTHER)]
        main.state = dict(catalog=main.catalog(self.rows), selected=[KEY, OTHER], cache={})
        main.opts = DEFAULTS.copy()
        main.status = "ready"
        main.pending.clear()
        main.busy = main.discover = False
        main.operation = main.active_lamp = None
        main.lamps.clear()
        self.cli.return_value = self.rows
        main.cycle()
        self.cli.reset_mock()
        self.clients = []

    def queue(self, value, key=KEY):
        main.wake.clear()
        results = []
        client = threading.Thread(target=lambda:results.append(main.submit(request(value, key))), daemon=True)
        client.start()
        self.assertTrue(main.wake.wait(2), results)
        self.clients.append((client, results))

    def check_results(self, *expected):
        actual = []
        for client, results in self.clients:
            client.join(2)
            self.assertFalse(client.is_alive())
            actual.extend(results)
        self.assertEqual(actual, list(expected))
        self.assertFalse(main.lamps)
        self.assertIsNone(main.active_lamp)

    def writes(self):
        return [(args[1]["key"], args[1]["cmd"]["arguments"][0])
                for args, _ in self.cli.call_args_list if len(args) == 2]

    def test_reverse_before_readback(self):
        self.queue(True)
        main.cycle()
        self.assertEqual(main.submit(request(True)), "sent")
        self.queue(False)
        main.cycle()
        self.assertFalse(main.state["checks"][KEY]["value"])
        self.assertEqual(main.state["history"][1]["result"], "superseded")
        main.state["cache"][KEY]["next"] = int(main.time.time())-1
        main.cycle()
        self.check_results("sent", "sent")
        self.assertEqual(self.writes(), [(KEY, "high"), (KEY, "off")])
        self.assertEqual(self.cli.call_count, 3)
        self.assertEqual(main.state["last_command"]["result"], "matched")

    def test_during_send(self):
        self.queue(True)
        def send(ids, op):
            self.queue(False)
            self.queue(False)
        self.cli.side_effect = send
        main.cycle()
        self.cli.side_effect = None
        main.cycle()
        self.check_results("sent", "sent", "sent")
        self.assertEqual(self.writes(), [(KEY, "high"), (KEY, "off")])

    def test_merge_back_into_inflight_and_propagate_failure(self):
        self.queue(True)
        def send(ids, op):
            self.queue(True)
            self.queue(False)
            self.queue(True)
            raise main.Failure("denied")
        self.cli.side_effect = send
        main.cycle()
        main.cycle()
        self.check_results(*["denied"]*4)
        self.assertEqual(self.cli.call_count, 1)

    def test_polling_two_ovens_and_manual_refresh(self):
        main.state["cache"][KEY]["next"] = int(main.time.time())-1
        def read(ids):
            self.queue(True)
            self.queue(True, OTHER)
            self.queue(False)
            return self.rows
        self.cli.side_effect = read
        main.cycle()
        self.cli.side_effect = None
        main.pending.add(OTHER)
        main.cycle()
        self.assertIn(OTHER, main.pending)
        main.cycle()
        self.check_results("sent", "sent", "sent")
        self.assertEqual(self.writes(), [(KEY, "off"), (OTHER, "high")])

    def test_no_late_execution(self):
        self.queue(True)
        main.lamps[KEY]["expires"] = 0
        main.cycle()
        self.check_results("busy")
        self.cli.assert_not_called()

    def test_no_dispatch_after_rate_limit(self):
        self.queue(True)
        self.queue(False, OTHER)
        self.cli.side_effect = main.Failure("429")
        main.cycle()
        main.cycle()
        self.check_results("429", "blocked")
        self.assertEqual(self.cli.call_count, 1)

    def test_revalidate_budget_and_health(self):
        self.queue(True)
        self.queue(False, OTHER)
        main.state["cache"][KEY]["offline"] = True
        main.state["calls"] = main.opts["daily_budget"]-1
        main.cycle()
        self.check_results("stale", "budget")
        self.cli.assert_not_called()

    def test_no_heat_or_technical_commands(self):
        self.assertEqual(main.submit(request(1)), "invalid")
        main.state["checks"] = {KEY:dict(control="main.target")}
        self.assertEqual(main.submit(request(True)), "busy")
        main.state["checks"].clear()
        self.queue(True)
        self.assertEqual(main.submit(dict(request(None), control="main.start", confirmed=True)), "busy")
        main.cycle()
        self.check_results("sent")
        self.assertEqual(self.writes(), [(KEY, "high")])

    def test_queue_expires_even_if_worker_is_stuck(self):
        with patch("main.LAMP_WAIT", 0.02):
            self.assertEqual(main.submit(request(True)), "busy")
        main.cycle()
        self.cli.assert_not_called()
        self.assertFalse(main.lamps)

    def test_reverse_during_verification_read(self):
        self.queue(True)
        main.cycle()
        main.state["cache"][KEY]["next"] = int(main.time.time())-1
        def verify(ids):
            self.queue(False)
            return [oven("high")]
        self.cli.side_effect = verify
        main.cycle()
        self.cli.side_effect = None
        main.cycle()
        self.check_results("sent", "sent")
        self.assertEqual(self.writes(), [(KEY, "high"), (KEY, "off")])
        self.assertFalse(main.state["checks"][KEY]["value"])

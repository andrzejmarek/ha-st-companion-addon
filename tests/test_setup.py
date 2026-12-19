"""Offline account changes and setup. Never use a real CLI session."""
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import test_bridge
from test_bridge import fixture, m
from account import CREDENTIALS, promote


class Setup(unittest.TestCase):
    def setUp(self):
        test_bridge.Tests().setUp()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for key, value in (("data", Path(self.tmp.name)), ("login_pending", False),
                           ("updates", m.Updates()), ("save", lambda **kw: None)):
            field = patch.object(m, key, value)
            field.start()
            self.addCleanup(field.stop)
        self.old = m.data / "cli" / CREDENTIALS
        self.old.parent.mkdir(parents=True)
        self.old.write_bytes(b"old")
        self.addCleanup(m.cancel_login.clear)

    def fake_list(self, ids, *, home):
        self.assertNotEqual(home, m.data / "cli")
        path = home / CREDENTIALS
        path.parent.mkdir(parents=True)
        path.write_bytes(b"new")
        return [fixture()]

    def test_setup(self):
        m.state.update(catalog={}, selected=[], setup_step=1, needs_login=True)
        self.assertIn("Krok 1 / 5", m.page())
        with patch.object(m, "cli", self.fake_list):
            m.handle("login", {"wizard":["1"]})
            m.cycle()
        self.assertEqual(self.old.read_bytes(), b"new")
        self.assertIn("Krok 2 / 5", m.page())
        m.handle("save", {"wizard":["2"]})
        self.assertEqual(m.state["setup_step"], 2)
        m.handle("save", {"wizard":["2"], "id":["1"*36]})
        self.assertIn("Krok 3 / 5", m.page())
        m.handle("settings", dict(wizard=["3"], **{k:[str(v)] for k,v in m.DEFAULTS.items()}))
        self.assertIn("Krok 4 / 5", m.page())
        m.handle("next", {"wizard":["4"]})
        self.assertIn("Wygeneruj kod", m.page())
        m.updates.last_ack = (time.time(), 1)
        m.handle("next", {"wizard":["4"]})
        self.assertIn("Krok 5 / 5", m.page())
        m.handle("complete", {"wizard":["5"]})
        self.assertIn("Oczekiwanie na dane", m.page())
        with patch.object(m, "cli", return_value=[fixture()]):
            m.cycle()
        self.assertIn("Konfiguracja zakończona", m.page())
        m.handle("complete", {"wizard":["5"]})
        self.assertNotIn("setup_step", m.state)

    def test_logout_pauses_reads_and_commands(self):
        with self.assertRaises(ValueError):
            m.handle("logout", {})
        m.handle("logout", {"confirm":["local"], "version":["0"]})
        self.assertEqual(m.state["selected"], ["1"*36])
        self.assertFalse(self.old.exists())
        with patch.object(m, "cli") as cli:
            m.cycle()
            self.assertEqual(m.validate(dict(device="1"*36, action="control"), time.time()), "blocked")
            cli.assert_not_called()

    def test_relogin_failure_retains_account(self):
        for result in (m.Failure("cancelled"), m.Failure("authorization"), []):
            m.handle("login", {})
            with patch.object(m, "cli", side_effect=[result]):
                m.cycle()
            self.assertEqual(self.old.read_bytes(), b"old")
            self.assertFalse(m.login_pending)
            self.assertTrue(m.connected(m.state))

    def test_expired_session_will_not_poll(self):
        with patch.object(m, "cli", side_effect=m.Failure("authorization")) as cli:
            m.cycle()
            m.cycle()
            cli.assert_called_once()
        self.assertIn("Zaloguj ponownie", m.page())
        self.assertTrue(m.state["needs_login"])

    def test_callback_bound_to_attempt(self):
        m.auth = (61973, "https://example.invalid", "attempt", time.time()+30)
        with patch.object(m, "local", return_value=(200, "")) as local:
            fields = dict(attempt=["old"], url=["http://localhost:61973/finish?code=fake"])
            m.handle("finish", fields)
            local.assert_not_called()
            fields["attempt"] = ["attempt"]
            m.handle("finish", fields)
            m.handle("finish", fields)
            local.assert_called_once_with(61973, "/finish?code=fake")
            self.assertNotIn("code=fake", m.page())

    def test_no_symlinks(self):
        stage = m.data / "stage"
        stage.mkdir()
        (stage / ".local").symlink_to(m.data / "cli" / ".local")
        with self.assertRaises(ValueError):
            promote(stage, m.data / "cli")
        self.assertEqual(self.old.read_bytes(), b"old")

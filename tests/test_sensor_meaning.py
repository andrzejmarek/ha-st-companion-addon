"""Replays of cached SmartThings attributes. No network or appliance access."""
from copy import deepcopy
from datetime import datetime
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"st_companion"))
from profiles import normalized
from panel import display, reading_name


def instant(clock):
    return datetime.fromisoformat("2026-12-19T"+clock+"+01:00").timestamp()


class Cycle(unittest.TestCase):
    def setUp(self):
        self.part=dict(mode="run", power="on", phase="wash", end="2026-12-19T08:21:09Z")
        self.raw=["main.samsungce.dishwasherOperation.remainingTime","48","min","2026-12-19T07:33:12Z"]
        self.state=dict(catalog={"d":{"kind":"dishwasher"}},
                        cache={"d":dict(parts={"main":self.part},seen=instant("08:39:15"))},
                        attributes={"d":[self.raw,["main.samsungce.dishwasherOperation.progressPercentage",
                                                    "18",None,"2026-12-19T07:33:11Z"]]})

    def read(self,t):
        return normalized(self.state,"d",now=instant(t))["parts"]["main"]

    def test_real_cycle(self):
        original=deepcopy(self.state)
        for t,minutes in [("08:33:12",48),("08:39:38",42),("08:40:09",41),("09:21:08",1)]:
            p=self.read(t)
            self.assertEqual((p["remaining"],p["progress"]),(minutes,18))
        self.assertEqual(self.state,original)

    def test_first_report_and_revised_finish(self):
        self.part["end"]="2026-12-19T08:21:33Z"
        self.raw[1:]=["60","min","2026-12-19T07:21:35Z"]
        self.assertEqual(self.read("08:30:33")["remaining"],51)
        self.part["end"]="2026-12-19T09:21:25+01:00"
        self.raw[1:]=["29","min","2026-12-19T07:52:27Z"]
        self.assertEqual(self.read("08:54:08")["remaining"],28)

    def test_pause_no_countdown_or_finish(self):
        for state in ("pause","paused"):
            self.part["mode"]=state
            for t in ("08:39:38","08:49:38"):
                p=self.read(t)
                self.assertEqual((p["remaining"],p["end"]),(48,None))

    def test_missed_deadline_is_not_a_completed_cycle(self):
        for t in ("09:21:09","09:23:00"):
            p=self.read(t)
            self.assertEqual((p["end"],p["remaining"],p["mode"]),(None,None,"run"))
        self.raw[1:]=["5","min","2026-12-19T08:22:00Z"]
        self.assertEqual(self.read("09:23:00")["remaining"],4)

    def test_invalid_times_and_units(self):
        for end in (None,"bad","2026-12-19T08:21:09"):
            self.part["end"]=end
            self.raw[1:]=["61","s","2026-12-19T07:33:12Z"]
            self.assertEqual(self.read("08:33:14")["remaining"],1)
            self.raw[2]="kWh"
            self.assertIsNone(self.read("08:33:14").get("remaining"))

    def test_off_and_stop_clear_stale_clock(self):
        for mode,power in (("run","off"),("stop","on")):
            self.part.update(mode=mode,power=power)
            p=self.read("08:39:38")
            self.assertEqual((p["phase"],p["end"],p["remaining"],p["progress"]),("idle",None,0,0))

    def test_display_labels(self):
        self.assertEqual(display("program","express"),"Ekspresowy")
        self.assertEqual(display("phase","prewash"),"Mycie wstępne")
        self.assertEqual(display("mode","ready"),"Gotowy")
        self.assertNotEqual(reading_name("light","mode"),reading_name("oven","mode"))
        self.assertNotEqual(reading_name("audio","listening"),reading_name("audio","detected"))

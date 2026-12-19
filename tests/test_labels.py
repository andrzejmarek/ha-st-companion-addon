"""Check rendered UI values without connecting to SmartThings."""
import json
from pathlib import Path
import sys
import unittest

APP = Path(__file__).resolve().parents[1] / "st_companion"
sys.path.insert(0, str(APP))
import labels
from panel import display


class Labels(unittest.TestCase):
    def test_program_tables(self):
        for kind, table, count in (("washer", labels.WASHER, 23), ("dryer", labels.DRYER, 19)):
            self.assertEqual(len(table), count)
            for code, name in table.items():
                self.assertEqual(display("program", code, kind), name)
        self.assertEqual(display("program", "Table_02_Course_1B", "washer"), "Bawełna")
        self.assertEqual(display("program", "Table_03_Course_1B", "dryer"), "Pościel")
        for code in ("Table_03_Course_1B", "Table_02_Course_FF"):
            self.assertEqual(display("program", code, "washer"), code)

    def test_context_and_settings(self):
        self.assertEqual(display("phase", "wash", "washer"), "Pranie")
        self.assertEqual(display("phase", "wash", "dishwasher"), "Mycie")
        self.assertEqual(display("program", "PlateWarm", "oven"), "Podgrzewanie talerzy")
        self.assertEqual(display("playback", "paused", "tv"), "Wstrzymano")
        self.assertEqual(display("mode", "online", "light"), "Dostępny")
        self.assertEqual(display("rpm", 1400, "washer"), "1400 obr./min")
        self.assertNotEqual(display("water_temp", "cold"), display("water_temp", "none"))
        self.assertIn('translate="no"', display("source", "Hub - Salon", "tv"))

    def test_english_catalog(self):
        en = json.loads((APP / "en.json").read_text())
        for table in (labels.WASHER, labels.DRYER, labels.OVEN, labels.DISHWASHER,
                      labels.PHASE, labels.LAUNDRY_PHASE, labels.SPIN, labels.PLAYBACK):
            for name in table.values():
                if name not in {"Eco 40–60", "Pizza"}:
                    self.assertIn(name, en)

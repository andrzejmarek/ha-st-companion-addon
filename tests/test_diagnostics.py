"""Simulated writes and polling only. No CLI calls outside the mock."""
import unittest
from unittest.mock import patch
import test_051 as fixtures
from test_050 import main, KEY, oven, DEFAULTS
from diagnostics import DAY, prune, remember, sample, summary
from features import settings


class Retention(unittest.TestCase):
    def test_bounds_and_idle_expiry(self):
        state={}
        now=10*DAY
        for n in range(300):
            remember(state,dict(time=now,result="unknown"),str(n))
            sample(state,now,n,True)
        self.assertEqual(len(state["history"]),100)
        self.assertEqual(len(state["read_samples"]),256)
        self.assertEqual(state["history"][0]["ref"],"299")
        self.assertFalse(prune(state,now))
        self.assertTrue(prune(state,now+DAY))
        self.assertEqual(state["read_samples"],[])
        self.assertIn("last_command",state)
        self.assertTrue(prune(state,now+7*DAY))
        self.assertFalse(state["history"])
        self.assertNotIn("last_command",state)
        self.assertFalse(prune(state,now+8*DAY))

    def test_denominators_and_legacy_events(self):
        state={"history":[{"result":"matched","timing":{"total":9999},"time":100}]}
        for n,result in enumerate(("matched","different","unknown","matched","sent","superseded")):
            remember(state,dict(result=result,time=100,timing={"total":1000*n}),str(n))
        for value,success in [(12,True),(73,False),(24,True),(96,True)]:
            sample(state,100,value,success)
        self.assertEqual(summary(state,101),((3,4,24),(2,6,1500)))
        self.assertEqual(summary(state,101+7*DAY),((0,0,None),(0,0,None)))

    def test_budget_not_capped_at_2000(self):
        fields={k:[str(v)] for k,v in DEFAULTS.items()}
        for number in (30,2001,10000,100000):
            self.assertEqual(settings(dict(fields,daily_budget=[str(number)]))["daily_budget"],number)
        for invalid in ("29","3.4","0","-1","nan",str(2**53)):
            with self.assertRaises(ValueError):
                settings(dict(fields,daily_budget=[invalid]))
        with self.assertRaises(ValueError):
            settings(dict(fields,active_seconds=["5000"]))


class Telemetry(unittest.TestCase):
    setUp=fixtures.LampQueue.setUp
    queue=fixtures.LampQueue.queue
    check_results=fixtures.LampQueue.check_results

    def test_only_one_record_after_two_checks(self):
        self.queue(True)
        main.cycle()
        self.check_results("sent")
        self.assertEqual(len(main.state["read_samples"]),1)
        for value,expected in [("off","rechecking"),("high","matched")]:
            main.state["cache"][KEY]["next"]=0
            self.cli.return_value=[oven(value)]
            main.cycle()
            self.assertEqual(len(main.state["history"]),1)
            self.assertEqual(main.state["history"][0]["result"],expected)
        self.assertEqual(len(main.state["read_samples"]),3)
        html=main.page("health")
        self.assertEqual(html.count('class="st-command"'),1)
        self.assertIn("1 / 1",html)
        self.assertIn("3 / 3",html)
        self.assertNotIn("Przerwa przed sprawdzeniem światła",html)

    def test_panel_command_and_missing_device(self):
        main.operation=dict(kind="send",key=KEY,cmd=dict(component="main",command="stop",arguments=["private"]))
        main.cycle()
        main.state["cache"][KEY]["next"]=0
        self.cli.return_value=[]
        main.cycle()
        row,=main.state["history"]
        self.assertEqual((row["origin"],row["result"]),("Panel","unknown"))
        self.assertNotIn("private",str(row))
        self.assertNotIn("ref",main.state["last_command"])

    def test_failed_poll_not_in_median(self):
        main.state["cache"][KEY]["next"]=0
        self.cli.side_effect=main.Failure("429")
        main.cycle()
        self.assertEqual(summary(main.state,main.time.time())[0][:2],(1,2))
        self.assertEqual(main.state["quota"],1)

    def test_form_accepts_large_budget(self):
        with patch.dict(main.opts, daily_budget=12000):
            html=main.page("settings")
            self.assertIn('name="daily_budget" value="12000" min="30" step="1"',html)
            self.assertNotIn('max="None"',html)
            self.assertIn('max="1440"',html)

    def test_pair_help_only_visible_with_code(self):
        html=main.page("settings")
        self.assertIn('<ha-select id="language"',html)
        self.assertIn('id="pair-result" class="card-content" hidden',html)
        self.assertNotIn("Wpisz kod",html.split('id="pair-result"')[0])
        self.assertIn("Wpisz kod",html.split('id="pair-result"')[1].split('</div>')[0])

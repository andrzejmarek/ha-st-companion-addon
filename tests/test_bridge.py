import unittest, tempfile, pathlib, sys
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"st_companion"))
import main as m
from model import extract, interval, catalog

def fixture(mode="run",kind="oven"):
    cap={"id":kind+"OperatingState","status":{"machineState":{"value":mode},kind+"JobState":{"value":"heat"},"completionTime":{"value":"2026-01-01T00:00:00Z"}}}
    return {"deviceId":"1"*36,"label":"<test>","components":[{"id":"main","capabilities":[cap]}]}

class Tests(unittest.TestCase):
    def setUp(self):
        m.opts=dict(idle_minutes=10,active_seconds=90,daily_budget=300)
        m.state=dict(catalog=catalog([fixture()]),selected=["1"*36],cache={})
        m.status="ready"
        m.discover=False
        m.busy=False
        m.auth=None
        m.pending.clear()
        m.operation=m.preview=None
        m.notice=""
    def test_filter(self):
        self.assertEqual(catalog([fixture(kind="washer")])["1"*36]["kind"],"washer")
        self.assertIn("&lt;test&gt;",m.page())
    def test_intervals(self):
        for mode,delay in [("run",90),("ready",600),("pause",90)]:
            parts=extract(fixture(mode),"oven")
            self.assertEqual(interval(parts,0,m.opts),delay)
        self.assertIsNone(extract(fixture("stop","dishwasher"),"dishwasher")["main"]["end"])
    def test_callback(self):
        self.assertEqual(m.callback("http://localhost:61973/finish?code=abc",61973),"/finish?code=abc")
        for host in ("example.com","localhost:61974","localhost:61973@evil.test"):
            with self.assertRaises(ValueError):m.callback("http://"+host+"/finish?code=abc",61973)
    @patch("main.save")
    def test_caching(self,_):
        with patch("main.cli",return_value=[fixture()]) as cli:
            m.cycle()
            m.cycle()
            cli.assert_called_once_with(["1"*36])
            self.assertEqual(m.status,"ok")
    @patch("main.save")
    def test_limit(self,_):
        with patch("main.cli",side_effect=m.Failure("429")) as cli:
            m.cycle()
            m.cycle()
            self.assertEqual(cli.call_count,1)
            self.assertEqual(m.state["quota"],1)
    @patch("main.save")
    def test_empty(self,_):
        m.state["selected"]=[]
        with patch("main.cli") as cli:
            m.cycle()
            cli.assert_not_called()
    def test_private(self):
        with tempfile.TemporaryDirectory() as d:
            m.data=pathlib.Path(d)
            m.snapshot=m.data/"snapshot"
            m.save()
            self.assertNotIn("catalog",m.snapshot.read_text())
            self.assertNotIn("test",m.snapshot.read_text())
    @patch("main.save")
    def test_force(self,_):
        key="1"*36
        m.state["cache"][key]={"next":m.time.time()+500,"seen":m.time.time()-65}
        with patch("main.cli",return_value=[fixture()]) as cli:
            m.pending.add(key)
            m.cycle()
            m.pending.add(key)
            m.cycle()
            cli.assert_called_once_with([key])
    @patch("main.save")
    def test_backoff_manual(self,_):
        m.state["after"]=m.time.time()+300
        m.pending.update(m.state["selected"])
        with patch("main.cli") as cli:
            m.cycle()
            cli.assert_not_called()
            self.assertFalse(m.pending)
    def test_selection(self):
        now=m.time.time()
        with tempfile.TemporaryDirectory() as d:
            folder=pathlib.Path(d)
            (folder/"st_companion_refresh_all").touch()
            self.assertEqual(m.collect(folder,["a","b"],now),{"a","b"})
            self.assertFalse(m.collect(folder,["a","b"],now))
            (folder/"st_companion_refresh_b").touch()
            self.assertEqual(m.collect(folder,["a","b"],now),{"b"})
            self.assertEqual(m.due(["a","b"],{"a":{"next":now+300},"b":{"next":now+300}},{"b"},now),["b"])
    @patch("main.save")
    def test_budget_manual(self,_):
        m.state.update(day=m.datetime.now(m.timezone.utc).date().isoformat(),calls=300)
        m.pending.update(m.state["selected"])
        with patch("main.cli") as cli:
            m.cycle()
            cli.assert_not_called()
            self.assertEqual(m.status,"budget")
    @patch("main.save")
    def test_preview_cancel_send(self,_):
        k="1"*36
        m.state["definitions"]={"ovenOperatingState:1":{"example":{"arguments":[]}}}
        f={"target":[k],"idx":["0"],"cmd":["example"]}
        with patch("main.cli",return_value=None) as cli:
            m.handle("preview",f)
            self.assertIn("Potwierdź",m.page())
            m.handle("cancel",{})
            cli.assert_not_called()
            m.handle("preview",f)
            nonce=m.preview["nonce"]
            m.handle("send",{"target":[nonce]})
            m.cycle()
            self.assertEqual(cli.call_count,1)
            with self.assertRaises(ValueError):
                m.handle("send",{"target":[nonce]})
    @patch("main.save")
    def test_bad_args(self,_):
        m.state["definitions"]={"ovenOperatingState:1":{"example":{"arguments":[{"schema":{"type":"number","maximum":10}}]}}}
        for arg in ("[12]","[true]","{}","[]","[NaN]"):
            with self.assertRaises(ValueError):
                m.handle("preview",{"target":["1"*36],"idx":["0"],"cmd":["example"],"args":[arg]})
        self.assertIsNone(m.operation)
    @patch("main.save")
    def test_settings(self,_):
        fields={k:[str(v)] for k,v in m.DEFAULTS.items()}
        fields["active_seconds"]=["60"]
        m.handle("settings",fields)
        self.assertEqual(m.opts["active_seconds"],60)
        fields["idle_minutes"]=["0"]
        with self.assertRaises(ValueError):m.handle("settings",fields)
        m.handle("defaults",{})
        self.assertEqual(m.opts,m.DEFAULTS)
    @patch("main.save")
    def test_discovery(self,_):
        rows=[fixture(),dict(fixture(kind="tv"),deviceId="2"*36)]
        m.discover=True
        with patch("main.cli",return_value=rows):
            m.cycle()
            m.cycle()
        self.assertEqual(len(m.state["catalog"]),2)
        self.assertEqual(len(m.state["selected"]),1)
        self.assertIn("Atrybuty · 3",m.page())
    def test_attributes(self):
        key="1"*36
        rows=m.attributes(fixture())+[["main.secret.token","•••",None,None],["cavity-01.foo.bar","",None,None]]
        m.state.update(attributes={key:rows},cache={key:dict(parts={},seen=1)})
        with tempfile.TemporaryDirectory() as folder,patch.object(m,"data",pathlib.Path(folder)),patch.object(m,"snapshot",pathlib.Path(folder)/"snap"):
            f={"target":[key],"attr":[rows[0][0],rows[-1][0]],"revision":["0"]}
            m.handle("entities",f)
            self.assertEqual(len(m.json.loads(m.snapshot.read_text())["devices"][key]["raw"]),2)
            with self.assertRaises(ValueError): m.handle("entities",f)
            with self.assertRaises(ValueError): m.handle("entities",dict(f,revision=["1"],attr=[rows[-2][0]]))
            m.handle("entities",dict(f,revision=["1"],attr=[]))
            self.assertFalse(m.exported(m.state,key))

    def profile_values(self,cap,base,attrs,kind="other"):
        key="1"*36
        m.state["catalog"][key].update(kind=kind,caps=[["main",cap,1]])
        m.state["cache"][key]=dict(parts={"main":base},seen=123,next=1234)
        m.state["attributes"]={key:[["main."+name,str(value),unit,None] for name,value,unit in attrs]}
        return m.normalized(m.state,key)["parts"]["main"]

    def test_silence_not_disabled(self):
        for power,expected in [("off",None),("on",False)]:
            p=self.profile_values("soundDetection",{"power":power},[
                ("soundDetection.soundDetected","noSound",None),
                ("soundDetection.soundDetectionState","enabled",None)])
            self.assertIs(p["detected"],expected)
            self.assertEqual(p["listening"],power=="on")
        p=self.profile_values("soundDetection",{"power":"on"},[("soundDetection.soundDetected","detected",None)])
        self.assertIs(p["detected"],True)

    def test_zero_lux(self):
        p=self.profile_values("illuminanceMeasurement",{"illuminance":0,"mode":"unknown"},
                              [("relativeBrightness.brightnessIntensity",1,"level")])
        self.assertEqual(p,{"illuminance":0,"brightness":1,"mode":"online"})

    def test_stopped_dishwasher(self):
        p=self.profile_values("dishwasherOperatingState",{"mode":"stop","power":"off","phase":"prewash"},
            [("samsungce.dishwasherWashingCourse.washingCourse","eco",None),
             ("samsungce.dishwasherOperation.remainingTime",230,"min")],"dishwasher")
        self.assertEqual((p["program"],p["remaining"],p["phase"],p["end"]),("eco",0,"idle",None))

    def test_running_dishwasher(self):
        p=self.profile_values("dishwasherOperatingState",{"mode":"run","power":"on"},
            [("samsungce.dishwasherOperation.progressPercentage",42,None),
             ("samsungce.dishwasherOperation.remainingTime",420,"s")],"dishwasher")
        self.assertEqual((p["progress"],p["remaining"]),(42,7))

    def test_oven_inactive(self):
        p=self.profile_values("ovenOperatingState",{"mode":"ready","temperature":0,"target":0,"remote":"false"},
            [("samsungce.doorState.doorState","closed",None),("samsungce.kidsLock.lockState","locked",None)],"oven")
        self.assertEqual((p["temperature"],p["target"],p["door"],p["child_lock"],p["remote"]),(None,None,False,True,False))

    def test_ha_components_and_form_fields(self):
        key="1"*36
        self.assertIn('<ha-list-nav',m.page())
        self.assertIn('href="?view=device.'+key+'"',m.page())
        self.assertIn('<ha-list-item-base',m.page('device.'+key))
        self.assertIn('<ha-expansion-panel',m.page('commands.'+key))
        self.assertIn('<ha-switch name="id"',m.page('selection'))
        for field in m.DEFAULTS:
            self.assertEqual(m.page('settings').count('name="'+field+'"'),1)
        self.assertIn('src="./icon.png"',m.page())
        self.assertNotIn('fonts.googleapis',m.page())

    def test_views_are_isolated(self):
        key="1"*36
        self.assertNotIn("Zapisz encje",m.page())
        for route,label in [("selection","Zapisz wybór"),("health","HTTP 429"),("settings","Zapisz zmiany"),
                            ("attributes."+key,"Zapisz encje"),("device."+key,"Informacje o urządzeniu"),
                            ("commands."+key,"Pobierz polecenia")]:
            self.assertIn(label,m.page(route))
        self.assertNotIn("<script>alert",m.page("device.<script>alert"))

    @patch("main.save")
    def test_conflicting_tabs(self,_):
        m.state["revision"]=2
        m.handle("save",{"version":["1"]})
        self.assertEqual(m.state["selected"],["1"*36])
        self.assertIn("innej karcie",m.notice)

    @patch("main.save")
    def test_typed_preview(self,_):
        m.state["definitions"]={"ovenOperatingState:1":{"example":{"arguments":[{"schema":{"type":"number"}}]}}}
        with patch("main.cli") as cli:
            m.handle("preview",{"target":["1"*36],"idx":["0"],"cmd":["example"],"count":["1"],"arg0":["12"]})
            self.assertEqual(m.preview["cmd"]["arguments"],[12])
            cli.assert_not_called()

    def test_notice_does_not_follow_navigation(self):
        m.notice="Test potwierdzenia"
        self.assertIn(m.notice,m.page("health",True))
        self.assertNotIn(m.notice,m.page("settings",False))

    def test_registry_placeholder(self):
        key="1"*36
        m.state["entities"]={key:["main.example.reading"]}
        page=m.page("attributes."+key)
        self.assertIn('data-attribute="main.example.reading">Oczekuje na HA',page)

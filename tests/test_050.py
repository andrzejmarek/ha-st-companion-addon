import hmac
import json
from pathlib import Path
import sys
import time
import unittest
from unittest.mock import patch
from threading import Thread
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"st_companion"))
import main
from controls import build,prepare,outcome
from transport import authenticate
from schedule import batch,schedule
from features import DEFAULTS

KEY="2"*36
def device(caps):
    return {"label":"Demo","deviceId":KEY,"components":[{"id":"main","capabilities":[
        {"id":name,"version":1,"status":{k:{"value":v} for k,v in info.items()}}
        for name,info in caps.items()]}]}

def oven(level="off",remote=False):
    return device({"ovenOperatingState":{"machineState":"ready"},
        "samsungce.lamp":{"brightnessLevel":level,"supportedBrightnessLevel":["off","high"]},
        "samsungce.ovenMode":{"supportedOvenModes":["Convection","NoOperation"],"ovenMode":"Convection"},
        "samsungce.ovenOperatingState":{"operationTime":"01:15:00","operatingState":"ready"},
        "samsungce.doorState":{"doorState":"closed"},
        "samsungce.kitchenModeSpecification":{"specification":{"single":[{"mode":"Convection",
         "supportedOperations":["set","start"],"supportedOptions":{"temperature":{"C":{"min":30,"max":275,"resolution":5}}}}]}},
        "ovenSetpoint":{"ovenSetpoint":160},"remoteControlStatus":{"remoteControlEnabled":remote}})

def specs(row):
    return build(row,main.catalog([row])[KEY])

class Controls(unittest.TestCase):
    def test_lamp(self):
        lamp=specs(oven())["main.lamp"]
        self.assertEqual(prepare(lamp,True)["arguments"],["high"])
        self.assertEqual(outcome(lamp,True,None),"different")
        self.assertEqual(outcome(specs(oven("high"))["main.lamp"],True,None),"matched")
        for value in (1,"high",None):
            with self.assertRaises(ValueError):prepare(lamp,value)

    def test_heat(self):
        with self.assertRaises(ValueError):prepare(specs(oven())["main.start"],None)
        rows=specs(oven(remote=True))
        self.assertTrue(rows["main.start"]["arm"])
        self.assertEqual(prepare(rows["main.time"],75)["arguments"],["01:15:00"])
        self.assertEqual(prepare(rows["main.target"],160.0)["arguments"],[160])
        self.assertEqual(prepare(rows["main.mode"],"Termoobieg")["arguments"],["Convection"])
        for value in (False,0,500,164.5,float("nan"),"100"):
            with self.assertRaises(ValueError):prepare(rows["main.target"],value)

    def test_dishwasher(self):
        row=device({"remoteControlStatus":{"remoteControlEnabled":True},
          "dishwasherOperatingState":{"machineState":"stop","supportedMachineStates":["run","stop"]},
          "samsungce.dishwasherWashingOptions":{"supportedList":["selectedZone","sanitize"],
             "selectedZone":{"value":"all","settable":["all","lower"]},"sanitize":{"value":True,"settable":[True,False]}}})
        controls=specs(row)
        self.assertNotIn("main.pause",controls)
        self.assertEqual(prepare(controls["main.start"],None)["arguments"],["run"])
        self.assertEqual(prepare(controls["main.sanitize"],False)["arguments"],[False])
        self.assertEqual(prepare(controls["main.selectedZone"],"Dolny kosz")["arguments"],["lower"])
        with self.assertRaises(KeyError):prepare(controls["main.selectedZone"],"Górny kosz")

    def test_media(self):
        row=device({"switch":{"switch":"on"},"audioVolume":{"volume":18},
          "samsungvd.audioInputSource":{"supportedInputSources":["wifi","bluetooth"],"inputSource":"wifi"}})
        controls=specs(row)
        self.assertIn("main.next",controls)
        self.assertEqual(prepare(controls["main.player"],["audioVolume",21])["arguments"],[21])
        with self.assertRaises(ValueError):prepare(controls["main.player"],["source","hdmi"])
        with self.assertRaises(ValueError):prepare(controls["main.player"],["audioVolume",125])

    def test_signature(self):
        key=bytes(range(32))
        raw=json.dumps({"time":1,"nonce":"a"*32}).encode()
        sig=hmac.digest(key,raw,"sha256").hex()
        used={}
        self.assertEqual(authenticate(raw,sig,key,used,1)["time"],1)
        for data,now,seen in [(raw,1,used),(raw+b" ",1,{}),(raw,30,{})]:
            with self.assertRaises(ValueError):authenticate(data,sig,key,seen,now)

    def test_quota(self):
        state={"selected":[KEY],"cache":{},"catalog":main.catalog([device({"switch":{},"soundDetection":{}})])}
        item={"parts":{"main":{"power":"on","mode":"detected"}}}
        state["cache"][KEY]=item
        schedule(state,KEY,item,0,DEFAULTS)
        self.assertEqual(item["next"],600)
        state["calls"]=288
        self.assertFalse(batch(state,[KEY],2000,DEFAULTS))
        self.assertEqual(item["next"],86400)

    @patch("main.save")
    def test_rpc_and_verify(self,_):
        main.state=dict(catalog=main.catalog([oven()]),selected=[KEY],cache={})
        main.opts=DEFAULTS.copy()
        main.status="ready"
        main.pending.clear()
        main.busy=main.discover=False
        main.operation=None
        main.wake.clear()
        with patch("main.cli",side_effect=[[oven()],None,[oven("high")]]) as cli:
            main.cycle()
            req=dict(action="control",device=KEY,control="main.lamp",value=True)
            result=[]
            t=Thread(target=lambda:result.append(main.submit(req)),daemon=True)
            t.start()
            self.assertTrue(main.wake.wait(2))
            main.cycle()
            t.join(2)
            self.assertEqual(result,["sent"])
            self.assertEqual(main.state["last_command"]["result"],"sent")
            main.state["cache"][KEY]["next"]=0
            main.cycle()
            self.assertEqual(main.state["last_command"]["result"],"matched")
            self.assertEqual(cli.call_count,3)
            self.assertEqual(main.submit(dict(req,control="main.start",value=None)),main.state["cache"][KEY]["controls"]["main.start"]["blocked"])
            self.assertNotIn("cmd",main.public(KEY)["controls"]["main.lamp"])
            self.assertIn("Sterowanie w Home Assistant",main.page("commands."+KEY))
            self.assertIn("Stan zgodny",main.page("health"))

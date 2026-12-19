"""One capability-based registry for both HA discovery and command validation."""
import math
from profiles import profile, flag

FAMILIES = {
    "oven": "Piekarnik", "dishwasher": "Zmywarka", "washer": "Pralka",
    "dryer": "Suszarka", "tv": "Multimedia", "soundbar": "Soundbar",
    "audio": "Czujnik dźwięku", "light": "Czujnik światła",
    "hub": "Centrala", "other": "Urządzenie",
}
GUARD = "Włącz Smart Control na urządzeniu i odśwież stan."
MODE = {"Convection":"Termoobieg","Conventional":"Góra i dół","LargeGrill":"Duży grill",
        "SmallGrill":"Mały grill","KeepWarm":"Podtrzymywanie ciepła","Bottom":"Grzanie dolne",
        "EcoConvection":"Termoobieg Eco","SteamCook":"Gotowanie na parze","Defrost":"Rozmrażanie",
        "SteamConvection":"Termoobieg z parą","FanGrill":"Grill z wentylatorem",
        "TopHeatPluseConvection":"Góra i termoobieg","BottomHeatPluseConvection":"Dół i termoobieg",
        "BottomConvection":"Dół i termoobieg","ProveDough":"Wyrastanie ciasta",
        "PizzaCook":"Pizza","Drying":"Suszenie","AirFryer":"Frytkownica powietrzna",
        "auto":"Automatyczny","eco":"Eco","intensive":"Intensywny","delicate":"Delikatny",
        "express":"Ekspresowy","preWash":"Płukanie wstępne","selfClean":"Samoczyszczenie",
        "extraSilence":"Cichy","lower":"Dolny kosz","upper":"Górny kosz","all":"Całość"}

def strings(seq):
    return [s for s in seq if isinstance(s,str) and 0<len(s)<128] if isinstance(seq,list) else []

def build(row, meta):
    """Use full status before display truncation. Never copy raw specs to /share."""
    out={}
    kind=profile(meta)
    components={p["id"]:{c["id"]:{k:v.get("value") for k,v in (c.get("status") or {}).items() if isinstance(v,dict)}
                         for c in p["capabilities"] if c.get("version",1)==1} for p in row["components"]}
    main=components.get("main",{})
    remote=flag(main.get("remoteControlStatus",{}).get("remoteControlEnabled")) is True
    for part,caps in components.items():
        if part not in ("main","cavity-01"): continue
        def add(key,domain,label,cap,cmd,value=None,*,check=False,options=None,**extra):
            if cap not in caps: return
            spec=dict(domain=domain,label=label,value=value,cap=cap,cmd=cmd,part=part,**extra)
            if check and not remote: spec["blocked"]=GUARD
            if options is not None:
                if not options:return
                table={MODE.get(x,x):x for x in options}
                spec.update(options=list(table),mapping=table,value=next((k for k,v in table.items() if v==value),None))
            out[part+"."+key]=spec
        def buttons(cap,verbs):
            for name,verb,report,label in verbs:
                add(name,"button",label,cap,verb,check=name=="start",expected=report,
                    observed=caps[cap].get("operatingState",caps[cap].get("machineState")) if cap in caps else None,
                    arm=name=="start" and kind=="oven")
        if kind=="oven":
            lamp=caps.get("samsungce.lamp",{})
            levels=strings(lamp.get("supportedBrightnessLevel"))
            on=next((x for x in ("high","on","mid","low") if x in levels),None)
            if on and "off" in levels:
                add("lamp","light","Światło komory","samsungce.lamp","setBrightnessLevel",
                    flag(lamp.get("brightnessLevel")),pair=["off",on])
            cfg=main.get("samsungce.kitchenModeSpecification",{}).get("specification") or {}
            oven=caps.get("samsungce.ovenMode",{})
            current=oven.get("ovenMode")
            zones=["lower"] if part!="main" else ["single","upper"]
            modes=[m for z in zones for m in cfg.get(z,[]) if isinstance(m,dict)] if isinstance(cfg,dict) else []
            choices=[x for x in strings(oven.get("supportedOvenModes")) if x not in ("NoOperation","Others","Autocook","Drain","Descale")
                     and (not modes or any(m.get("mode")==x and "set" in m.get("supportedOperations",[]) for m in modes))]
            add("mode","select","Tryb pieczenia","samsungce.ovenMode","setOvenMode",current,options=choices,check=True)
            ranges=[m.get("supportedOptions",{}).get("temperature",{}).get("C") for m in modes if m.get("mode")==current]
            ranges=[v for v in ranges if isinstance(v,dict) and all(type(v.get(k)) in (int,float) for k in ("min","max"))]
            lo=max([r["min"] for r in ranges] or [30])
            hi=min([r["max"] for r in ranges] or [250])
            step=max([r.get("resolution") or 1 for r in ranges] or [5])
            temp=caps.get("ovenSetpoint",{}).get("ovenSetpoint")
            add("target","number","Ustaw temperaturę","ovenSetpoint","setOvenSetpoint",temp or None,
                check=True,minimum=lo,maximum=hi,step=step,unit="°C")
            if (not ranges or hi<lo) and part+".target" in out:
                out[part+".target"].update(blocked="Najpierw wybierz tryb z zakresem temperatury.",minimum=30,maximum=250)
            op="samsungce.ovenOperatingState"
            clock=caps.get(op,{}).get("operationTime")
            minutes=None
            if isinstance(clock,str) and clock.count(":")==2 and clock.replace(":","").isdigit():
                h,m,_=clock.split(":")
                minutes=int(h)*60+int(m) or None
            add("time","number","Czas pracy",op,"setOperationTime",minutes,minimum=1,maximum=720,step=1,unit="min",check=True)
            buttons(op,[("start","start","running","Uruchom · potwierdź drugim naciśnięciem"),
                        ("pause","pause","paused","Wstrzymaj"),("stop","stop","ready","Zatrzymaj")])
            if part+".start" in out:
                spec=out[part+".start"]
                if (current not in choices or not minutes or spec["observed"] not in ("ready","paused")
                        or flag(main.get("samsungce.doorState",{}).get("doorState")) is not False):
                    spec["blocked"]="Sprawdź tryb, czas, stan pracy i zamknięcie drzwi."
            mw=caps.get("samsungce.microwavePower",{})
            if "samsungce.microwavePower" in caps:
                values=strings(mw.get("supportedPowerLevels"))
                add("microwave","select","Ustaw moc mikrofal","samsungce.microwavePower","setPowerLevel",
                    mw.get("powerLevel"),options=values,check=True)
        if part!="main": continue
        if kind in ("washer","dryer","dishwasher"):
            add("power","switch","Zasilanie urządzenia","switch",["off","on"],flag(caps.get("switch",{}).get("switch")))
            cap=kind+"OperatingState"
            allowed=caps.get(cap,{}).get("supportedMachineStates")
            buttons(cap,[(a,"setMachineState",b,t) for a,b,t in (("start","run","Uruchom"),("pause","pause","Wstrzymaj"),("stop","stop","Zatrzymaj")) if not allowed or b in allowed])
        if kind=="dishwasher":
            cap="samsungce.dishwasherWashingCourse"
            vals=caps.get(cap,{})
            add("course","select","Wybierz program",cap,"setWashingCourse",vals.get("washingCourse"),
                options=strings(vals.get("supportedCourses")),check=True)
            add("mute","switch","Wyciszenie","audioMute",["unmute","mute"],muted(caps))
            add("auto","switch","Automatyczne otwieranie drzwi","samsungce.autoDoorRelease",["disable","enable"],
                flag(caps.get("samsungce.autoDoorRelease",{}).get("autoDoorReleaseEnabled")),check=True)
            cap="samsungce.dishwasherWashingOptions"
            opts=caps.get(cap,{})
            for k,title in (("selectedZone","Strefa mycia"),("speedBooster","Przyspieszenie"),("sanitize","Dezynfekcja")):
                if k not in (opts.get("supportedList") or []):continue
                option=opts.get(k) or {}
                if not isinstance(option,dict):continue
                values=option.get("settable") or []
                if k=="selectedZone":
                    add(k,"select",title,cap,"setSelectedZone",option.get("value"),options=strings(values),check=True)
                elif True in values and False in values:
                    add(k,"switch",title,cap,"set"+k[0].upper()+k[1:],flag(option.get("value")),check=True)
        if kind=="audio":
            add("listen","switch","Analiza dźwięku","soundDetection",["disableSoundDetection","enableSoundDetection"],
                flag(caps.get("soundDetection",{}).get("soundDetectionState")))
            if caps.get("switch",{}).get("switch") in ("on","off"):
                add("power","switch","Zasilanie czujnika","switch",["off","on"],flag(caps["switch"]["switch"]))
        if kind in ("tv","soundbar"):
            src=caps.get("samsungvd.mediaInputSource",{})
            sources={x.get("name") or x["id"]:x["id"] for x in (src.get("supportedInputSourcesMap") or [])
                     if isinstance(x,dict) and isinstance(x.get("id"),str)}
            audio=caps.get("samsungvd.audioInputSource",{})
            current=src.get("inputSource") or audio.get("inputSource")
            playback=caps.get("mediaPlayback",{})
            cmds=strings(playback.get("supportedPlaybackCommands"))
            features=[c for c in ("switch","audioVolume","audioMute") if c in caps]+[c for c in ("play","pause","stop") if c in cmds]
            if sources:features.append("source")
            value=dict(power=caps.get("switch",{}).get("switch"),mute=muted(caps),volume=caps.get("audioVolume",{}).get("volume"),
                       source=next((k for k,v in sources.items() if v==current),current),playback=playback.get("playbackStatus"))
            if features:
                add("player","media_player","Multimedia",next(c for c in ("switch","audioVolume","audioMute","mediaPlayback","samsungvd.mediaInputSource") if c in caps),
                    "media",value,features=features,sources=sources)
            if len(strings(audio.get("supportedInputSources")))>1:
                add("next","button","Następne źródło","samsungvd.audioInputSource","setNextInputSource",observed=current)
    return out

def muted(caps):
    return {"muted":True,"unmuted":False}.get(caps.get("audioMute",{}).get("mute"))

def prepare(spec,value):
    if spec.get("blocked"):raise ValueError(spec["blocked"])
    domain=spec["domain"]
    cap,cmd,args=spec["cap"],spec["cmd"],[]
    if domain=="media_player":
        feature,param=value
        if feature not in spec["features"]:raise ValueError
        cap=feature
        if feature in ("play","pause","stop"):
            cap,cmd="mediaPlayback",feature
        elif feature in ("switch","audioMute") and type(param) is bool:
            cmd=({"switch":["off","on"],"audioMute":["unmute","mute"]}[feature])[param]
        elif feature=="audioVolume" and type(param) is int and 0<=param<=100:
            cmd,args="setVolume",[param]
        elif feature=="source":
            cap,cmd,args="samsungvd.mediaInputSource","setInputSource",[spec["sources"][param]]
        else: raise ValueError
    elif domain=="button":
        if value is not None: raise ValueError
        if cmd=="setMachineState":args=[spec["expected"]]
    elif domain=="select":
        args=[spec["mapping"][value]]
    elif domain=="number":
        if (type(value) not in (float,int) or not math.isfinite(value) or
            not spec["minimum"]<=value<=spec["maximum"] or (value-spec["minimum"])%spec["step"]):raise ValueError
        args=[f"{int(value)//60:02}:{int(value)%60:02}:00" if cmd=="setOperationTime" else int(value)]
    elif domain in ("light","switch") and type(value) is bool:
        if isinstance(cmd,list):cmd=cmd[value]
        else:args=[spec.get("pair",[False,True])[value]]
    else: raise ValueError
    return dict(component=spec["part"],capability=cap,command=cmd,arguments=args)

def outcome(spec,value,previous):
    if not spec:return "unknown"
    actual=spec["value"]
    if spec["domain"]=="button":
        if "expected" not in spec:return "matched" if spec.get("observed")!=previous and spec.get("observed") else "unknown"
        actual,value=spec.get("observed"),spec["expected"]
    elif spec["domain"]=="media_player":
        feature,value=value
        if feature in ("play","pause","stop"):
            actual,value=actual["playback"],feature
        else:
            actual=actual[{"switch":"power","audioVolume":"volume","audioMute":"mute","source":"source"}[feature]]
            if feature=="switch":value="on" if value else "off"
    return "unknown" if actual is None else "matched" if actual==value else "different"

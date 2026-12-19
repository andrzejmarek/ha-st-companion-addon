"""Translate device metadata and restrict operations to advertised commands."""
import json,re,math

DEFAULTS=dict(idle_minutes=5,on_seconds=60,active_seconds=30,final_seconds=15,
              offline_minutes=15,backoff_minutes=60,daily_budget=300,sensor_minutes=10)
LIMITS=dict(idle_minutes=(1,1440),on_seconds=(30,3600),active_seconds=(15,3600),
            final_seconds=(15,600),offline_minutes=(5,1440),backoff_minutes=(60,1440),
            daily_budget=(30,None),sensor_minutes=(1,1440))
LABELS=["Spoczynek · min","Włączone · s","Praca · s","Ostatnie 5 min · s",
        "Offline · min","Przerwa po 429 · min","Budżet CLI na dobę","Czujniki TV · min"]
SENSITIVE=re.compile(r"password|credential|secret|token|privatekey|accesskey|pincode|passcode|authorization|streamurl|bearer |https?://[^ ]*[?&](sig|key|auth)=|wifiPassword",re.I)

def settings(fields):
    values={k:int(fields[k][0]) for k in DEFAULTS}
    # Keep the counter exact across Python, JSON and the browser.
    if values["daily_budget"].bit_length()>53:
        raise ValueError
    if not all(lo<=values[k] and (hi is None or values[k]<=hi) for k,(lo,hi) in LIMITS.items()):
        raise ValueError
    return values

def capabilities(row):
    return [(part["id"],cap["id"],int(cap.get("version") or 1))
            for part in row.get("components",[]) for cap in part.get("capabilities",[])
            if re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.-]*",cap["id"])]

def attributes(row):
    out=[]
    for part in row.get("components",[]):
        for cap in part.get("capabilities",[]):
            for name,obj in (cap.get("status") or {}).items():
                label=".".join((part["id"],cap["id"],name))
                if not isinstance(obj,dict): obj={"value":obj}
                val=obj.get("value")
                if isinstance(val,(dict,list)):
                    val=json.dumps(val,ensure_ascii=False)
                if SENSITIVE.search(label) or (isinstance(val,str) and SENSITIVE.search(val)):
                    val="•••"
                out.append([label,str(val)[:8192] if val is not None else "",obj.get("unit"),obj.get("timestamp")])
    return out

def generic(row,health):
    caps={c["id"]:c.get("status") or {} for part in row["components"] if part["id"]=="main" for c in part["capabilities"]}
    values={"mode":health or "unknown","power":None}
    for cap,attr,key in [("switch","switch","power"),("audioVolume","volume","volume"),
                         ("audioMute","mute","mute"),("mediaInputSource","inputSource","source"),
                         ("illuminanceMeasurement","illuminance","illuminance"),
                         ("soundPressureLevel","soundPressureLevel","sound"),
                         ("mediaPlayback","playbackStatus","playback")]:
        obj=caps.get(cap,{}).get(attr)
        if isinstance(obj,dict) and isinstance(obj.get("value"),(str,int,float,bool)):
            values[key]=obj["value"]
    return {"main":values}

def command(meta,definitions,index,name,raw):
    if not 0<=index<len(meta["caps"]): raise ValueError
    part,cap,version=meta["caps"][index]
    spec=definitions[f"{cap}:{version}"][name]
    if spec.get("sensitive") or SENSITIVE.search(name+cap) or not re.fullmatch(r"[A-Za-z0-9_.-]+",name):
        raise ValueError
    args=json.loads(raw)
    params=spec.get("arguments") or []
    if not isinstance(args,list) or len(args)>len(params): raise ValueError
    for i,par in enumerate(params):
        if i>=len(args):
            if not par.get("optional"): raise ValueError
            continue
        val=args[i]
        schema=par.get("schema",{})
        typ=schema.get("type")
        if typ not in ("string","integer","number","boolean"): raise ValueError
        if type(val) not in {"string":(str,),"integer":(int,),"number":(int,float),"boolean":(bool,)}[typ]:
            raise ValueError
        if "enum" in schema and val not in schema["enum"]: raise ValueError
        if typ in ("integer","number") and (not math.isfinite(val) or val<schema.get("minimum",-1e9) or val>schema.get("maximum",1e9)):
            raise ValueError
        if typ=="string" and not schema.get("minLength",0)<=len(val)<=min(256,schema.get("maxLength",256)):
            raise ValueError
    return {"component":part,"capability":cap,"command":name,"arguments":args}

def selectable(state,key):
    return {name:[value,unit,stamp] for name,value,unit,stamp in state.get("attributes",{}).get(key,[])
            if value!="•••" and not SENSITIVE.search(name) and not SENSITIVE.search(str(value))}

def exported(state,key):
    available=selectable(state,key)
    return {name:available.get(name) for name in state.get("entities",{}).get(key,[])}

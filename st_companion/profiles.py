"""Default readings for the supported device families. Keep raw values separate."""
import math
from datetime import datetime

ACTIVE={"run","running","active","pause","paused"}

def profile(meta):
    if meta.get("kind","other")!="other": return meta["kind"]
    caps={c[1] for c in meta.get("caps",[])}
    if meta.get("type")=="HUB": return "hub"
    if "soundDetection" in caps: return "audio"
    if "illuminanceMeasurement" in caps: return "light"
    if "samsungvd.audioInputSource" in caps or "soundbar" in meta["name"].lower(): return "soundbar"
    if "audioVolume" in caps or "mediaInputSource" in caps: return "tv"
    return "other"

def number(value,lo=0,hi=1000000000):
    try:
        n=float(value)
        if math.isfinite(n) and lo<=n<=hi:
            return int(n) if n.is_integer() else n
    except (ValueError,TypeError,OverflowError):
        pass
    return None

def flag(value):
    text=str(value).lower()
    if text in ("true","on","enabled","open","opened","locked","detected","sound","sounddetected","yes","1","high","low","mid","extrahigh","dogbarking"): return True
    if text in ("false","off","disabled","closed","close","unlocked","notdetected","nosound","no","0"): return False
    return None

def normalized(state,key):
    item=state.get("cache",{}).get(key,{})
    meta=state["catalog"][key]
    kind=profile(meta)
    attrs={name:(v,u) for name,v,u,_ in state.get("attributes",{}).get(key,[]) if v!="•••"}
    parts={}
    for part,old in item.get("parts",{}).items():
        fields={k:v for k,v in old.items() if v is not None}
        def put(name,*paths,convert=str):
            for path in paths:
                full=part+"."+path
                if full not in attrs: continue
                value,unit=attrs[full]
                if value=="" or str(value).startswith(("[","{")): continue
                if name in ("temperature","target"):
                    value=number(value,-100,1000)
                    if value is not None and unit in ("F","°F"): value=round((value-32)*5/9,1)
                if name=="remaining" and unit in ("s","sec","seconds"):
                    value=number(value)
                    if value is not None: value=math.ceil(value/60)
                result=convert(value) if value is not None else None
                if result is not None:
                    fields[name]=result
                    return
        put("door","samsungce.doorState.doorState","contactSensor.contact","samsungce.autoDoorRelease.doorStatus",convert=flag)
        put("child_lock","samsungce.kidsLock.lockState","custom.kidsLock.kidsLock",convert=flag)
        put("auto_open","samsungce.autoDoorRelease.autoDoorReleaseEnabled",convert=flag)
        put("lamp","samsungce.lamp.brightnessLevel",convert=flag)
        put("detected","soundDetection.soundDetected","samsungvd.soundDetection.soundDetected",convert=flag)
        put("listening","soundDetection.soundDetectionState",convert=flag)
        put("brightness","relativeBrightness.brightnessIntensity",convert=number)
        put("channel","tvChannel.tvChannel")
        put("source","samsungvd.audioInputSource.inputSource","samsungvd.mediaInputSource.inputSource","mediaInputSource.inputSource")
        put("watts","powerMeter.power",convert=number)
        put("humidity","relativeHumidityMeasurement.humidity",convert=lambda x:number(x,0,100))
        put("rpm","custom.washerSpinLevel.washerSpinLevel","washerSpinLevel.washerSpinLevel")
        put("rinses","custom.washerRinseCycles.washerRinseCycles","washerRinseCycles.washerRinseCycles",convert=number)
        put("water_temp","custom.washerWaterTemperature.washerWaterTemperature","washerWaterTemperature.washerWaterTemperature")
        put("dry_level","custom.dryerDryLevel.dryerDryLevel","dryerDryLevel.dryerDryLevel")
        put("microwave","samsungce.microwavePower.powerLevel",convert=lambda x:number(x.rstrip("W ")))
        if "remote" in fields: fields["remote"]=flag(fields["remote"])
        if kind in ("washer","dryer","dishwasher","oven"):
            group=kind+"OperatingState."
            active=fields.get("mode") in ACTIVE and fields.get("power")!="off"
            put("program","samsungce.dishwasherWashingCourse.washingCourse","samsungce.washerCycle.washerCycle",
                "samsungce.dryerCycle.dryerCycle","ovenMode.ovenMode","samsungce.ovenMode.ovenMode",
                convert=lambda x:None if x in ("Others","NoOperation","none") else x)
            put("progress",group+"progress","samsungce.dishwasherOperation.progressPercentage","samsungce."+group+"progress",convert=lambda x:number(x,0,100))
            put("remaining","samsungce.dishwasherOperation.remainingTime","samsungce."+group+"remainingTime",convert=number)
            if not active:
                fields.update(phase="idle",end=None)
                for name in ("remaining","progress"):
                    if name in fields: fields[name]=0
            elif fields.get("end"):
                try:
                    seconds=datetime.fromisoformat(str(fields["end"]).replace("Z","+00:00")).timestamp()-item["seen"]
                    if seconds<=0: fields["end"]=None
                    elif "remaining" not in fields: fields["remaining"]=math.ceil(seconds/60)
                except (ValueError,TypeError,OverflowError,KeyError):fields["end"]=None
            if kind=="oven":
                put("temperature","temperatureMeasurement.temperature",convert=number)
                put("target","ovenSetpoint.ovenSetpoint",convert=number)
                for name in ("temperature","target"):
                    if fields.get(name) in (0,"0") and not active: fields[name]=None
        elif kind=="audio":
            if fields.get("power")=="off" or fields.get("listening") is False:
                fields["mode"]="disabled"
                fields["detected"]=None
                fields["listening"]=False
            else:
                fields["mode"]={True:"detected",False:"noSound",None:"unknown"}[fields.get("detected")]
        elif kind=="light":
            fields["mode"]="online" if "illuminance" in fields else "unknown"
        elif fields.get("mode") in ("unknown",None):
            fields["mode"]=fields.get("power") or fields.get("playback") or "unknown"
        parts[part]=fields
    return dict(item,parts=parts,profile=kind)

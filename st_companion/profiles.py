"""Default readings for the supported device families. Keep raw values separate."""
import math
import time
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

def epoch(stamp):
    """Do not interpret a timestamp without an offset in the container's timezone."""
    try:
        dt=datetime.fromisoformat(str(stamp).replace("Z","+00:00"))
        return dt.timestamp() if dt.tzinfo else None
    except (ValueError,TypeError,OverflowError,OSError):
        return None


def cycle_time(fields,now,reported_at):
    """Count down locally. Re-reading a cached SmartThings value is not a new sample."""
    end=epoch(fields.get("end"))
    raw=fields.get("remaining")
    if raw is not None:
        fields["remaining"]=math.ceil(raw)
    if fields["mode"] in ("pause","paused"):
        fields["end"]=None
        return
    if end is not None and end>now:
        fields["remaining"]=math.ceil((end-now)/60)
        return
    fields["end"]=None
    # A missed deadline is not proof of completion. Never jump back to the
    # old duration. Only accept a newer independent report in that case.
    stamp=epoch(reported_at)
    if end is not None and (stamp is None or stamp<=end):
        fields["remaining"]=None
    elif raw is not None and stamp is not None and stamp<=now:
        left=stamp+60*raw-now
        fields["remaining"]=math.ceil(left/60) if left>0 else None


def normalized(state,key,*,now=None):
    if now is None:
        now=time.time()
    item=state.get("cache",{}).get(key,{})
    meta=state["catalog"][key]
    kind=profile(meta)
    attrs={name:(v,u,ts) for name,v,u,ts in state.get("attributes",{}).get(key,[]) if v!="•••"}
    parts={}
    for part,old in item.get("parts",{}).items():
        fields={k:v for k,v in old.items() if v is not None}
        def put(name,*paths,convert=str):
            for path in paths:
                full=part+"."+path
                if full not in attrs: continue
                value,unit,ts=attrs[full]
                if value=="" or str(value).startswith(("[","{")): continue
                if name in ("temperature","target"):
                    value=number(value,-100,1000)
                    if value is not None and unit in ("F","°F"): value=round((value-32)*5/9,1)
                if name=="remaining":
                    value=number(value)
                    if value is None: continue
                    unit=str(unit or "").strip().lower()
                    if unit in ("s","sec","seconds","second"):
                        value=value/60
                    elif unit not in ("","min","m","minute","minutes"):
                        continue
                result=convert(value) if value is not None else None
                if result is not None:
                    fields[name]=result
                    return ts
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
            reported_at=put("remaining","samsungce.dishwasherOperation.remainingTime","samsungce."+group+"remainingTime",convert=number)
            if not active:
                fields.update(phase="idle",end=None)
                for name in ("remaining","progress"):
                    if name in fields: fields[name]=0
            else:
                cycle_time(fields,now,reported_at)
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

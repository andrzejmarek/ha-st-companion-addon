"""Only keep the operating attributes needed for the dashboard."""
import re
from features import capabilities
from datetime import datetime

def catalog(rows):
    result = {}
    for row in rows:
        key = row["deviceId"]
        if not re.fullmatch(r"[a-fA-F0-9-]{36}", key):
            continue
        caps = {cap["id"] for part in row.get("components",[]) for cap in part.get("capabilities",[])}
        kind=next((k for k in ("oven","dishwasher","washer","dryer") if k+"OperatingState" in caps),"other")
        result[key]={"name":row.get("label") or row.get("name") or key[-6:],"kind":kind,
                     "caps":capabilities(row),"type":row.get("type","")}
    return result

def extract(row, kind):
    result = {}
    for part in row["components"]:
        if part["id"] not in ("main", "cavity-01"):
            continue
        caps = {c["id"]: c.get("status") or {} for c in part["capabilities"]}
        def value(cap, attr):
            x = caps.get(cap, {}).get(attr)
            return x.get("value") if isinstance(x,dict) else x
        group = kind + "OperatingState"
        mode = value(group,"machineState")
        if not mode:
            continue
        power = value("switch","switch")
        working = mode in ("run","running","active","pause","paused") and power != "off"
        job = value(group,kind+"JobState")
        end = value(group,"completionTime")
        values = {"mode":mode, "phase":job if working else "idle",
                  "end":end if working else None, "power":power,
                  "remote":value("remoteControlStatus","remoteControlEnabled")}
        if kind=="oven":
            values.update(temperature=value("temperatureMeasurement","temperature"),
                          target=value("ovenSetpoint","ovenSetpoint"))
        result[part["id"]] = values
    return result

def interval(parts, now, options):
    idle = options["idle_minutes"]*60
    seconds = idle
    for part in parts.values():
        if part["mode"] in ("run","running","active","pause","paused") and part["power"] != "off":
            seconds=min(seconds,options["active_seconds"])
            try:
                left=datetime.fromisoformat(part["end"].replace("Z","+00:00")).timestamp()-now
                if 0 < left <= 300:
                    seconds=min(seconds,options.get("final_seconds",30))
            except (TypeError,AttributeError,ValueError):
                pass
        elif part["power"]=="on":
            seconds=min(seconds,options.get("on_seconds",180))
    return seconds

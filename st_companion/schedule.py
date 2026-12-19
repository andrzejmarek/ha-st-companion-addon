"""Global scheduling: group idle reads and reserve calls for commands and active cycles."""
import math
from model import interval
from profiles import profile, ACTIVE

def delay(meta,row,now,opts):
    if row.get("offline"):return 60*opts.get("offline_minutes",15)
    if profile(meta) in ("audio","light","hub"):return 60*opts.get("sensor_minutes",10)
    return interval(row["parts"],now,opts)

def schedule(state,key,row,now,opts):
    meta=state["catalog"][key]
    seconds=delay(meta,row,now,opts)
    sensor=profile(meta) in ("light","audio","hub")
    working=any(p.get("mode") in ACTIVE and p.get("power")!="off" for p in row["parts"].values())
    left=opts["daily_budget"]-state.get("calls",0)
    reserve=min(12,opts["daily_budget"]//10)
    period=86400-now%86400
    if not working:
        # Keep a share for bursts. Align quiet groups so they need only one CLI invocation.
        if not sensor and seconds<opts["idle_minutes"]*60:
            seconds=max(seconds,math.ceil(period/max(1,left-reserve)*0.35))
        else:
            seconds=max(seconds,math.ceil(period/max(1,left-reserve)*1.12))
            seconds=60*math.ceil(seconds/60)
    if left<=reserve:seconds=max(seconds,period)
    row["next"]=now+max(1,min(seconds,period)) if period>0 else now+seconds

def batch(state,ids,now,opts):
    if not ids:return ids
    if state.get("calls",0)>=opts["daily_budget"]-min(12,opts["daily_budget"]//10):
        for k in ids:
            if k in state["cache"]:state["cache"][k]["next"]=now+86400-now%86400
        return []
    return [k for k in state["selected"] if k in ids or
            (state["cache"].get(k,{}).get("next",0)<=now+20 and now-state["cache"].get(k,{}).get("seen",0)>=30)]

"""One-shot markers shared with HA. Never interpret file contents."""
import stat

COOLDOWN=30

def collect(folder, selected, now):
    targets=set()
    for key in ["all",*selected]:
        path=folder/("st_companion_refresh_"+key)
        try:
            meta=path.lstat()
            if not stat.S_ISREG(meta.st_mode):
                continue
            path.unlink()
        except FileNotFoundError:
            continue
        if -5<=now-meta.st_mtime<=60:
            targets.update(selected if key=="all" else [key])
    return targets

def due(selected,cache,requested,now):
    result=[]
    for key in selected:
        row=cache.get(key,{})
        if row.get("next",0)<=now or (key in requested and now-row.get("seen",0)>=COOLDOWN):
            result.append(key)
    return result

"""Supervisor ingress and one serialized CLI worker."""
import signal
import http.client, json, os, re, secrets, subprocess, tempfile, threading, time
from datetime import datetime, timezone
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit, urlencode
from controls import build,prepare,outcome
from diagnostics import prune, remember, sample
from schedule import schedule,batch
from transport import ResponseHandler, serve
from protocol import publishable
from restore import first_start
import socket
from pairing import pairing, initialize
from account import connected, forget, promote, received, summary_ready

technical = {"cli_timeout_seconds": 70, "login_timeout_minutes": 10, "log_level": "warning"}
cancel_login = threading.Event()
login_pending = False
from refresh import collect, due
from live import Updates
updates = Updates()
from features import DEFAULTS, settings, attributes, generic, command, selectable, exported
from panel import panel
from profiles import normalized
operation=None
# Only absolute HA oven light writes can wait. Never persist or replay the queue.
LAMP_WAIT = 8
lamps = {}
lamp_order = {}
active_lamp = None
preview=None
notice=""
from model import catalog, extract, interval

data = Path("/data")
snapshot = Path("/share/st_companion.json")
lock = threading.RLock()
wake = threading.Event()
stopping = threading.Event()
csrf = secrets.token_hex(24)
auth = None
busy = False
discover = False
pending = set()
status = "start"
opts = {}
state = {}

def write(path, obj):
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w",delete=False) as f:
        json.dump(obj,f,allow_nan=False)
    os.replace(f.name,path)

def public(k):
    item=normalized(state,k)
    item["controls"]={name:{a:b for a,b in control.items() if a not in ("cmd","cap","pair","mapping","expected","observed")}
                      for name,control in item.get("controls",{}).items()}
    for spec in item["controls"].values():
        reason=spec.get("blocked")
        if reason:
            spec["reason"]=("enable" if reason.startswith("Włącz Smart Control") else
                            "range" if reason.startswith("Najpierw") else "door")
    if receipt := state.get("receipts", {}).get(k):
        item["lamp_receipt"] = receipt
    item["raw"]=exported(state,k)
    return item

def save(persist=True):
    if prune(state, time.time()) or persist:
        write(data/"bridge.json",state)
    version = updates.new_version()
    write(snapshot,publishable(dict(version=version, watch_cancel=True, sign_in_required=not connected(state), status=status, time=int(time.time()), calls=state.get("calls",0),
                        quota=state.get("quota",0), last_ok=state.get("last_ok"),
                        budget=opts.get("daily_budget",300), last_command=state.get("last_command",{}),
                        devices={k:public(k) for k,v in state["cache"].items() if k in state["selected"]})))
    updates.publish(version)

def local(port, path):
    conn=http.client.HTTPConnection("127.0.0.1",port,timeout=4)
    try:
        conn.request("GET",path)
        resp=conn.getresponse()
        return resp.status,resp.getheader("Location","")
    finally:
        conn.close()

def login_link():
    for port in (61973,61974,61975):
        try:
            code,url=local(port,"/start")
            if code==302 and url.startswith("https://oauthin-regional.api.smartthings.com/oauth/authorize?"):
                return port,url
        except (OSError,http.client.HTTPException):
            pass

def callback(url,port):
    u=urlsplit(url.strip())
    code=parse_qs(u.query).get("code",[])
    if (u.fragment or len(url)>4096 or "error" in parse_qs(u.query) or u.scheme!="http" or u.netloc!=f"localhost:{port}" or u.path!="/finish"
            or len(code)!=1 or not code[0] or len(code[0])>2048):
        raise ValueError
    return "/finish?"+urlencode({"code":code[0]})

class Failure(Exception):
    pass

def new_session():
    # Keep the new login isolated until the device list confirms access.
    with tempfile.TemporaryDirectory(dir=data, prefix=".login-") as tmp:
        stage = Path(tmp)
        rows = cli([], home=stage)
        devices = catalog(rows)
        if not devices or not set(state["selected"]).issubset(devices):
            raise Failure("different_account")
        if cancel_login.is_set() or stopping.is_set():
            raise Failure("cancelled")
        promote(stage, data / "cli")
        return rows


def cli(ids, op=None, *, home=None):
    global auth,status
    with tempfile.TemporaryDirectory() as tmp:
        target=Path(tmp)/"devices.json"
        args=["smartthings","devices","--json","--output",str(target)]
        if op and op["kind"]=="describe":
            args=["smartthings","capabilities",op["cap"],"--capability-version",str(op["version"]),"--json","--output",str(target)]
        elif op:
            write(target,op["cmd"])
            args=["smartthings","devices:commands",op["key"],"--input",str(target)]
        elif ids:
            args+=["--status","--health"]
            for key in ids:
                args+=["--device",key]
        env={k:os.environ[k] for k in ("PATH","HOME","BROWSER","LANG") if k in os.environ}
        if home is not None:
            env["HOME"] = str(home)
        with subprocess.Popen(args,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT,env=env) as proc:
            try:
                started_login = False
                deadline=time.monotonic()+technical["cli_timeout_seconds"]
                while True:
                    try:
                        log=proc.communicate(timeout=1)[0].decode(errors="replace")
                        break
                    except subprocess.TimeoutExpired:
                        if stopping.is_set():
                            raise InterruptedError
                        if home is not None and cancel_login.is_set():
                            raise Failure("cancelled")
                        if not started_login and (link:=login_link()):
                            started_login = True
                            # Only an explicit sign-in may start an interactive browser flow.
                            if home is None:
                                raise Failure("authorization")
                            with lock:
                                lifetime = technical["login_timeout_minutes"] * 60
                                auth = (*link, secrets.token_hex(16), int(time.time()) + lifetime)
                                status="login"
                                deadline=time.monotonic()+lifetime
                                save(persist=False)
                        if time.monotonic()>deadline:
                            raise Failure("authorization" if auth else "timeout")
                if proc.returncode or not target.exists():
                    if re.search(r"\b429\b|too many requests|quota exceeded",log,re.I):
                        raise Failure("429")
                    if op and op["kind"]=="send" and re.search(r"\b403\b",log):raise Failure("denied")
                    if started_login or re.search(r"\b(401|403)\b",log):
                        raise Failure("authorization")
                    raise Failure("cli_error")
                if op and op["kind"]=="send":
                    if "Command executed successfully" not in log: raise Failure("unconfirmed")
                    return None
                rows=json.loads(target.read_text())
                if op:
                    if not isinstance(rows,dict) or not isinstance(rows.get("commands"),dict): raise Failure("format")
                    return rows["commands"]
                if not isinstance(rows,list):
                    raise Failure("format")
                return rows
            finally:
                if proc.poll() is None:
                    proc.kill()
                    proc.wait()
                with lock:
                    auth=None

def record(op,result):
    key=op["key"]
    entry=dict(time=int(time.time()),device=state["catalog"][key]["name"],
               command=op["cmd"]["command"],component=op["cmd"]["component"],
               result=result,origin=op.get("origin") or ("HA" if op.get("control") else "Panel"))
    if op.get("label"):
        entry["label"]=op["label"]
    if "reads" in op:
        entry["reads"]=op["reads"]
    if "delay_ms" in op:
        entry.update(delay_ms=op["delay_ms"], reads=op.get("reads", 0))
    if op.get("timing"):
        timings = op["timing"].copy()
        if result not in ("sent", "superseded") and "begin_ms" in op:
            timings["total"] = max(0, round(time.time()*1000) - op["begin_ms"])
        entry["timing"] = timings
    if op.get("control") == "main.lamp" and op.get("ticket"):
        entry["target"] = op["value"]
        state.setdefault("receipts", {})[key] = dict(ticket=op["ticket"], result=result)
    if not op.get("ref"):
        op["ref"]=secrets.token_hex(12)
    remember(state,entry,op["ref"])

def validate(req, now):
    """Build the command from the current profile, also after a queued read."""
    key = req["device"]
    if req.get("action") != "control" or key not in state["selected"]:
        return "unavailable"
    if not connected(state) or login_pending or stopping.is_set() or state.get("after", 0) > now or status in ("authorization", "login"):
        return "blocked"
    row = state["cache"].get(key, {})
    if row.get("offline") or now > row.get("next", 0) + 120:
        return "stale"
    spec = row.get("controls", {}).get(req["control"])
    if not spec:
        return "unavailable"
    if spec.get("blocked"):
        return spec["blocked"]
    if spec.get("arm") and (now - row["seen"] > 60 or not req.get("confirmed")):
        return "confirm"
    try:
        cmd = prepare(spec, req["value"])
    except (ValueError, TypeError, KeyError):
        return "invalid"
    return dict(kind="send", key=key, cmd=cmd, control=req["control"],
                value=req["value"], previous=spec.get("observed"), label=spec.get("label"))

def is_lamp(op):
    return (op.get("control") == "main.lamp" and type(op["value"]) is bool
            and op["cmd"]["capability"] == "samsungce.lamp"
            and op["cmd"]["command"] == "setBrightnessLevel"
            and op["cmd"]["component"] == "main")

def finish(op, result):
    op["result"] = result
    op["done"].set()

def response(req, op, result):
    if req.get("track") is True and result == "sent" and op.get("ticket"):
        return dict(status=result, ticket=op["ticket"])
    return result

def queue_lamp(req, now):
    key = req["device"]
    check = state.get("checks", {}).get(key)
    if operation or discover or (busy and not active_lamp and status != "reading"):
        return "busy"
    if check and check.get("control") != "main.lamp":
        return "busy"
    queued = lamps.get(key)
    if queued and time.monotonic() >= queued["expires"]:
        finish(lamps.pop(key), "busy")
        queued = None
    if active_lamp and active_lamp["key"] == key and active_lamp["value"] == req["value"]:
        # ON in flight, OFF queued, ON requested again. All follow the first send.
        if queued:
            active_lamp.setdefault("merged", []).append(lamps.pop(key))
        return active_lamp
    if (not queued and not busy and check and check["value"] == req["value"]
            and 0 <= now - check["at"] < 4):
        return response(req, check, "sent")
    if state.get("calls", 0) + 2 > opts["daily_budget"]:
        return "budget"
    if not queued:
        queued = lamps[key] = dict(done=threading.Event(), expires=time.monotonic()+LAMP_WAIT)
    queued["request"] = req.copy()
    queued["queued_at"] = time.monotonic()
    queued["begin_ms"] = round(time.time()*1000)
    return queued

def take_lamp(now):
    """Called under lock by the sole worker. Reject expired or invalid requests."""
    while lamps:
        item = lamps.pop(next(iter(lamps)))
        if time.monotonic() >= item["expires"]:
            finish(item, "busy")
            continue
        op = validate(item["request"], now)
        if isinstance(op, str):
            finish(item, op)
            continue
        check = state.get("checks", {}).get(op["key"])
        if not is_lamp(op) or (check and check.get("control") != "main.lamp"):
            finish(item, "unavailable")
            continue
        if state["calls"] + 2 > opts["daily_budget"]:
            finish(item, "budget")
            continue
        item.update(op, ticket=secrets.token_hex(12))
        return item

def submit(req):
    global operation
    if req.get("action") in ("watch", "unwatch"):
        watch_id = req.get("watch_id")
        if watch_id is not None and (not isinstance(watch_id, str)
                                     or not re.fullmatch(r"[a-f0-9]{32}", watch_id)):
            return "invalid"
        if req["action"] == "unwatch":
            if watch_id is None:
                return "invalid"
            updates.release(watch_id)
            return "released"
        version = req.get("version", "")
        if not isinstance(version, str) or not re.fullmatch(r"[a-f0-9]{0,24}", version):
            return "invalid"
        return updates.watch(version, watch_id=watch_id)
    with lock:
        now = int(time.time())
        key = req.get("device")
        if not isinstance(key, str):
            return "invalid"
        if req.get("control") != "main.lamp" and (
                busy or operation or lamps or discover or pending or key in state.get("checks", {})):
            return "busy"
        op = validate(req, now)
        if isinstance(op, str):
            return op
        if is_lamp(op):
            issued = req.get("issued_ns")
            if issued is not None:
                if type(issued) is not int or not 0 <= time.monotonic_ns() - issued <= 15_000_000_000:
                    return "stale"
                if issued <= lamp_order.get(key, -1):
                    return "superseded"
            op = queue_lamp(req, now)
            if issued is not None and (isinstance(op, dict) or op == "sent"):
                lamp_order[key] = issued
            if isinstance(op, str) or "done" not in op:
                return op
        else:
            if req["control"] == "main.lamp":
                return "invalid"
            if state.get("calls", 0) + 2 > opts["daily_budget"]:
                return "budget"
            op["done"] = threading.Event()
            op.update(queued_at=time.monotonic(), begin_ms=round(time.time()*1000))
            operation = op
        wake.set()
    if "expires" in op and not op["done"].wait(max(0, op["expires"] - time.monotonic())):
        with lock:
            if lamps.get(key) is op:
                finish(lamps.pop(key), "busy")
    if not op["done"].wait(72 if "expires" in op else 80):
        return "unconfirmed"
    return response(req, op, op["result"])

def verification_delay(key):
    """Allow a slow device more time without delaying every other oven."""
    return max(300, min(1500, state.get("lamp_delay_ms", {}).get(key, 500)))


def learn_delay(key, check, result):
    if check.get("control") != "main.lamp" or check.get("retried"):
        return
    delay = verification_delay(key)
    if result == "different":
        delay = min(1500, delay + 500)
    elif result == "matched":
        delay = max(300, delay - 50)
    else:
        return
    state.setdefault("lamp_delay_ms", {})[key] = delay


def worker_timeout(now):
    if status in ("authorization", "budget", "login") or state.get("after", 0) > now:
        return 1
    deadlines = (state["cache"][k]["next"] for k in state.get("checks", {})
                 if k in state["selected"] and k in state["cache"])
    return max(0.01, min(1, min(deadlines, default=now+1) - now))


def cycle():
    global busy,status,discover,operation,notice,active_lamp,login_pending
    with lock:
        now=int(time.time())
        today=datetime.now(timezone.utc).date().isoformat()
        if state.get("day")!=today:
            state.update(day=today,calls=0)
        if not connected(state) and not login_pending:
            pending.clear()
            return
        op=operation
        operation=None
        signing_in = login_pending
        scan = discover or signing_in
        discover=False
        if not op and not scan:
            active_lamp = take_lamp(now)
            op = active_lamp
        requested = set()
        if not op and not scan:
            requested.update(pending)
            pending.clear()
        if state["calls"]>=opts["daily_budget"]:
            login_pending=False
            status="budget"
            return
        if now<state.get("after",0):
            login_pending=False
            return
        ids=due(state["selected"],state["cache"],requested,time.time())
        # Don't pull verification forward with a manual refresh or idle batch.
        waiting = {k for k in state.get("checks", {}) if state["cache"].get(k, {}).get("next", 0) > time.time()}
        ids = [key for key in ids if key not in waiting]
        verifying=set(state.get("checks",{})).intersection(ids)
        if not scan and not op and not requested and waiting and not verifying:
            # Leave the worker free for another click and the imminent readback.
            return
        if not requested and not verifying and not scan and not op:
            ids=[key for key in batch(state,ids,now,opts) if key not in waiting]
        if not op and not scan and not verifying and state.get("checks"):
            if state["calls"] + 1 >= opts["daily_budget"]:
                return
        if status=="budget": status="ready"
        if not scan and ((not ids and not op) or status=="authorization"):
            return
        busy=True
        status="login" if signing_in else ("sending" if op and op["kind"]=="send" else "reading")
        state["calls"]+=1
    elapsed=None
    try:
        with lock:
            save()
        started = time.monotonic()
        started_ms = round(time.time()*1000)
        if op and op["kind"] == "send":
            op.setdefault("begin_ms", started_ms)
            op["timing"] = {"queue": round((started - op.get("queued_at", started))*1000)}
        try:
            rows = new_session() if signing_in else (cli([],op) if op else cli([] if scan else ids))
        finally:
            elapsed = round((time.monotonic() - started)*1000)
            if op and op["kind"] == "send":
                op["timing"]["send"] = elapsed
                op["sent_ms"] = round(time.time()*1000)
        with lock:
            now=int(time.time())
            if op and op["kind"]=="describe":
                state.setdefault("definitions",{})[op["cap"]+":"+str(op["version"])]=rows
                notice="Pobrano definicję "+op["cap"]+" · "+str(len(rows))+" poleceń."
            elif op:
                notice="CLI potwierdziło wysłanie. Sprawdź stan urządzenia po kolejnym odczycie."
                previous = state.get("checks", {}).get(op["key"])
                if previous and active_lamp:
                    record(previous, "superseded")
                delay = verification_delay(op["key"]) if active_lamp else 4000
                op["delay_ms"] = delay
                record(op,"sent")
                state["cache"].get(op["key"],{})["next"]=time.time() + delay / 1000
                state.setdefault("checks",{})[op["key"]]={k:op.get(k) for k in ("control","value","previous","key","timing","begin_ms","sent_ms","ticket","ref","label")}
                state["checks"][op["key"]]["cmd"]={a:op["cmd"][a] for a in ("component","command")}
                state["checks"][op["key"]]["at"]=now
                state["checks"][op["key"]]["delay_ms"] = delay
            elif scan:
                updated=catalog(rows)
                if state["selected"] and not updated: raise Failure("empty_catalog")
                for store in ("cache","attributes"):
                    state[store]={k:v for k,v in state.get(store,{}).items() if k in updated}
                state["checks"] = {k:c for k,c in state.get("checks", {}).items() if k in updated}
                state["lamp_delay_ms"] = {k:v for k,v in state.get("lamp_delay_ms", {}).items() if k in updated}
                state["revision"] = state.get("revision", 0) + 1
                state["catalog"]=updated
                if signing_in:
                    state.update(signed_out=False, needs_login=False)
                    if state.get("setup_step") == 1:
                        state["setup_step"] = 2
                    for row in state["cache"].values():
                        row["next"] = 0
                notice="Zaktualizowano listę urządzeń."
                state["selected"]=[k for k in state["selected"] if k in state["catalog"]]
            else:
                found={r["deviceId"]:r for r in rows}
                for key in ids:
                    row=found.get(key)
                    meta={k:v for k,v in state["catalog"][key].items() if k in ("name","kind")}
                    parts=extract(row,meta["kind"]) if row else {}
                    health=(row or {}).get("health") or {}
                    if isinstance(health,dict):
                        health=health.get("state")
                    if row and meta["kind"]=="other":
                        parts=generic(row,health)
                    state.setdefault("attributes",{})[key]=attributes(row) if row else state.get("attributes",{}).get(key,[])
                    check=state.get("checks",{}).pop(key,None)
                    if check:
                        check["reads"] = check.get("reads", 0) + 1
                    if check and check.get("timing"):
                        metrics = check["timing"]
                        metrics["wait"] = metrics.get("wait", 0) + max(0, started_ms-check["sent_ms"])
                        metrics["read"] = metrics.get("read", 0) + elapsed
                    if not parts or health=="OFFLINE":
                        if check:record(check,"unknown")
                        state["cache"][key]=dict(meta,parts={},next=now+opts.get("offline_minutes",15)*60,seen=now,offline=True)
                        continue
                    controls=build(row,state["catalog"][key])
                    entry=dict(meta,parts=parts,seen=now,controls=controls)
                    schedule(state,key,entry,now,opts)
                    state["cache"][key]=entry
                    if check:
                        result=outcome(controls.get(check["control"]),check["value"],check["previous"]) if check["control"] and now-check["at"]<90 else "unknown"
                        if key not in lamps:
                            learn_delay(key, check, result)
                        # A stale cloud response can briefly echo the state before the write.
                        # Read once more, never replay the command.
                        if (check["control"] == "main.lamp" and result == "different"
                                and not check.get("retried") and key not in lamps
                                and state["calls"] < opts["daily_budget"] - 2):
                            check.update(retried=True, sent_ms=round(time.time()*1000))
                            state["checks"][key] = check
                            entry["next"] = time.time() + 2
                            record(check, "rechecking")
                            continue
                        if check["control"] is None:check.pop("control")
                        record(check,result)
                state["last_read"] = dict(time=now, count=len(ids), duration=elapsed)
                if requested: notice="Zakończono odczyt · liczba urządzeń: "+str(len(ids))
            if technical["log_level"] == "info":
                print("SmartThings", "sign-in" if signing_in else "scan" if scan else op["kind"] if op else "read", elapsed, "ms")
            state.update(last_ok=now,errors=0,after=0)
            status="ok"
    except InterruptedError:
        if not stopping.is_set():
            raise
        status="ready"
    except Exception as exc:
        with lock:
            status=str(exc) if isinstance(exc,Failure) else "internal"
            if signing_in and status != "429":
                notice = {"cancelled": "Anulowano logowanie.",
                          "different_account": "Brakuje wybranych urządzeń. Sprawdź konto Samsung."}.get(
                              status, "Logowanie nie powiodło się. Spróbuj ponownie.")
                status = "authorization" if not connected(state) else "ready"
                return
            if status == "authorization":
                state["needs_login"] = True
                if state.get("setup_step"):
                    state["setup_step"] = 1
                for check in state.pop("checks", {}).values():
                    record(check, "unknown")
                for queued in lamps.values():
                    finish(queued, "blocked")
                lamps.clear()
            if op and op["kind"]=="send":
                if active_lamp:
                    previous = state.get("checks", {}).pop(op["key"], None)
                    if previous:
                        record(previous, "unknown")
                record(op,status)
            elif not op:
                for key in verifying:
                    check=state.get("checks",{}).pop(key,None)
                    if check:record(check,"unknown")
            state["last_error"]=status
            state["errors"]=state.get("errors",0)+1
            if status=="429":
                state["quota"]=state.get("quota",0)+1
            notice="Brak potwierdzenia. Sprawdź stan urządzenia przed kolejną próbą." if op else "Błąd CLI"
            delay=opts.get("backoff_minutes",60)*60 if status=="429" else min(3600,60*2**min(6,state["errors"]-1))
            state["after"]=0 if status in ("authorization","denied") or (op and op["kind"]=="send" and status!="429") else int(time.time())+delay
            print("CLI:",status,type(exc).__name__)
    finally:
        with lock:
            busy=False
            login_pending=False
            active_lamp=None
            if elapsed is not None and not scan and not op:
                sample(state,time.time(),elapsed,status=="ok")
            try:
                save()
            finally:
                if op and "done" in op:
                    result = "sent" if status == "ok" else status
                    finish(op, result)
                    for merged in op.get("merged", ()):
                        merged["ticket"] = op.get("ticket")
                        finish(merged, result)
                if lamps or pending:
                    wake.set()

def worker():
    last_snapshot=0
    while not stopping.is_set():
        try:
            cycle()
            with lock:
                if time.time()-last_snapshot>19:
                    save(persist=False)
                    last_snapshot=time.time()
        except Exception as exc:
            print("Worker:", type(exc).__name__)
        for _ in range(4):
            with lock:
                timeout = worker_timeout(time.time())
            if wake.wait(timeout):
                wake.clear()
                break
            try:
                with lock:
                    pending.update(collect(snapshot.parent,state["selected"],time.time()))
                    if pending or any(state["cache"].get(k, {}).get("next", 0) <= time.time()
                                      for k in state.get("checks", {})):
                        break
            except OSError as exc:
                print("Refresh:",type(exc).__name__)

def page(route="",feedback=True):
    return panel(dict(state, delivery=updates.last_ack),opts,status,busy or login_pending or pending or discover or operation or lamps,csrf,auth,preview if feedback else None,notice if feedback else "",route)

def handle(action,fields):
    global discover,operation,notice,preview,opts,login_pending,status,auth
    now=int(time.time())
    key=fields.get("target",[""])[0]
    if action in ("finish", "cancel_login"):
        if not auth or fields.get("attempt") != [auth[2]] or now >= auth[3]:
            notice = "Logowanie wygasło. Spróbuj ponownie."
            return
        if action == "cancel_login":
            cancel_login.set()
            auth = None
            return
        try:
            path = callback(fields["url"][0], auth[0])
            if local(auth[0], path)[0] != 200:
                raise ValueError
        except (ValueError, KeyError, OSError, http.client.HTTPException):
            notice = "Sprawdź pełny adres powrotu z bieżącego logowania."
        else:
            auth = None
            notice = ""
        return
    if action in ("settings","defaults","save","entities") and fields.get("version",[str(state.get("revision",0))])[0]!=str(state.get("revision",0)):
        notice="Ustawienia zmieniono w innej karcie. Sprawdź bieżący wybór i zapisz ponownie."
        return
    if busy or login_pending or operation or discover or pending or lamps:
        notice="Odczyt już trwa."
        return
    notice=""
    step = state.get("setup_step", 0)
    wizard = fields.get("wizard") == [str(step)] and step > 0
    if "wizard" in fields and not wizard:
        notice = "Ustawienia zmieniono w innej karcie. Sprawdź bieżący wybór i zapisz ponownie."
        return
    if action in ("login", "logout"):
        if state.get("checks"):
            notice = "Trwa potwierdzanie polecenia. Spróbuj ponownie po odczycie."
            return
        preview = None
        if action == "logout":
            if fields.get("confirm") != ["local"] or fields.get("version") != [str(state.get("revision", 0))]:
                raise ValueError
            forget(data/"cli")
            state.update(signed_out=True, needs_login=True, setup_step=1,
                         revision=state.get("revision", 0)+1)
            status = "signed_out"
        elif state.get("after", 0) > now or (state.get("day") == datetime.now(timezone.utc).date().isoformat()
                                             and state.get("calls", 0) >= opts["daily_budget"]):
            notice = "Trwa przerwa lub wyczerpano budżet. Nie wysłano żądania."
        else:
            cancel_login.clear()
            login_pending = True
    elif action == "setup_start":
        state["setup_step"] = 1
    elif wizard and action in ("next", "back", "complete", "leave"):
        validation = dict(state, delivery=updates.last_ack)
        if action == "leave" and state["catalog"] and connected(state):
            state.pop("setup_step", None)
        elif action == "back" and step > 1:
            state["setup_step"] -= 1
        elif action == "next" and step == 1 and state["catalog"] and connected(state):
            state["setup_step"] = 2
        elif action == "next" and step == 4 and received(validation, time.time()):
            state["setup_step"] = 5
        elif action == "complete" and step == 5 and summary_ready(validation, time.time()):
            state.pop("setup_step", None)
        else:
            notice = "Czekam na dane z Home Assistant."
    elif action in ("settings","defaults"):
        opts=settings(fields) if action=="settings" else DEFAULTS.copy()
        state["settings"]=opts
        if wizard and step == 3 and action == "settings":
            state["setup_step"] = 4
        for k,row in state["cache"].items():
            if k not in state.get("checks",{}):schedule(state,k,row,now,opts)
        state["revision"]=state.get("revision",0)+1
        notice="Zapisano harmonogram."
    elif action=="entities" and key in state["selected"]:
        names=set(fields.get("attr",[]))
        previous=set(state.get("entities",{}).get(key,[]))
        if not names.issubset(set(selectable(state,key))|previous): raise ValueError
        if fields.get("revision")!=[str(state.get("revision",0))]: raise ValueError
        state.setdefault("entities",{})[key]=sorted(names)
        state["revision"]=state.get("revision",0)+1
        notice=f"Zapisano wybór. Wybrane encje · {len(names)}. Synchronizacja z HA może potrwać do minuty."
    elif action=="save":
        ids=[k for k in state["catalog"] if k in fields.get("id",[])]
        if set(state.get("checks", {})).difference(ids):
            notice="Trwa potwierdzanie polecenia. Spróbuj ponownie po odczycie."
            return
        if wizard and step == 2:
            if not ids:
                notice = "Wybierz co najmniej jedno urządzenie."
                return
            state["setup_step"] = 3
        state["selected"]=ids
        state["checks"]={k:c for k,c in state.get("checks",{}).items() if k in ids}
        for store in ("cache","attributes"):
            state[store]={k:v for k,v in state.get(store,{}).items() if k in ids}
        preview=None
        state["revision"]=state.get("revision",0)+1
        notice="Zapisano wybór urządzeń."
    elif action=="cancel":
        preview=None
        notice="Anulowano. Niczego nie wysłano."
    elif state.get("after",0)>now or (state.get("day")==datetime.now(timezone.utc).date().isoformat() and state.get("calls",0)>=opts["daily_budget"]):
        notice="Trwa przerwa lub wyczerpano budżet. Nie wysłano żądania."
    elif action=="send" and (not preview or preview["nonce"]!=key):
        raise ValueError
    elif action in ("scan", "describe", "send") and state.get("checks"):
        notice="Trwa potwierdzanie stanu. Nie wysłano żądania."
        return
    elif not connected(state):
        notice="Wymagane logowanie"
    elif action=="scan":
        discover=True
        preview=None
    elif action=="refresh":
        if key!="all" and key not in state["selected"]: raise ValueError
        ids=state["selected"] if key=="all" else [key]
        pending.update(ids)
        if not due(ids,state["cache"],pending,now):
            notice="Dane mają mniej niż 30 sekund. Pominięto odczyt."
            pending.clear()
    elif action in ("describe","preview") and key in state["selected"]:
        meta=state["catalog"][key]
        index=int(fields["idx"][0])
        if not 0<=index<len(meta["caps"]): raise ValueError
        _,cap,version=meta["caps"][index]
        if action=="describe":
            operation=dict(kind=action,cap=cap,version=version)
        else:
            raw=fields.get("args",["[]"])[0]
            if "count" in fields:
                args=[]
                for i in range(int(fields["count"][0])):
                    value=fields.get("arg"+str(i),[""])[0]
                    if not value: break
                    args.append(value if fields.get("string"+str(i)) else json.loads(value))
                raw=json.dumps(args)
            cmd=command(meta,state["definitions"],index,fields["cmd"][0],raw)
            preview=dict(cmd=cmd,key=key,expires=now+60,nonce=secrets.token_hex(16))
    elif action=="send" and preview and preview["nonce"]==key and preview["key"] in state["selected"] and now<preview["expires"]:
        operation=dict(kind="send",key=preview["key"],cmd=preview["cmd"],
                       queued_at=time.monotonic(),begin_ms=round(time.time()*1000))
        preview=None
    else: raise ValueError
    save()

class Handler(ResponseHandler):
    def log_message(self,*args):
        pass
    def allowed(self):
        if self.client_address[0]!="172.30.32.2" or self.path.split("?")[0] not in ("/","/ui.js","/ui.css","/icon.png"):
            self.respond(403)
            return False
        return True
    def do_GET(self):
        if not self.allowed(): return
        asset=self.path.split("?")[0][1:]
        if asset:
            body=Path(asset).read_bytes()
            mime = {"ui.css": "text/css", "ui.js": "text/javascript", "icon.png": "image/png"}
            return self.respond(200, body, {"Content-Type": mime[asset], "Cache-Control": "no-store"})
        with lock:
            query=parse_qs(urlsplit(self.path).query)
            body=page(query.get("view",[""])[0],query.get("result")==["1"]).encode()
        self.respond(200, body, {
            "Content-Type": "text/html; charset=utf-8",
            "Cache-Control": "no-store",
            "Referrer-Policy": "no-referrer",
            "Content-Security-Policy": f"default-src 'none'; connect-src 'self'; font-src 'self'; img-src 'self'; script-src 'self' 'nonce-{csrf}'; style-src 'self' 'unsafe-inline'; form-action 'self'",
        })

    def do_POST(self):
        global notice
        if not self.allowed(): return
        fields, action = {}, ""
        try:
            size=int(self.headers.get("Content-Length",0))
            if not 0<size<=262144: raise ValueError
            fields=parse_qs(self.rfile.read(size).decode(),max_num_fields=2500)
            if fields.get("csrf")!=[csrf]: return self.respond(403)
            action=fields["action"][0]
            if action=="pair" and self.headers.get("X-ST-Pair")=="1":
                code = pairing.issue(socket.gethostname().lower().replace("_","-")).encode()
            else:
                code = None
                with lock:
                    handle(action,fields)
                    wake.set()
        except (ValueError,KeyError,TypeError,OverflowError,OSError,http.client.HTTPException):
            notice="Nie wykonano operacji. Sprawdź argumenty, sesję i ważność potwierdzenia."
        else:
            if code is not None:
                return self.respond(200, code, {"Content-Type": "text/plain", "Cache-Control": "no-store"})
        route=parse_qs(urlsplit(self.path).query).get("view",[""])[0]
        if action in ("setup_start","logout") or "wizard" in fields:
            route = "setup" if state.get("setup_step") else ""
        self.respond(303, headers={"Location": "./?" + urlencode({"view": route[:90], "result": "1"})})

if __name__=="__main__":
    os.umask(0o077)
    first_start()
    initialize()
    (data/"cli").mkdir(exist_ok=True)
    options=json.loads((data/"options.json").read_text())
    technical.update({k: options[k] for k in technical if k in options})
    opts={k: options[k] for k in DEFAULTS if k in options}
    path=data/"bridge.json"
    state=json.loads(path.read_text()) if path.exists() else dict(catalog={},cache={},selected=[])
    if not state["catalog"] and not state.get("last_ok"):
        state.update(setup_step=1, needs_login=True)
    opts={**DEFAULTS,**opts,**state.get("settings",{})}
    status="429" if state.get("after",0)>time.time() and state.get("last_error")=="429" else "ready"
    if not connected(state):
        status = "signed_out" if state.get("signed_out") else "authorization"
    discover=connected(state) and bool(state["catalog"]) and any("caps" not in v for v in state["catalog"].values())
    for row in state["cache"].values():
        if "controls" not in row: row["next"]=0
    save()
    threading.Thread(target=serve,args=(submit,stopping),daemon=True).start()
    def terminate(signum,frame):
        stopping.set()
        wake.set()

    signal.signal(signal.SIGTERM,terminate)
    signal.signal(signal.SIGINT,terminate)
    with ThreadingHTTPServer(("0.0.0.0",8099),Handler) as server:
        server.timeout=0.5
        worker_thread=threading.Thread(target=worker,daemon=True)
        worker_thread.start()
        from supervisor import announce, listen
        for target in (listen, announce):
            threading.Thread(target=target, daemon=True).start()
        print("ST Companion ready on ingress")
        while not stopping.is_set():
            server.handle_request()
        worker_thread.join(timeout=5)
        print("ST Companion stopped")

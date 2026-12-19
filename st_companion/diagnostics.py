"""Bounded app diagnostics. Never keep CLI payloads or command arguments here."""
from statistics import median

DAY = 86400
COMMAND_LIMIT = 100
READ_LIMIT = 256


def prune(state, now):
    """Run on snapshots, including idle heartbeats. Persist an expiry only once."""
    changed = False
    for name, age, limit in (("history", 7*DAY, COMMAND_LIMIT), ("read_samples", DAY, READ_LIMIT)):
        entries = state.get(name, [])
        keep = [r for r in entries if r.get("time", 0) > now-age][:limit]
        if len(keep) != len(entries):
            state[name] = keep
            changed = True
    if "last_command" in state and state["last_command"].get("time", 0) <= now-7*DAY:
        state.pop("last_command")
        changed = True
    return changed


def remember(state, entry, ref):
    """Replace intermediate events by their final outcome. Never infer legacy IDs."""
    state["last_command"] = entry
    history = [r for r in state.get("history", []) if r.get("ref") != ref]
    state["history"] = [dict(entry, ref=ref), *history][:COMMAND_LIMIT]


def sample(state, now, duration, ok):
    row = dict(time=int(now), duration=duration, ok=ok)
    state["read_samples"] = [row, *state.get("read_samples", [])][:READ_LIMIT]


def summary(state, now):
    reads = [r for r in state.get("read_samples", []) if r["time"] > now-DAY]
    successful = [r["duration"] for r in reads if r["ok"]]
    history = [r for r in state.get("history", []) if "ref" in r and r["time"] > now-7*DAY]
    confirmed = [r["timing"]["total"] for r in history if r["result"] == "matched"
                 and "total" in r.get("timing", {})]
    def metrics(values, total):
        return len(values), total, round(median(values)) if values else None
    return metrics(successful, len(reads)), metrics(confirmed, len(history))

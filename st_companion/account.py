"""Private CLI session lifecycle. Never parse, print or publish token values."""
from pathlib import Path
import os

# env-paths for @smartthings/cli on Linux in the application container.
CREDENTIALS = Path(".local/share/@smartthings/cli/credentials.json")


def safe_path(root, relative):
    path = root
    if root.is_symlink():
        raise ValueError("Invalid CLI home")
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Invalid CLI storage")
    return path


def promote(stage, home):
    """Only replace the old session after a validated device listing."""
    source = safe_path(stage, CREDENTIALS)
    if not source.is_file() or source.stat().st_size == 0:
        raise ValueError("No CLI session")
    target = safe_path(home, CREDENTIALS)
    target.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
    source.chmod(0o600)
    os.replace(source, target)


def forget(home):
    """Forget local logins, including credentials from prior CLI layouts."""
    if home.is_symlink():
        raise ValueError("Invalid CLI home")
    paths = [safe_path(home, path.relative_to(home)) for path in home.rglob("credentials.json")]
    for path in paths:
        path.unlink()


def connected(state):
    return not (state.get("signed_out") or state.get("needs_login"))


def received(state, now):
    delivery = state.get("delivery")
    return bool(delivery and 0 <= now - delivery[0] <= 65)


def summary_ready(state, now):
    cache = state.get("cache", {})
    return (connected(state) and bool(state.get("last_ok")) and received(state, now)
            and bool(state["selected"]) and all(
                cache.get(key, {}).get("seen") and cache[key].get("next", 0) + 120 > now
                for key in state["selected"]))

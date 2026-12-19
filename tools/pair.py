"""Run once in a HA terminal with /config and /addon_configs mounted."""
import os
from pathlib import Path
import re
import sys


def pair(slug, core=Path("/config"), apps=Path("/addon_configs")):
    if not re.fullmatch(r"(?:local|[0-9a-f]{8})_st_companion", slug):
        raise ValueError("Expected the installed app ID, e.g. local_st_companion")
    folders = [core / ".storage", apps / slug]
    paths = [folder / "st_companion.key" for folder in folders]
    if any(not f.is_dir() or f.is_symlink() for f in folders):
        raise ValueError("Check mount points and app ID")
    if any(p.exists() or p.is_symlink() for p in paths):
        raise FileExistsError("Pairing key already present. No changes made.")
    key = os.urandom(32)
    created = []
    try:
        for path in paths:
            with os.fdopen(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as file:
                created.append(path)
                file.write(key)
                file.flush()
                os.fsync(file.fileno())
    except Exception:
        for path in created:
            path.unlink()
        raise


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 pair.py APP_ID")
    pair(sys.argv[1])
    print("Paired. Start or restart the app now.")

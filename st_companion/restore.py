"""Import an explicitly staged, private app migration once, before first start."""
import json
import os
from pathlib import Path
import shutil
import tempfile


def first_start(config=Path("/config"), data=Path("/data")):
    source=config/"import"
    if (data/"bridge.json").exists() or not (source/"READY").is_file():
        return
    if source.is_symlink() or any(p.is_symlink() for p in source.rglob("*")):
        raise ValueError("Refusing links in migration input")
    state=json.loads((source/"bridge.json").read_text())
    if not isinstance(state.get("catalog"),dict) or not isinstance(state.get("selected"),list):
        raise ValueError("Invalid migration input")
    if state.get("checks"):
        raise ValueError("Wait until pending commands have finished")
    if (data/"cli").exists():
        raise ValueError("Existing CLI session, manual review required")
    with tempfile.TemporaryDirectory(dir=data) as tmp:
        stage=Path(tmp)
        shutil.copytree(source/"cli",stage/"cli")
        shutil.copyfile(source/"bridge.json",stage/"bridge.json")
        os.replace(stage/"cli",data/"cli")
        try:
            os.replace(stage/"bridge.json",data/"bridge.json")
        except OSError:
            os.replace(data/"cli",stage/"cli")
            raise

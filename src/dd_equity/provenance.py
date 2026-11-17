"""Write configurations, environment and content checksums beside results."""
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def sha256(path):
    h = hashlib.sha256()
    with open(path,"rb") as stream:
        for block in iter(lambda: stream.read(1048576),b""):
            h.update(block)
    return h.hexdigest()


def write_manifest(output, config, started, extra=None):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    def git(*args):
        return subprocess.check_output(["git",*args],text=True).strip()
    try:
        commit, dirty = git("rev-parse","HEAD"), bool(git("status","--porcelain"))
    except subprocess.SubprocessError:
        commit, dirty = None, True
    packages = {}
    for name in ["numpy","scipy","pandas","matplotlib","statsmodels","openpyxl"]:
        try:
            packages[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            pass
    sources = {str(p):sha256(p) for p in Path("src/dd_equity").glob("*.py")}
    payload = {"config":config,"git_commit":commit,"git_dirty":dirty,"source_sha256":sources,
               "python":sys.version,"platform":platform.platform(),"cpu_count":os.cpu_count(),
               "packages":packages,"started_utc":started,"finished_utc":datetime.now(timezone.utc).isoformat(),
               "artifact_sha256":{p.name:sha256(p) for p in output.iterdir() if p.is_file() and p.name!="manifest.json"}}
    if extra:
        payload.update(extra)
    (output/"manifest.json").write_text(json.dumps(payload,indent=2,allow_nan=False))

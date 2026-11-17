#!/usr/bin/env python3
"""Acquire the official public workbook; never silently replace a snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen
import pandas as pd

def table_hash(path):
    table=pd.read_excel(path,sheet_name="Monthly")
    return hashlib.sha256(table.to_csv(index=False,float_format="%.12g").encode()).hexdigest()

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--accept-new-snapshot",action="store_true")
    args=parser.parse_args()
    metadata=Path("data/metadata/goyal_2025_manifest.json")
    m=json.loads(metadata.read_text())
    target=Path(m["local_path"])
    if target.exists():
        print("Existing snapshot",target,"SHA256",hashlib.sha256(target.read_bytes()).hexdigest())
        if hashlib.sha256(target.read_bytes()).hexdigest()!=m["sha256"] and table_hash(target)!=m.get("monthly_table_sha256"):
            raise SystemExit("Existing file differs from audited bytes. Preserve it and audit its provenance.")
    else:
        target.parent.mkdir(parents=True,exist_ok=True)
        pending=target.with_name(target.stem+"-pending.xlsx")
        req=Request(m["download_url"],headers={"User-Agent":"Independent academic reproduction"})
        with urlopen(req,timeout=60) as response:
            pending.write_bytes(response.read())
        digest=hashlib.sha256(pending.read_bytes()).hexdigest()
        logical=table_hash(pending)
        same_table=logical==m.get("monthly_table_sha256")
        if digest!=m["sha256"] and not same_table and not args.accept_new_snapshot:
            raise SystemExit(f"New or changed source saved as {pending}. Inspect and use --accept-new-snapshot only after review; this does not recreate audited results.")
        pending.rename(target)
        Path("data/metadata/download_receipt.json").write_text(json.dumps({"url":m["download_url"],"sha256":digest,
            "monthly_table_sha256":logical,"audited_table_matches":same_table,"accepted_changed_data":args.accept_new_snapshot},indent=2))
        print(target,digest,"logical monthly table matches",same_table)

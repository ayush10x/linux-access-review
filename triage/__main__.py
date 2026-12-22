import argparse
import json
from pathlib import Path
import hashlib
from . import replay

parser = argparse.ArgumentParser(description="Replay synthetic Linux observations into an empty directory")
parser.add_argument("input", type=Path)
parser.add_argument("out", type=Path)
args = parser.parse_args()
try:
    raw = args.input.read_bytes()
    decisions, cases, items = replay(json.loads(raw))
    args.out.mkdir(parents=True, exist_ok=True)
    if any(args.out.iterdir()):
        parser.error("choose an empty output directory")
    for filename, data in (("decisions.jsonl", decisions), ("cases.json", cases), ("items.json", items)):
        with (args.out / filename).open("x", encoding="utf-8") as f:
            if filename.endswith("jsonl"):
                for record in data:
                    print(json.dumps(record, sort_keys=True), file=f)
            else:
                print(json.dumps(data, sort_keys=True, indent=2), file=f)
    print("decision_sha256=" + hashlib.sha256((args.out / "decisions.jsonl").read_bytes()).hexdigest())
    print(f"input={hashlib.sha256(raw).hexdigest()} cases={len(cases)//2} decisions={len(decisions)}")
except (OSError, TypeError, KeyError, ValueError, OverflowError) as error:
    parser.error(str(error))

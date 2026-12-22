"""Run on the custodian's machine from the checkout root. Keep data private."""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def run(*args):
    subprocess.run([sys.executable, *args], check=True)


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('phase', choices=['replay', 'score'])
parser.add_argument('source', type=Path)
parser.add_argument('expected_sha256')
parser.add_argument('folder', type=Path)
args = parser.parse_args()
folder = args.folder.resolve()
require(not folder.is_relative_to(Path.cwd()), 'Choose a private path outside the checkout')
require(digest(args.source) == args.expected_sha256, 'Source hash mismatch')
pin = {str(p):digest(p) for p in map(Path, ['triage/__init__.py', 'triage/__main__.py',
                                            'score.py', 'evaluation/sealed.py'])}
receipt = folder/'receipt.json'
if args.phase == 'replay':
    records = json.loads(args.source.read_bytes())
    require(len({r['id'] for r in records}) >= 8, 'Supply at least eight held-out scenarios')
    folder.mkdir(mode=0o700, parents=True, exist_ok=False)
    for dest in ['a','b']:
        run('-m','triage',args.source,folder/dest)
    hashes = {}
    for name in ('decisions.jsonl','items.json','cases.json'):
        hashes[name] = digest(folder/'a'/name)
        require(hashes[name] == digest(folder/'b'/name), 'Replay mismatch')
    require(digest(args.source) == args.expected_sha256, 'Source changed during run')
    receipt.write_text(json.dumps(dict(code=pin,inputs=args.expected_sha256,files=hashes),indent=2))
    print('Retain the receipt privately. Receipt SHA-256',digest(receipt))
else:
    lock = json.loads(receipt.read_bytes())
    require(pin == lock['code'], 'Code changed after replay')
    for name in ['decisions.jsonl','items.json','cases.json']:
        for dest in ['a','b']:
            require(digest(folder/dest/name)==lock['files'][name], 'Output changed')
    labels = json.loads(args.source.read_bytes())
    require(len(labels)>=8 and {t['actionable'] for t in labels.values() if t['adjudicable']}=={True,False},
            'Holdout needs both actionable and benign labels')
    run('score.py',folder/'a/decisions.jsonl',args.source,folder/'original-score')
    print('Ledger SHA-256',digest(folder/'original-score/ledger.csv'))

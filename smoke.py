"""Run from the repository root. Never write into the checkout."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


lock = json.loads(Path('fixtures/lock.json').read_text())
dev = Path('fixtures/dev.json')
labels = Path('fixtures/labels.json')
check(sha(dev) == lock['dev'], 'input changed')
with tempfile.TemporaryDirectory() as temp:
    a, b, out = [Path(temp)/name for name in ('first', 'second', 'scores')]
    for dest in (a,b):
        subprocess.run([sys.executable,'-m','triage',dev,dest],check=True)
    for name in ('cases.json','items.json','decisions.jsonl'):
        check(sha(a/name)==sha(b/name), name+' mismatch')
    stream = a/'decisions.jsonl'
    rows = [json.loads(s) for s in stream.read_text().splitlines()]
    def routes(k):
        return [r['route'] for r in rows if r['id']==k and r['policy']=='revised']
    check(len(rows)==39 and len(json.loads((a/'cases.json').read_text()))==36,'counts')
    check(routes('D05')==['provisional'] and routes('D01')==['close'],'routing')
    check(routes('D14')==['escalate','close'] and routes('D15')==['gap','quiet'],'history')
    check(sha(labels)==lock['labels'],'labels changed')
    subprocess.run([sys.executable,'score.py',stream,labels,out],check=True,stdout=subprocess.DEVNULL)
    for name in ('ledger.csv','results.json'):
        check(sha(out/name)==sha(Path('evaluation')/name), name+' changed')
    for p in ('baseline','revised'):
        check(json.loads((out/'results.json').read_text())[p]['route_hits']==18,p)
print('PASS | 18 cases | D05 provisional | byte-identical replay')

# Verify the sanitized live extract separately from the development denominator.
import csv
with Path('evidence/manifest.csv').open(newline='') as f:
    for item in csv.DictReader(f):
        check(sha(Path(item['path'])) == item['sha256'], 'manifest mismatch '+item['evidence'])
with tempfile.TemporaryDirectory() as temp:
    dest = Path(temp)/'w02'
    subprocess.run([sys.executable,'-m','triage','evidence/wazuh/w02.json',dest],check=True)
    trace = json.loads((dest/'cases.json').read_text())
    check(len(trace)==2 and all(r['account']=='soc-starter' and r['effective']=='yes'
                                and r['event']=='H-02b' for r in trace),'W02 evidence')
    check({r['policy']:r['route'] for r in trace} == {'baseline':'review','revised':'provisional'},'W02 route')
print('PASS | evidence hashes and W02 live extract')

"""Score a completed decision stream against independently released labels."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def ratio(n, d):
    return dict(numerator=n, denominator=d, value=n/d if d else None)


def score(stream, labels, out):
    raw = stream.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    truth = json.loads(labels.read_bytes())
    rows = [json.loads(line) for line in raw.splitlines()]
    latest = {}
    for r in rows:
        key = r['policy'], r['id']
        if r['revision'] != latest.get(key, {}).get('revision', 0) + 1:
            raise ValueError('history out of sequence')
        latest[key] = r
    policies = ('baseline', 'revised')
    if not truth or set(latest) != {(p, k) for p in policies for k in truth}:
        raise ValueError('scenario set mismatch')
    report = dict(decision_sha256=digest, scenarios=len(truth), revisions=len(rows))
    ledger = []
    for policy in policies:
        m = dict.fromkeys('TP FP FN TN actionable missed uncertain_actionable late timing_unknown indeterminate provisional expected_provisional gaps route_hits effective_hits'.split(), 0)
        m['authorization_hits'] = 0 if policy == 'revised' else None
        for k, t in sorted(truth.items()):
            r = latest[policy, k]
            route = r['route']
            positive = route in ('review', 'escalate', 'provisional')
            action = t['actionable']
            uncertain = route in ('investigate', 'gap', 'provisional')
            if t['adjudicable']:
                m[('T' if action == positive else 'F') + ('P' if positive else 'N')] += 1
            m['actionable'] += action
            m['missed'] += action and not positive
            m['uncertain_actionable'] += action and uncertain
            delay = r.get('notice_minutes')
            m['timing_unknown'] += action and delay is None
            m['late'] += action and delay is not None and delay > 15
            m['indeterminate'] += uncertain
            m['provisional'] += route == 'provisional'
            m['expected_provisional'] += t[policy] == 'provisional'
            m['gaps'] += not (r['channel'] and r['feed'])
            m['route_hits'] += route == t[policy]
            m['effective_hits'] += r['effective'] == t['effective']
            if policy == 'revised':
                m['authorization_hits'] += r['authorization'] == t['authorization']
            ledger.append(dict(case=k, scenario=t['kind'], policy=policy,
                expected_effective=t['effective'], effective=r['effective'],
                expected_auth=t['authorization'] if policy=='revised' else 'na',
                auth=r['authorization'], expected_route=t[policy], route=route,
                adjudicable=t['adjudicable'], expected_action=action, action=positive,
                event=r['event'], observation=r['evidence'], revision=r['revision']))
        m['precision'] = ratio(m['TP'], m['TP']+m['FP'])
        m['recall'] = ratio(m['TP'], m['TP']+m['FN'])
        report[policy] = m
    out.mkdir(parents=True, exist_ok=False)
    with (out/'ledger.csv').open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=ledger[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(ledger)
    (out/'results.json').write_text(json.dumps(report, indent=2)+'\n')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('stream','labels','out'):
        parser.add_argument(name,type=Path)
    print(json.dumps(score(**vars(parser.parse_args())), indent=2))

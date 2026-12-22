# Linux privileged access investigation

**SOC Analyst L1 portfolio · synthetic development build**

Did a Linux account gain usable privilege? Was the grant approved? Could support staff still check service status after removal?

**[Read the critical grant investigation](cases/escalation.md)** · [Native Ubuntu case — pending](cases/starter.md) · [Compare decisions](evaluation/ledger.csv) · [Manager memo](response/manager-memo.md)

The project owner supplied the investigation brief, evidence requirements and operating boundaries. AI agents wrote the replay, tests, synthetic cases and draft reports. The owner's first analyst verdict is pending.

Two offline runs reproduce **18 synthetic cases**. In D05, access changes while ticket coverage fails. The revised policy requests provisional notice. No notice was sent. The fixtures assume access observations, so these results cannot establish live collection, detection accuracy or successful remediation. Ubuntu, Wazuh, sealed evaluation and independent verification remain [open](docs/gates.md).

## Reproduce offline

From a checkout with Python 3.11+ (reference interpreter CPython 3.15.0rc1, standard library only), run

```sh
python3 smoke.py
python3 -m unittest discover -s triage
python3 -m triage fixtures/dev.json ../access-run
python3 score.py ../access-run/decisions.jsonl fixtures/labels.json ../access-score
```

Expect exit 0, 18 cases, 39 decisions and D05 provisional. Smoke checks input and label hashes, history, references, counts, routes and published scores across two empty temporary directories. A mismatch exits nonzero. Use fresh output directories each run. Keep the printed decision hash before opening labels. The replay writes decisions.jsonl, cases.json and items.json. Scoring writes ledger.csv and results.json. No VM, network, account or package installation is needed.

## Review paths

- [Architecture and trust boundaries](docs/architecture.md) · [Input contract](triage/README.md) · [Evidence manifest](evidence/manifest.csv)
- [Results and queue](evaluation/README.md) · [Demo script and interview](docs/interview.md) · [Independent review packet](docs/peer.md)
- [Private lab runbook](docs/live.md) · [Collection plan](detections/README.md) · [Response authority](response/record.md)

Keep private evidence outside this checkout. Only synthetic data ships here.

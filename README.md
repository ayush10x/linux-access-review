# Linux privileged access investigation

**SOC Analyst L1 portfolio · independent human checks pending**

Did a Linux account gain usable privilege, did the approval cover it, and did removal preserve the mock trading-support status check?

**[Read the Linux lab case](cases/starter.md)** · [Wazuh alert exercise](evidence/wazuh/trace.md) · [R01 response exercise](response/manager-memo.md) · [Synthetic shift handoff](cases/escalation.md)

In the Linux lab case (NATIVE-01), the account went from denial to root access for the tested command, then back to denial after the grant was removed. The trading-support status check returned OK at all three checks. Clock uncertainty limits the authorization conclusion, and the same operator performed the before and after checks. The separate Wazuh exercise (W02) shows alerting for another grant. A third exercise (R01) rehearses a response to a grant with no approval ticket. Independent human verification and a human-held benchmark remain [open](docs/gates.md).

In a separate [eight-case synthetic challenge](evaluation/challenge/README.md), the revised policy flagged all four actionable cases and matched seven of eight exact routes. The sole route disagreement involved an approval window that partly overlapped the possible event times. The 18 development cases are scored separately.

The project owner defined the brief, wrote the [first analyst verdict](cases/starter.md) and approved the scoped response as simulated lead. The lab setup, execution, draft analysis, replay and tests were automated. The [response register](response/live.md) distinguishes the scripted notice from human acknowledgment.

## Reproduce offline

From a checkout with Python 3.11+ (reference interpreter CPython 3.13.1, standard library only), run

```sh
python3 smoke.py
python3 -m triage evidence/wazuh/w02.json ../live-trace
python3 -m unittest discover -s triage
python3 -m triage fixtures/dev.json ../access-run
python3 score.py ../access-run/decisions.jsonl fixtures/labels.json ../access-score
```

The live extract yields review and provisional routes. For the separate synthetic development run expect exit 0, 18 cases, 39 decisions and D05 provisional. Smoke checks input and label hashes, history, references, counts, routes and published scores across two empty temporary directories. A mismatch exits nonzero. Use fresh output directories each run. Keep the printed decision hash before opening labels. The replay writes decisions.jsonl, cases.json and items.json. Scoring writes ledger.csv and results.json. No VM, network, account or package installation is needed.

## Review paths

- [Architecture and trust boundaries](docs/architecture.md) · [Input contract](triage/README.md) · [Evidence manifest](evidence/manifest.csv)
- [Results and queue](evaluation/README.md) · [Synthetic shift handoff](cases/escalation.md) · [Human review checklist](docs/checklist.md)
- Optional presentation material: [Demo and interview practice](docs/interview.md)
- [Private lab runbook](docs/live.md) · [Collection plan](detections/README.md) · [Live response and authority](response/live.md)

Keep private evidence outside this checkout. Only reviewed field extracts and synthetic examples belong here.

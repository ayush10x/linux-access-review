# Linux privileged access investigation

**SOC Analyst L1 portfolio · AI-reviewed release · independent human checks pending**

Did a Linux account gain usable privilege, did the approval cover it, and did removal preserve the mock trading-support status check?

**[Read the native case](cases/starter.md)** · [Wazuh finding and alert](evidence/wazuh/trace.md) · [Response decision](response/manager-memo.md) · [Development results](evaluation/README.md)

The test account went from explicit denial to UID 0 and back to denial. The status read returned OK at all three checks. Wazuh 5.0 detected a second grant. Clock uncertainty limits the authorization conclusion. The same operator performed the before and after checks. Independent human verification and a human-held benchmark remain [open](docs/gates.md).

In a separate [eight-case AI challenge](evaluation/challenge/README.md), the revised policy flagged all four actionable cases and matched seven of eight exact routes. One clock-boundary case explains the difference. The 18 development cases are scored separately.

The project owner defined the brief, wrote the [first analyst verdict](cases/starter.md) and approved the scoped response as simulated lead. AI agents implemented and operated the isolated lab, wrote the analysis and created the replay, fixtures and tests. The [response register](response/live.md) distinguishes the scripted notice from human acknowledgment.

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
- [Results and queue](evaluation/README.md) · [Demo script and interview](docs/interview.md) · [Independent review packet](docs/peer.md)
- [Private lab runbook](docs/live.md) · [Collection plan](detections/README.md) · [Live response and authority](response/live.md)

Keep private evidence outside this checkout. Only reviewed field extracts and synthetic examples belong here. See the [synthetic handoff](cases/escalation.md) for the incomplete-approval scenario.

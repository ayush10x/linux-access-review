# Evidence to decision

```text
PRIVATE LAB                         HUMAN GATES
Ubuntu journal → Wazuh → alert  →   trace actor and target
Fresh session + membership      →   corroborate effective change
Register + source heartbeats    →   assess approval at cutoff
                                    ↓ review and redact
PUBLIC DEVELOPMENT                  ↓ only approved copies may cross
Synthetic bundles → replay → revision history → hash → score with labels
                           ↘ source issue      ↘ lead decision request
PRIVATE RESPONSE
Lead approval → operator change → independent probes → risk review
```

The offline path accepts synthetic bundles and [sanitized W02 observations](../evidence/wazuh/w02.json). There is no automatic ingestion or action on the guest. The live workflow starts with [native evidence](live.md), validates [transport and decoding](../detections/README.md), then pins scenarios, compares policies and exercises [response](../response/record.md). Do not infer progress on one path from the other.

Reproduce with `python3 -m triage fixtures/dev.json ../trial` from the checkout root. Runtime and tests are in the [README](../README.md). The [contract](../triage/README.md) defines trusted observation bundles, UTC cutoffs, repeat identities and uncertainty. Lock the sensor independently of both policies. Each event has its own observation and source IDs, even for the same user. Keep the raw private mapping separately.

## Contribution and decision record

- The owner supplied the investigation question, permissions model, policy comparison and reporting requirements. The owner approved the R01 scoped response. The delegated operating agent executed the live checks. The analyst assessment is separately attributed in the case.
- AI-assisted [development fixture lock](https://github.com/ayush10x/linux-access-review/commit/eef721acdcd7acabbb4edfd3c7376cee35e8b9d3) models approved, unexpected, failed and silent examples plus edge cases. No customer data. Simulated approvals are preapproved fixture rows.
- AI-assisted [paired replay and scorer](https://github.com/ayush10x/linux-access-review/commit/c50aa062d3d39c65f1a4439523e33d4cfac03964) preserve D14 history because a final close can conceal review effort. Compare [results](../evaluation/README.md). No external reviewer supplied inputs. Human checks are tracked in the [gate ledger](gates.md).

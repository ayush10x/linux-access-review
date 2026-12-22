# Development results · synthetic only

[Per-case ledger](ledger.csv) · [Machine-readable results](results.json) · [Pinned inputs](../fixtures/lock.json) · [Labels](../fixtures/labels.json)

A unit is one scenario at its last supplied cutoff. Both policies receive the same observations. Review, escalation and provisional notification count as positive attention requests. Preserve the exact route too. This comparison measures demand for human attention. A review request alone cannot establish a lead notification. Labels are visible development expectations, designed alongside the rules.

| Policy | TP / FP / FN / TN | Precision | Recall | Exact route | Provisional expected / actual |
|---|---|---|---|---|---|
| Baseline | 10 / 2 / 0 / 1 | 10/12 | 10/10 | 18/18 | 0/0 |
| Revised | 10 / 0 / 0 / 3 | 10/10 | 10/10 | 18/18 | 3/3 |

D04, D13, D15, D17 and D18 lack an adjudicable grant or failed attempt and stay outside the 13 escalation labels. Precision divides TP by TP+FP and recall divides TP by TP+FN. Zero denominators produce null. Shared corroboration matches all 18 expected states including unknowns. Revised authorization matches 18 including non-applicable rows. Baseline authorization is unevaluated.

Indeterminate routes include investigate, gap and provisional. Baseline has 3/18 and revised 6/18. Of the same 10 actionable cases per policy, missed attention is 0/10 for each and indeterminate is 0/10 versus 3/10. Late notices are unmeasured for all 10/10 in each policy. Zero recorded late events gives no assurance. Categories can overlap. Measure delay from corroboration to actual notice, flag over 15 minutes and retain unknowns separately.

## Workload and edge cases

20 deliveries represent 15 grant or attempt identities and three channel probes. D01 repeats exactly. D18 has conflicting actors for one identity. D04 and D05 have degraded coverage at the end. D15 recovers after a gap. Wazuh alert volume is unknown.

D14 initially escalates at 10:03 because no matching ticket is visible. T14 arrives at 10:06. At 10:07 the revised decision closes. Final precision hides the initial interruption. Waiting for delayed evidence could postpone a critical notice. Keep both revisions and track actual interruptions separately. The smoke test requires both routes in order.

D03 has a failed result, absent membership and no access transition. Retain for repeat-attempt review. D13 instead contradicts a successful grant. Recheck with a fresh identity. D18 requires the original source record to resolve the collision.

## Shift exercise · illustrative times

Four distinct cases enter at 10:01 UTC on the scenario clock. Sort critical corroboration first, then unresolved signals, then routine work. Raise priority after five minutes waiting and break ties by ID. This schedule illustrates handling independently of automated cutoffs.

| Order | Case | Pickup / wait | Analyst task |
|---|---|---|---|
| 1 | D05 | 10:02 / 1 min | Corroborate at 10:03, one minute after pickup. Follow [lead and coverage deadlines](../cases/escalation.md). |
| 2 | D13 | 10:04 / 3 min | Reconcile failed probe and membership |
| 3 | D01 | 10:06 / 5 min | Match T01 and preserve approval |
| 4 | D03 | 10:07 / 6 min | Check recurrence and authentication context |

Pivot on lab-a and soc-starter. Keep E01, E03, E05 and E13 distinct. These are independent simulations sharing aliases, so do not infer a real sequence. Actual acknowledgment, assignment and recheck times remain unknown.

## Before a sealed run

Freeze at least 20 total cases with eight or more privately held cases including benign and actionable outcomes. Keep related variants together by family. A custodian records IDs, family, provenance, permission, split, UTC assumptions, cutoffs, sensor revision, expected effective state, authorization, both routes and scoring flags. Hash input and label files separately. Seal them outside this tree before tuning. Pin both policies and scorer by commit. Never relabel these development examples as unseen.

Use the [peer procedure](../docs/peer.md). Run the README commands with separate input and output paths, compare both decision hashes, then release labels for score.py. Preserve the first ledger and discrepancies under the original commit. Do not tune on hidden cases. Record independent verification failure separately using [R01](../response/record.md). A failed service check even with privilege removed keeps R01 open.

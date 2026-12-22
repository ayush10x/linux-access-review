# Eight-case synthetic challenge · first run

A separate automated tool generated [four paired families](notes.md) after commit `5d4f2cd2c9d41c86add5fe85b7b9592f4495b890` pinned both policies and scorer. It received the schema and development labels, with instructions to avoid implementation and development observations. Inputs and labels were hashed separately. The runner produced two identical decision streams and recorded a [receipt](receipt.json) before scoring. Files shared a workspace, so separation was procedural. No independent human custody, prospective freeze of all 26 cases, or population estimate is claimed. The synthetic materials are released under the repository license and are now visible regression examples.

| Measure | Baseline | Revised |
|---|---|---|
| Effective state | 8/8 | 8/8 |
| Authorization | Unevaluated | 7/8 |
| Exact route | 8/8 | 7/8 |
| TP / FP / FN / TN | 4 / 4 / 0 / 0 | 4 / 0 / 0 / 4 |
| Attention precision | 4/8 | 4/4 |
| Attention recall | 4/4 | 4/4 |
| Expected / actual provisional | 0 / 0 | 2 / 3 |
| Indeterminate across all | 0/8 | 3/8 |
| Missed / uncertain among actionable | 0/4 and 0/4 | 0/4 and 3/4 |

[Original ledger](ledger.csv) · [Metrics](results.json) · [Scoring definitions](../README.md). All eight cases assume critical effective grants. The four actionable cases have unknown notice timing in both policies. Uncertainty can overlap a positive attention request. Both policies saw one coverage gap. No live alert workload or timing is measured here.

## Why H02 differs

The [label](labels.json) expects unmatched authorization and escalation. The [input](input.json) places the event at 12:10 UTC with two minutes of uncertainty. The ticket begins at 12:11 and ends at 12:12 UTC. The possible interval from 12:08 to 12:12 overlaps the ticket. The written policy retains pending authorization and calls for a provisional notice. This avoids an unsupported unauthorized finding but still consumes lead attention. Retain the route and original score. Trusted clock evidence could resolve the overlap. The custodian later confirmed that the H02 label overlooked the overlap. The implementation at 5d4f2cd already handled partial overlap. The explicit sentence in the policy guide was added after scoring at 13120ab. No tuning or relabeling followed this challenge.

## Reproduce from the checkout root

Use a fresh sibling directory. The first command compares both runs before any scoring.

```sh
python3 evaluation/sealed.py replay evaluation/challenge/input.json a85ae2bac96ef855141fdbb7631639f01bbe6f08ef85974f38c283005c4bd0b5 ../challenge-run
python3 evaluation/sealed.py score evaluation/challenge/labels.json 54c8bcb9022610a9f1cda4a220870e4aff42086c1f0f7a93479e5c7279de1046 ../challenge-run
cmp evaluation/challenge/receipt.json ../challenge-run/receipt.json
cmp evaluation/challenge/ledger.csv ../challenge-run/original-score/ledger.csv
cmp evaluation/challenge/results.json ../challenge-run/original-score/results.json
```

Receipt SHA-256 `42169c2ed872ca54db003fde8565692e474350e4577f70eb3a181ae39630f8c4`. The ledger hash is `1b7654aa5c6630278bec29efe1189bfed38cfc343a5a91e0e40e75dd078818ec`.

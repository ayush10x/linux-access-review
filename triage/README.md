# Reading a replay

From the checkout root, run `python3 -m triage fixtures/dev.json ../trial`. Use a fresh destination for each run. Exit 0 prints the SHA-256 hashes of the input bytes and decision stream. Invalid case framing or an occupied output directory exits 2. No input is modified. Run `python3 -m unittest discover -s triage` for policy tests.

* `decisions.jsonl` contains both policies, ordered by UTC cutoff, case ID and policy. Read a decision by case ID, policy and revision. A changed decision adds a revision within that replay. Rebuild a longer history in a new directory and preserve prior outputs separately. The CLI does not maintain a cross-run database.
* `cases.json` contains only the last revision for each policy per case.
* `items.json` records source follow-up requests on revised decisions. A due time is a target. Proving acknowledgment, recovery or assignment requires separate evidence. No notifications are sent.

## Input contract

One JSON array of deliveries. Read [the development examples](../fixtures/dev.json) alongside these fields.

| Fields | Interpretation |
|---|---|
| id, host, source, event | Stable case ID and host/source/event identity. Use one case per event. |
| actor, account, group, action | Case-sensitive aliases. Use canonical tokens before replay. No case folding on Linux usernames. Use grant or heartbeat. |
| evidence, before, after, member, result | Observation ID, two fresh access probes, post-change membership and command result. A grant requires false → true, membership true and success. A failed attempt requires false → false, membership false and failed. Unknown probes use null. |
| time, skew, arrival, cutoffs | Event instant, uncertainty in whole seconds from zero through one day, arrival of the observation bundle, and decision instants at or after arrival. Use offset-aware ISO timestamps. UTC is used for comparisons. |
| health | Array of complete snapshots with id, at, channel and feed. Only healthy is positive. Latest visible snapshot wins, ties require agreement on health for each field. Older than seven minutes is stale. A connected agent alone cannot establish channel health. |
| approvals | Array of simulated preapproved tickets with id, at (visibility), start, end and all five scope fields including host. Empty array means no ticket found. Use null for unavailable data. Explicit approved must be true and status must be approved if provided. |
| critical | Boolean impact flag. Only explicit false lowers uncertain effective grants to investigation. |

Input files preserve original values. Repeated deliveries must reproduce the complete case payload, including the same arrays in the same order. Only arrival, cutoffs and case ID are excluded from the payload hash. Declare a late ticket or recovery **inside** the corresponding array with its own visibility time. Do not resend an altered bundle under the same event key. Different hashes produce a conflict once both deliveries have arrived. The payload hash commits to the whole fixture, including future records. Only records visible at or before the cutoff inform the decision. Unparseable visibility makes that source uncertain.

## Decision boundaries

The baseline reviews corroborated grants and does not assess authorization. Both policies retain failed attempts and conflicting observations. A quiet heartbeat requires healthy sources. The revised policy requires healthy sources and a unique exact ticket containing the entire uncertainty interval, inclusive of endpoints. Missing matches with healthy sources escalate. An uncertain source, unresolvable clock, wildcard scope or overlapping exact matches holds approval pending. Critical cases then route provisionally to the incident lead. The policy deliberately accepts extra review when a stale channel coincides with otherwise strong ticket evidence.

For D14 compare both revised lines before looking at the final case. A ticket arriving after escalation changes the current disposition. It cannot erase the earlier workload. For D15 compare the two heartbeat decisions. Recovery says nothing about events missed during the gap. These inputs model normalized observations supplied by a trusted fixture author. They do not authenticate logs, decode alerts, test actual access or authorize remediation.

For a ticket partially overlapping the event uncertainty interval, authorization remains pending. A critical grant takes the provisional route. A disjoint window with no other match and healthy sources routes to escalation.

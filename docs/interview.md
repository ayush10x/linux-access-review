# Interview guide for a SOC L1 role

**Script only.** The examples use synthetic development evidence. The live run is separately documented below. Independent verification is pending. The project brief defines the investigation and its limits. Automation assisted with implementation, tests and writing.

## Demo · 75 seconds

| Time | Show | Narration |
|---|---|---|
| 0–15 s | Open [D05 in the development inputs](../fixtures/dev.json). Highlight E05 and the `account` field. | “The target here is soc-starter. The event describes a grant to the sudo group. A group change alone cannot tell us what the target can actually do.” |
| 15–30 s | Point to O05 membership and the before and after access checks. | “The important change is that a previously denied operation is modeled as succeeding after the grant. That supports a grant. It still leaves a plausible explanation, scheduled maintenance.” |
| 30–45 s | Compare the [policy outcomes](../evaluation/ledger.csv) for D01 and D05. | “To establish maintenance, the ticket must cover this actor, host, target, group and action at the event time. The ticket also has to be visible by the decision cutoff.” |
| 45–60 s | Open the [handoff](../cases/escalation.md). | “F05 shows a degraded approval feed. The policy calls for provisional notice to the lead and separate ownership of the gap. A later ticket could change the decision. The first decision stays on record.” |
| 60–75 s | Show the [manager memo](../response/development-memo.md). | “The case remains open. A lead must approve a scoped response. An independent verifier must then check access again and confirm the support service can still read its health file under its own identity.” |

## 30-second answer

“This project asks whether a Linux account actually gained privilege, whether the change was authorized and whether a fix preserved a support service. The synthetic replay compares review of every confirmed change with a policy that checks approval scope. The difficult case is a critical grant during a ticket outage. It needs immediate attention even though authorization is unresolved. A separate live guest produced a finding and alert. Independent verification is still pending.”

## 90-second answer

“A group-management event is a starting point. The command might have failed. The account might already have had access. The investigation separates the command, the resulting membership and the ability to perform a particular operation from a fresh session. Even a successful check only covers the operation tested.

“Suppose a support account gains privilege during maintenance. The actor, asset, target, group and action should match a ticket whose window covers the event. If the clock uncertainty reaches outside that window, the match is unresolved. A late approval may explain the grant later, but the first decision needs to show what was known at the time.

“The baseline sends every corroborated grant for review. The revised policy can close exact maintenance. For a critical grant during an approval outage, it calls for a provisional warning to the lead and a separate source issue. That preserves urgency without asserting misuse.

“Response needs its own evidence. After an approved change, another person needs to verify that unexpected access is gone and the mock support service can still read its health file. Existing sessions and other grants may still matter. These examples are synthetic. For the live investigation, I recorded CALL-01 after reviewing the evidence summary. The grant and removal were demonstrated for the tested command. Authorization timing and independent verification remain unresolved.”

## Application limits

Use the development work only with its contribution record and scope. Hold the starter résumé claim until the [native case](../cases/starter.md) has a recorded human verdict, linked evidence and a working signed-out link. Reserve a full-project claim for a measured holdout result with its actual denominator and an independently checked response. Keep the source record for each claim.

## Live walkthrough · 80 seconds, script only

**0–20 seconds** — Open [H-01](../evidence/native/observations.md). The sudo command identifies the administrator. The usermod line records the addition. A failed change could still have left a command record, so compare the state and probe separately.

**20–40 seconds** — Show S-01 and S-02. A fresh session went from explicit denial to effective UID 0. A simulated ticket fits the local clock. Since the clock was unsynchronized, the strict authorization check stays open.

**40–60 seconds** — Show [W02](../evidence/wazuh/trace.md). The target in the raw line became user.target.name. A regular group matched a generic rule in Logtest. The sudo grant matched the privileged rule in the live guest and triggered a local alert after cleanup.

**60–80 seconds** — Open [R01](../response/live.md). The owner approved scoped removal. The automated operator confirmed denial afterward and the service read returned OK. An independent verifier must still test both. The operator's own results cannot close that gate.

# Decide whether to remove one grant now

**Urgent · D05 synthetic rehearsal · 2026-01-10 10:03 UTC.** Request a decision from the simulated incident lead on removing only the new `sudo` membership for `soc-starter` on `lab-a`. The analyst should notify the lead at 10:03, call backup lead Jo at 10:08 if unanswered, escalate silence by 10:18 and request a decision by 10:33. No human notice, approval or execution is recorded.

[The packet](../cases/escalation.md) links E05 to O05, which indicates new effective privilege. F05 leaves authorization unresolved. There is no evidence here of use or disruption. The mock opening desk could lose its readiness signal if access or service dependencies change.

| Option | Consequence |
|---|---|
| Monitor while checking the ticket | Preserves work but leaves the grant active. |
| Remove the single membership | Recommended because it limits disruption and is reversible. Existing sessions may retain access. |
| Suspend the account | Consider if other paths or ongoing misuse emerge. Could interrupt unrelated support work. |

**Selected action and rationale pending the lead.** The [authority register](record.md#authority-and-scope) must identify approver, operator, execution window, response due UTC and explicit rollback authority. If the service check fails, pause and seek lead authorization for recovery. Keep the security case open.

[Before and after evidence](record.md#verification) is pending. The operator captures fresh access and a normal `soc-status` read before action. An independent verifier must then confirm denial and `OK` with zero exit, recording identity, UTC and evidence IDs. No continuous uptime claim is possible.

Mira owns [residual risk](record.md#residual-risk) at the proposed 10:33 review. Record disposition and expiry after reviewing sessions, alternate grants and prior activity. F05 illustrates why a healthy host channel cannot settle a ticket question. Sol owns the [separate register check](coverage.md) by 10:33 and repair target at 11:03.

# R01 · keep the case open for independent verification

**Decision requested now.** Assign a separate verifier before closing this lab response exercise. The simulated lead authorized one membership removal. The operator completed it on the disposable guest on 2026-12-22. No production assets were involved.

The [operator evidence](live.md) shows a test account could execute a privileged identity check. The in-scenario grant had no ticket. The exercise itself had real permission. The account could have interfered with the mock desk readiness signal. All sampled service reads returned OK.

| Option | Trade-off |
|---|---|
| Continue monitoring | Preserves access during investigation but leaves an unexplained privilege active |
| Remove only the new membership | **Approved and performed.** Reversible and limited to the confirmed entitlement |
| Suspend the entire account | Wider disruption without evidence that another path was used |

The project owner acting as simulated lead approved removal within five minutes and required a new decision for rollback. The operator initiated removal at 18:41:20.866006 UTC. [R-BEFORE and R-AFTER](live.md#verification) show UID 0 followed by explicit denial and successful reads as soc-status. The operator performed both checks. No independent verifier has signed.

Mira, simulated risk owner, should review the [open register issue](live.md#remaining-risk) and session limits before closure. No exception is in force. A failed check requires escalation and a revised approved action. Restoring access needs lead approval.

**Lesson.** In W02, scheduled alerting followed cleanup. A [finding](../evidence/wazuh/trace.md) can explain what happened while a fresh probe tells the lead whether the entitlement still works.

# Response planning template · see [live register](live.md)

**Open template. No execution authority.** D05 is the synthetic rehearsal. Apply this register to a separately identified live exercise only after the human analyst has recorded a disposition and actual lab permission is documented. Times below use UTC. Relative deadlines are proposed exercise targets. Replace them with agreed timestamps before action.

## Authority and scope

| Decision or check | Current record and next owner |
|---|---|
| Lab permission | Pending lab owner before R01. Identify isolated guest, authorized administrator, disposable account, group, allowed grant, test, cleanup and emergency recovery limits. |
| Escalation | Pending analyst at corroboration. Record case, evidence, lead notice within 15 minutes, actual receipt and acknowledgment. Chase missing acknowledgment with the duty lead at the agreed check-in. |
| Decision | Pending incident lead before any response. Compare [three options](development-memo.md), record selected action, reason, approver role and ID, approval UTC, operator and verifier IDs, permitted host/account/group/action, start, end and response due UTC. Confirm fallback access. |
| Rollback | Pending explicit lead authorization before execution. If status fails after the change, pause, preserve the failure and contact the service owner. Record recovery action, scope and authorized window. Restoring access requires explicit approval. Verify recovery and obtain a revised containment decision. |
| Execution | Pending operator within signed window. Record before-state, precise allowed change, UTC and outcome. Stop for changed scope or expired approval. No other grants, accounts or service identities are in scope. |

## Verification

Use the [same tests](../docs/live.md#observation-protocol) before and after. Each cell requires a unique evidence ID, UTC, method, identity, observed output, exit status and link. The verifier must be independent of the operator. A replay field cannot populate this table.

| Test | Operator before change | Independent verifier after change |
|---|---|---|
| Membership | Pending operator at approved start | Pending verifier immediately after. Check only intended membership removed. |
| Fresh target session, approved privileged identity probe | Pending operator at approved start. Confirm privilege. | Pending verifier immediately after. Require explicit denial of the previously allowed operation. Authentication errors are inconclusive. |
| Normal status read as `soc-status` | Pending operator at approved start. Expect `OK` and zero exit. | Pending verifier immediately after. Expect `OK` and zero exit. Repeat after any recovery. |

## Residual risk

The analyst reviews from 15 minutes before the grant through final verification. Record actual bounds, clock skew and collection gaps. Mark each line verified or unresolved with evidence IDs.

* Prior sessions and long-running processes may retain permissions. Review the session inventory before and after.
* Other memberships or direct policy grants may still permit the tested action. Compare the local entitlement policy with the fresh probe.
* Review native authorization and available activity records for prior use. An empty or incomplete log does not exclude activity.

All three reviews are pending the analyst before closure. Risk owner Mira must record a dated decision for remaining uncertainty with scope, rationale, accountable owner, expiry, compensating checks and next review. Escalate expired exceptions. Missing or failed verification, persistent access, unexplained activity or rollback keeps the case open or reopens it. Require approved remediation, both successful independent tests, explained activity, [source recovery](coverage.md) and recorded risk disposition before closure. Preserve each revision and original human call.

## Negative test

[Response tests](../triage/test_response.py) exercise a synthetic service failure after successful privilege removal, same-person verification, late acknowledgment and delayed recheck. The [helper](../triage/response.py) accepts already reviewed facts as of cutoff. It assumes a 15-minute acknowledgment limit after notice in that exercise. The D05 packet sets an earlier explicit check-in. Eligibility only permits human review. The helper cannot authenticate roles or close a case.

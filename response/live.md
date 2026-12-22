# R01 · live scoped response

**Open, operator checks passed.** Guest UTC on 2026-12-22. The project owner authorized the isolated exercise and acted as simulated lead, conditionally approving removal and cleanup in advance. The automated operator recorded that authorization before R01. No other party signed it. Exact approval UTC unavailable. This was a scripted response under standing scope. It does not demonstrate a human decision made after notice.

## Authority and timeline

Scope was solely lab-a, disposable soc-starter, group sudo. No simulated ticket authorized the grant. The simulated incident lead selected scoped removal within five minutes of confirmation with a separate cleanup requirement. The exercise window opened 18:41:20 and expired 18:46:20. On service failure the operator must stop and refer rollback to the lead. Reinstatement requires new approval. No rollback was needed.

| ID and guest time | Evidence and action |
|---|---|
| R-BASE 18:41:20.723376 | Fresh sudoers denial, exit 1. Membership absent. Service returned OK. |
| R-HOST 18:41:20.744257 | Native usermod journal recorded addition to sudo under the same selectors as [NATIVE-01](../evidence/native/observations.md). |
| R-BEFORE 18:41:20.842760 | Effective UID 0, membership present, policy allowed all commands. |
| R-NOTICE 18:41:20.844566 | Operator script recorded a provisional lead notice and separate approval gap. This records creation only. Lead received a separate chat update after cleanup. Receipt and acknowledgment times are unconfirmed. |
| R-FIX 18:41:20.866006 | The script invoked deluser for the single membership. |
| R-AFTER 18:41:21.014104 | Membership absent, explicit fresh denial. Local policy listing also denied sudo. |
| R-LOCK 18:41:23 | Account lock confirmed. Only ordinary groups observed. Status read returned OK. |

## Verification

| Test | Before by operator | After by operator | Independent result |
|---|---|---|---|
| Fresh sudo identity probe | R-BEFORE, UID 0 exit 0 | R-AFTER, policy denial exit 1 | Pending second person before closure |
| Normal soc-status read | R-BEFORE, OK exit 0 | R-AFTER, OK exit 0 | Pending second person before closure |
| Membership | R-BEFORE, present | R-AFTER, absent | Pending second person before closure |

The operator checked the target process list immediately before and after removal. Neither sample returned a process. The prior 15 minutes through the after-check contained 12 sudo command records attributed to the target, all for the identity probe. These include earlier test rounds and denied attempts. No other command was seen in that selector. No continuous session inventory or comprehensive activity audit was available.

## Remaining risk

GAP-R01 assigned in the simulation to Sol, change-register owner, at the notice time. First recheck target 19:11:20.844566. Compare the exercise record with an authoritative register, record the last successful read and document completeness. Register repair target 19:41:20. No live approval feed exists. Escalate missed acknowledgment or recheck to the lead. Telemetry recovery alone cannot resolve authorization.

Mira owns residual risk before closure. Direct grants, other paths, historical use outside the selector and existing sessions remain limited by the observations above. No acceptance or expiry has been recorded. Reopen on contrary evidence or service failure. Require independent tests, source disposition, explained activity and a dated risk decision. See the [manager memo](manager-memo.md).

## Sensor follow-up

R-SENSOR recorded the normalized grant at 18:41:31.639032 with the privileged group rule, followed by a separate ACTIVE alert at 18:43:26.294. The automated notice was triggered by the operator's direct probe. The Wazuh alert followed the completed removal. Both monitoring and the access probe are necessary to interpret this sequence.

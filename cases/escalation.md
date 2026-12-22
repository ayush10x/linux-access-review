# D05 · critical grant during a register outage

## Verdict and next action

**Synthetic replay · revision 1 · 2026-01-10 10:03 UTC.** Page the simulated incident lead provisionally at **10:03**. Record the send and receipt separately. If unacknowledged by 10:08, use the simulated duty phone to reach Jo, backup incident lead. Escalate unresolved silence to the duty manager by 10:18. The duty analyst should request a decision on one reversible removal by 10:33. No execution authority exists.

E05 reports a successful `sudo` grant by `lab-admin` to `soc-starter` on mock desk host `lab-a`. High urgency follows from the critical entitlement. The replay supports effective access with high confidence given its inputs. Authorization is pending. The event channel is healthy and the approval register degraded. No human verdict or Wazuh alert is claimed.

## UTC timeline and evidence

| January 10 | [Synthetic input](../fixtures/dev.json) | What it establishes |
|---|---|---|
| 10:00 | E05 native scenario, zero modeled skew | Successful action, not proof of use |
| 10:01 | Queue arrival | One minute after event |
| 10:02 | Illustrative pickup. F05 reports degraded feed. | A missing ticket cannot rule out maintenance. |
| 10:03 | O05 evaluated at cutoff. Membership true, access false → true. | Corroborated in the model. No independent probe or separate probe timestamps. |

Trace E05 `account` through [policy](../triage/__init__.py) to D05 in the [replay](../README.md) output `decisions.jsonl`. Baseline requests review and revised requests provisional notice. Live ingestion, decoder, rule, actual notification, acknowledgment and handoff are unobserved.

## Reasoning, coverage and impact

An approved change during the outage would predict a ticket matching all five fields with a valid window. Seek an authoritative record and its visibility time. Preserve the original decision if later evidence changes it. F05 is the latest sample. Last successful read, cadence and grace are unknown here. Check [GAP-D05](../response/coverage.md) by 10:33. The fixture covers event through cutoff only. It cannot show past use, session persistence or the mock desk's readiness. Elevated rights could permit interference with that signal.

## Handoff and closure

The incoming analyst should check the send and acknowledgment log first. If no page is recorded, send it immediately and apply any overdue escalation steps now. Confirm Sol owns register recovery separately. Use the [manager decision](../response/development-memo.md) and [operator and verifier record](../response/record.md#verification). Before and after results are pending. Require a fresh denial and an independent `soc-status` read returning `OK`. Service failure triggers [rollback review](../response/record.md#authority-and-scope). Missing proof or unexplained activity keeps the case open. Mira owns [remaining risk](../response/record.md#residual-risk) at 10:33.

# W02 · live journal to finding

All dates are 2026-12-22 UTC on a disposable Ubuntu lab. Agent operated and self-checked. Public aliases replace the initiating login, machine and platform identifiers. These are field extracts, not raw log exports.

## Collection

Wazuh 5.0.0 ARM64 manager, indexer, dashboard and agent on one isolated guest. The signed package index hashes matched all four downloaded packages. At 18:33:07 all four services were active and the agent reported connected. The installed localfile settings at lines 141–144 of the agent configuration matched [collector.xml](../../detections/collector.xml). The local journal was collected using the journald format. Private config and keys withheld.

## Samples through Wazuh Logtest

Use the [indexer API](https://documentation.wazuh.com/current/user-manual/indexer-api/reference.html) endpoint POST `/_plugins/_content_manager/logtest` with standard space, queue 1, location journald, trace level NONE and normalized-identity integration `0c615565-50c8-5cdd-947e-ea9e3ea2f64b`. The two synthetic syslog samples share the prefix `Dec 22 18:33:08 lab-a usermod[101]:`.

| Body | Result from 26 evaluated rules |
|---|---|
| add 'soc-starter' to group 'sudo' | One match, privileged group rule 58cbf651-55c9-5a41-8b2c-132be9cf4902 |
| add 'soc-starter' to group 'users' | One match, generic group rule 064f4f28-0cc7-559a-85f9-27226ec6c856 |

Both normalized to user-added-to-group. Only sudo matched the privileged rule. Routine authorized maintenance can match that same rule.

## Live chain

| Evidence | Time | Observation |
|---|---|---|
| CHG-W02 | 18:36:49.353127 | Scripted approval visible for lab-admin to add soc-starter to sudo on lab-a, through 18:41:49. CL-W02 permits cleanup. |
| O-02a | 18:36:49.535734 | No membership, policy denial in a fresh session, service OK |
| H-02 | 18:36:49.602368 | sudo journal records lab-admin invoking usermod for this target |
| H-02b | 18:36:49.608392 | usermod journal records add 'soc-starter' to group 'sudo'. Command exited zero at 18:36:49.614066. |
| O-02b | 18:36:49.703649 | Membership confirmed, fresh probe UID 0, service OK |
| O-02c | 18:36:49.838516 | Cleanup complete, absent membership, fresh denial, service OK |
| N-02 | 18:37:00.787354 | Indexed event timestamp. Native event.start retained only whole seconds. |
| F-02 | Seen by 18:37:26 | Stock finding and event share the same internal event ID. The finding reuses the event timestamp. It does not measure detection latency. |

The agent queried the journal with the same selectors and service probes as [NATIVE-01](../native/observations.md). In the Wazuh event the decoder chain is core-wazuh-message, syslog, system-auth, all revision 0. The usermod text maps to user.target.name = soc-starter and group.name = sudo. Event action user-added-to-group and category iam match the privileged rule. The actor comes from the adjacent sudo record. The detector is normalized-identity, every two minutes. The earlier W01 event also produced a finding. A guest pause interrupted that observation. The agent adjusted the guest clock forward by 83 seconds before W02. Absolute UTC accuracy remains unknown.

## A-02 · alert and replay

The local indexer query monitor ran every minute over the past four minutes of wazuh-findings-v5-system-activity. It required the exact privileged rule ID, event.action user-added-to-group, group.name sudo and user.target.name soc-starter. One matching finding generated an ACTIVE “Check effective access” alert at 18:38:26.415. No outbound actions were configured. Alert generation followed cleanup. An alert cannot establish current membership.

Run `python3 -m triage evidence/wazuh/w02.json ../trace-run`. The [sanitized input](w02.json) maps user.target.name to account. Arrival is the observation cutoff when the alert was checked at 18:38:35. Baseline routes to review. Revised requests provisional notice because clock uncertainty is unbounded and approval source health is unconfirmed. The simulated ticket alone cannot satisfy the policy. The register owner should confirm visibility and clock evidence by 19:08:35 on this replay clock. Human disposition and notice remain pending.

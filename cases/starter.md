# NATIVE-01 · Did the grant take effect?

## Verdict and next action

**CALL-01 · owner’s first analyst disposition · revision 2.** Recorded after review of the summarized evidence in this session. The earlier operator assessment follows. The owner wrote this verdict after the scripted exercise.

> I conclude that the test account gained effective root access and lost the tested access after removal: S-01 showed denial, H-01 logged the grant, S-02 returned UID 0, and S-03 showed denial again. The service returned OK at every check, and the simulated ticket matched the change’s scope, but I’d leave authorization unconfirmed because the host clock wasn’t synchronized. A trusted timestamp or a measured clock offset would let me decide whether the grant fell inside the approved window.

**Scripted live Ubuntu case · revision 1 · evidence cutoff 2026-12-22 18:29:07.219245 guest UTC.** The test account gained effective privilege for the tested command. Cleanup removed it. The grant matched the simulated ticket on the guest clock. Absolute clock uncertainty leaves approval timing unresolved under the strict replay policy. The analyst subsequently recorded CALL-01 above.

A native usermod record reports lab-admin's addition of soc-starter to sudo on lab-a when correlated with the sudo command record. High potential impact, high confidence in this narrow access change. No continuing emergency observed. Native collection was available for this interval. Wazuh was not installed during this capture.

## UTC timeline and evidence

[Sanitized excerpts and method](../evidence/native/observations.md) · [Manifest](../evidence/manifest.csv)

| Guest UTC | Evidence | Interpretation |
|---|---|---|
| 18:29:03.204690 | CHG-001 | Simulated grant visible before action, exact actor, host, account, group and action |
| 18:29:04.248455 | S-01 | No membership, explicit policy denial |
| 18:29:04.267557–04.282556 | H-01 | sudo command, usermod target soc-starter and successful exit |
| 18:29:04.600077 | S-02 | Membership present and fresh sudo identity probe returned UID 0 |
| 18:29:04.602800–05.186206 | S-03 | Scoped removal, absent membership and fresh policy denial |
| 18:29:07.192692 | Journal retrieval | Native evidence correlated by actor, target, action and time |

Separate ingestion time unknown. Live alert, queue pickup, lead notice, acknowledgment and response handoff are inapplicable to this scripted native exercise. No contemporaneous human decision was captured.

## Reasoning, coverage and impact

Scheduled maintenance predicts a scoped ticket and prompt reversal. Both appear in this exercise. A mere attempt cannot explain the fresh UID change. Unrelated direct permissions would warrant checking policy history if access persisted. All three reads by soc-status returned OK with exit zero. The mock support desk could have lost a readiness signal between checks. This review spans baseline through journal retrieval and cannot rule out other sessions or historical use. NTP was unsynchronized. Microsecond display precision does not establish clock accuracy.

## Handoff and closure

CALL-01 retains the evidence distinction. At the next review, the analyst should obtain contemporaneous clock evidence or leave timing unconfirmed. Check independently timed approval evidence before asserting strict authorization. Reopen on contradictory observations, continuing access or service failure. The same automated operator ran all checks. Independent verification is still pending for the [separate R01 response exercise](../response/live.md).

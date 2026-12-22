# W01 · collection experiment pending

Design target only. Check the [Wazuh quickstart](https://documentation.wazuh.com/current/quickstart.html) at setup. The 5.0.0 guide lists Ubuntu 24.04 LTS on ARM64 and a 1–25 agent recommendation of 4 vCPU, 8 GB memory and 120 GB storage for 90 days. Verify actual guest resources and supported local collection on the single guest before installation. Keep the guest private. If local monitoring cannot be validated, leave W01 blocked. Never expose the dashboard or add a second host to make a check pass.

Inspect [Linux collection](https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/configuring-log-collection/configuration.html) and the existing configuration. The [draft fragment](collector.xml) assumes a journal. Avoid duplicate collection. Confirm the native selector first with a bounded UTC journal query. If the record exists only in an authentication file, record that path and validate file collection instead. Pin installed versions, config hash and field mapping before comparison.

**Hypothesis.** A native membership addition for the privileged group merits review. Scheduled maintenance can generate the same signal. A group listing or a failed command must not be promoted to a confirmed grant. Use candidate normalized predicate `action == "grant" and group == "sudo"` for this lab only. Match the actual decoded target into account, preserve actor separately and record unknown when absent. This predicate is a design specification. No stock ID or successful decode has been observed.

| Check | Evidence required before pass | Status |
|---|---|---|
| Transport | Fresh H-02 and downstream arrival UTC, host alias and collector version | Pending operator after native case |
| Decoder | Test sanitized positive and lookalike using installed version's rule tester. Record exact inputs, decoder, extracted fields, rule ID, reason and both outcomes | Pending operator before alert claim |
| Live alert | A-02 links H-02, normalized N-02 and observed target, event, ingestion and alert times | Pending operator at next authorized exercise |
| Triage | Compare O-02, CHG-002 visibility and cutoff with the actual target in A-02 and case W01. Record analyst call then Python revision | Pending analyst after alert |
| Verification | Independent access and normal service checks | Pending verifier at R01 |

## Coverage drill

Predeclare a benign marker every five minutes plus two minutes grace. Confirm it traverses the monitored source, collector and decoder. Record independent approval reads on the same schedule. Store each source's last successful UTC, observation time and uncertainty. A combined snapshot reports each field separately. Do not refresh a stale feed when only the event path responds.

1. Check quiet operation with a decoded marker and no grant.
2. In the lab omit a scheduled test marker while checking connection separately. After seven minutes since the last success record degradation, alternate native check, owner and UTC. This exercises missing-signal detection only. Distinguish marker generation failure from actual transport loss.
3. Resume the marker. Capture decoded recovery and review the gap before clearing it. Repeat independently for missing register reads. Preserve recognition, assignment and first recheck within 30 minutes. Escalate missed checks to the lead.

D04, D15 and D17 test routing from supplied health states. They cannot prove transport or marker detection.

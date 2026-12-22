# Wazuh 5.0.0 · one-guest lab

[Live investigation and rule tests](../evidence/wazuh/trace.md) · [Replay input](../evidence/wazuh/w02.json) · [Coverage exercise](../evidence/wazuh/coverage.md)

**Hypothesis.** A privileged group addition merits review. A scheduled administrator can produce the same signal. A group listing, failed attempt or shadow group companion line cannot independently establish usable privilege. Use separate policy, membership and fresh command checks.

## Reproduction in a disposable guest

1. Use a private Ubuntu 24.04 ARM64 guest with four virtual CPUs, 8 GiB RAM and 120 GiB dynamic disk. Snapshot before changes. The [Wazuh quickstart](https://documentation.wazuh.com/current/quickstart.html) describes the all-in-one topology. Keep network access private. Preserve a separate administrator. Do not publish generated credentials or configuration exports.
2. This exercise used the official 5.0.0 installation assistant with the offline ARM64 Debian package bundle and required dependencies preinstalled. Verify the packages against the signed release index. Run the assistant as the lab administrator with `-a -of` from the private bundle directory. Confirm wazuh-indexer, wazuh-manager and wazuh-dashboard are active. Follow the [manager instructions](https://documentation.wazuh.com/current/installation-guide/wazuh-manager/index.html) for local monitoring.
3. Install the same version of the [Linux agent](https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-linux.html). Enroll using a private single-use token for the guest's own address from the manager certificate. Remove the temporary token file. Confirm the agent is connected. Verify the [journal selector](collector.xml) already exists before adding anything.
4. In standard space run both Logtest samples in the trace. Inspect normalized-identity and the privileged group rule. Create the local query monitor from [monitor.json](monitor.json) through the authenticated indexer Alerting API. It has no message destinations. Limit it to the lab account. Keep this sensor unchanged for policy comparison.
5. Follow the [native protocol](../docs/live.md) with fresh authorization and cleanup. Capture the adjacent sudo and usermod records, the normalized event and the stock finding. Correlate the internal event ID privately. Compare rule ID, target, action, time and group. Wait for the scheduled monitor. Log first observation separately from the inherited event timestamp.

| Check | Observed result |
|---|---|
| Collection | Native H-02b traced to N-02 |
| Decoder and rule testing | Privileged and ordinary additions selected different rules |
| Detection | F-02 matched the stock privileged-group rule |
| Alert | A-02 active at 18:38:26.415 guest UTC |
| Python | W02 review and provisional notice request |
| Verification | Same operator observed cleanup. Independent verification pending. |

A stock finding and a scheduled local alert are distinct artifacts. No dashboard screenshot, raw log, address or credential is required for offline replay. The live environment remains separate from the development comparison.

# Private Ubuntu exercise · operator runbook

Assign one authorized lab operator. In this run the owner explicitly delegated operation to an automated operator on a new isolated guest. Keep the guest private and use dummy data throughout. Stop if the identity, policy, lab permission, window or cleanup scope is unclear. No replay output authorizes a change. Record focused work, setup delays and time waiting on a peer separately.

## First checkpoint · inventory only

Inside the intended Ubuntu guest, run `python3 inventory.py` from this checkout with Python 3.11 or newer. Review the summary privately and add the admin alias and hardware architecture. The helper is untested on the guest. For manual collection inspect the following locally without making changes.

```sh
grep '^PRETTY_NAME=' /etc/os-release
uname -m
date -u +%FT%TZ
timedatectl show -p NTPSynchronized
nproc
free -h
df -h /
journalctl --utc -n 1 --no-pager
```

Return **one** sanitized packet for NATIVE-01 / LAB-01 with host alias, hardware and guest architectures, release, allocated CPU/RAM/disk, UTC and clock uncertainty, available log sources and timestamp precision. Include the operator role, methods and actual results or explicit unknowns. Do not send the journal line, hostnames, addresses, IDs from the system, screenshots or private paths. Update [starter](../cases/starter.md) before advancing.

## Subsequent checkpoints

Take one row at a time. Return a single packet per row. Each observation needs its own stable evidence ID, case, capture UTC, observer role and identity context, method, sanitized result or safe relative file, inference and limit. Retain originals privately. Review the exact sanitized bytes and permission before adding a hash and attribution to the [manifest](../evidence/manifest.csv).

| Step | Bounded task and expected packet |
|---|---|
| SCOPE-01 | Record real lab permission and separate simulated ticket CHG-001. Specify administrator alias, disposable target, host alias, one group confirmed privileged by local policy, action, inclusive UTC window, approver, approval time, register visibility, decision cutoff and exact authorized cleanup. Include policy basis and fallback admin access. |
| S-01 | Capture separate baseline membership, fresh access probe and service operation using the protocol below. Stop if the tested privilege already exists or service fails. |
| S-02 | Within permission, the operator performs the single approved grant manually. Record command attempt, UTC, result and actor independently of state. Repeat the S-01 tests from new contexts with separate IDs. |
| H-01 | Locate the native event using the actual source and bounded time window. Record sanitized event ID, selector, event and ingestion times, result and actor where supported. If absent, check the query window against the source clock and selector once. Leave missing evidence pending. |
| S-03 | Complete authorized cleanup on schedule even if collection failed. Repeat checks, record any remaining access and escalate deviations to the lab owner. |
| CALL-01 | The human analyst records the first verdict, evidence IDs, ticket comparison, benign explanation, uncertainty and what would change the call. Preserve it and append separately attributed revisions. |
| W01 | After the native case, prove collection and decoder behavior separately. Link one fresh event, exact selector, alert, field, observation, ticket, Python decision and human call. Record quiet, silent and recovered periods plus independent register health. |
| R01 | After policy rehearsal and real permission, repeat the exercise with intentionally unavailable in-scenario approval. Preserve operator before-state, record notice and source issue, then pause for the [response decision](../response/record.md). No automatic remediation. |

## Observation protocol

* Inspect local group policy with the lab administrator. Confirm the planned target `soc-starter` and group `sudo` before using these examples. Compare `getent group sudo` and `id soc-starter` at observation UTC. Neither proves a command ran.
* For a sudo-based lab policy, use a fresh login as the disposable account at each point. Record `id`, then test only the pre-authorized harmless operation `sudo -k /usr/bin/id -u` with normal local authentication. Record exit and effective UID. Successful output `0` proves that operation in that context. Distinguish explicit policy denial from a failed password, missing executable or timeout. Never collect credentials. If policy uses another mechanism, define a comparably narrow test before starting.
* Simulated service owner Mira supports the mock opening desk users Rowan and Jules. They need a reliable readiness signal before starting a support shift. Have the lab owner provide a dummy health file (owner and group `root:soc-status`, mode `0640`) containing `OK` for the dedicated unprivileged identity `soc-status`. The entire mock status operation is a read of that file as this identity. From the administrator context verify `sudo -u soc-status -- id -un`, then `sudo -u soc-status -- cat /srv/soc-starter/health.txt`. Expect `OK` and exit zero. Record each observation separately. Success bounds availability to the sampled operation and time.
* Search privately using `journalctl --utc --since "START UTC" --until "END UTC" --no-pager` with actual timestamps and then the observed selector. Preserve the difference between process identity and initiating human. Check the native event time against ticket scope and uncertainty, using only evidence visible at cutoff.

## Publication hygiene

Use aliases consistently. Only approved extracts enter the manifest. For fixtures, capture UTC is file creation time in the build workspace and derivation indexes start at zero. Simulated timestamps inside the file belong to the scenario clock. Hash each shareable file after final redaction. Never import raw logs, environment files, VM settings or account screenshots into Git. Inspect staged changes, authors and every commit for personal identifiers, addresses, keys and secrets before pushing.

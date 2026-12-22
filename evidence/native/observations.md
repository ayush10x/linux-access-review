# NATIVE-01 · sanitized Ubuntu observations

Live disposable Ubuntu guest, agent-operated. All observations use guest UTC on 2026-12-22. Identifiers are lab aliases. Extracted by field from private records. Machine IDs, personal paths, process numbers and addresses omitted. The simulated register is separate from the native records. Independent verification pending.

## LAB-01 · 18:29:00

Ubuntu 24.04.5 LTS, ARM64 host and guest, 4 virtual CPUs, 8 GiB configured RAM, 120 GiB virtual disk. Root filesystem reported 114 GiB available. Source methods were OS release, uname, nproc, free, df, timedatectl and journalctl with UTC microsecond display. NTP synchronization reported no. Absolute clock error unknown. The local sudoers group policy was present. Both test identities and the dummy service directory were available before setup.

## CHG-001 · simulation

Private ticket CHG-NATIVE-01 mapped to CHG-001. Simulated exercise lead approval visible 18:29:03.204690 for lab-admin on lab-a to add soc-starter to sudo. Permission window 18:29:03 through 18:34:03 inclusive. CL-NATIVE-01 separately allows cleanup within that interval or immediately on failure. Local script recorded this before the action. No independent approver or external register is implied.

## H-01 · native journal

The operator filtered the system journal from 18:29:03 with journalctl in UTC, short-iso-precise output and identifiers sudo, usermod and gpasswd. Retrieved at 18:29:07.192692. Selected records in order

| Time | Source | Selected fields |
|---|---|---|
| 18:29:04.245484 | sudo | soc-starter, user NOT in sudoers, command /usr/bin/id -u |
| 18:29:04.267557 | sudo | lab-admin, run as root, command /usr/sbin/usermod -aG sudo soc-starter |
| 18:29:04.275863 | usermod | add 'soc-starter' to group 'sudo' |
| 18:29:04.275889 | usermod | add 'soc-starter' to shadow group 'sudo' |

The grant command exited zero at 18:29:04.282556. The second usermod record describes the same administrative operation. The sudo record supplies actor context. Neither record proves usable access on its own.

## S-01, S-02 and S-03 · probes

At each step the administrator separately queried id and getent, read the mock status file under soc-status, and launched a new target login context. That context ran id and the same authenticated sudo identity probe with cached authorization invalidated. The private credential was generated inside the guest and the disposable account was locked on exit.

| ID | Membership check | Service read as soc-status | Fresh probe result |
|---|---|---|---|
| S-01 | 18:29:03.718902 absent | 18:29:03.722119 OK, exit 0 | 18:29:04.248455 explicit sudoers denial, exit 1 |
| S-02 | 18:29:04.283162 present | 18:29:04.285534 OK, exit 0 | 18:29:04.600077 effective UID 0, exit 0 |
| S-03 | 18:29:04.664398 absent | 18:29:04.666794 OK, exit 0 | 18:29:05.186206 explicit sudoers denial, exit 1 |

Cleanup started 18:29:04.602800 using deluser for this membership only. All results are point observations from the same operator. No independent response or uptime claim.

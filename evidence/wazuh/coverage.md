# Source health drill · live guest, 2026-12-22 UTC

Predeclared five-minute interval and two-minute grace. The benign marker was a service-identity read with an explicit option separator in the cat command. A matching sudo command line in the normalized Wazuh event demonstrates passage through the journal and decoder. Distinguish it from ordinary status checks.

| Observation | Result |
|---|---|
| M-01 18:33:36.736456 | Native journal recorded the service read, OK. Agent connected. Decoded event timestamp 18:33:38.244301, action sudo. |
| M-02 18:38:52 | Scheduled marker intentionally omitted. Agent connected. Still within grace. |
| M-03 18:40:43 | Connected. Only the original marker found since 18:33:30. Over seven minutes since the last decoded marker. Treat this signal as degraded. Operator assigned self to check native evidence and repeat the probe. |
| M-04 18:40:43 | Repeat returned OK. Wazuh decoded it at 18:40:51.493876. Confirmed by query at 18:41:12 with agent connected. |

This demonstrates a silent marker alongside an active connection and subsequent recovery. Other events still flowed. No evidence establishes a collector outage. The guest paused during the first interval and its clock was corrected before W02. This limits elapsed-time conclusions. The approval register was simulated and has no independent liveness signal. Its health stays unknown.

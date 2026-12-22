# Independent verification · private lab only

**Pending.** A separate human should observe the disposable guest directly with the owner present. The owner controls the console and private credentials. Never copy a key, raw terminal transcript or real host identifier into the repository. The operator who performed R01 cannot sign as verifier.

1. Record UTC, reviewer role, commit, guest alias and scope. Confirm soc-starter is the intended test identity. Inspect current membership and sudo policy under authorized lab administration. Record whether any other entitlement could allow the test.
2. Check the target in a fresh login context. Run the same harmless identity probe with the administrator's supervision under the [live protocol](live.md#observation-protocol). An authentication failure against the locked account cannot prove denial. Do not unlock the account or restore membership on this authority. If the test cannot establish an explicit policy denial, request a separately approved witnessed repeat.
3. Verify the real service identity and read the dummy health file as soc-status. Record output and exit separately. Expected OK and zero. A root read does not count.
4. Return one sanitized R01 packet with verification IDs V-ACCESS and V-SERVICE, UTC, methods, independent role, results, discrepancy and any missing evidence. Escalate failed or indeterminate checks. A later spot check cannot establish uninterrupted service during the original run.

The human coordinator should arrange the [separate blind exercises](peer.md). Do not give the blind reader this answer key or the evaluation labels.

### Locked account limitation

At 18:44:40 guest UTC the automated operator rehearsed the non-interactive probe after account lock. It requested a password and exited 1. This is inconclusive for effective privilege. A separate policy listing denied sudo and the service read returned OK. Preserve this distinction. A reviewer can inspect the original evidence now. To witness an authenticated fresh test, arrange a separately authorized supervised exercise with the operator. Do not reuse the original disposable credential.

# Human review checklist

CALL-01 and the scoped removal decision are already recorded. Leave authorization timing unresolved unless someone finds a trusted timestamp or measured offset from the original event. Synchronizing a clock today cannot establish its earlier error.

## 1. Prepare the review privately

Record the commit under review with `git rev-parse HEAD`. Ask a fresh reader for discovery, a different analyst for handoff and replay, and a custodian to prepare unseen cases. The analyst can also check the guest if they did not perform the removal. Keep the custodian separate from the person running the unseen comparison. Use role aliases. Keep private notes outside the checkout.

## 2. Run the blind checks before showing answers

- Send the reader only the repository homepage. Start a stopwatch when the signed-out README appears. Ask for the problem, owner contribution, measured result, open limitation and a click into the native case. Record elapsed seconds and errors. Target 30 seconds. If the reader gets stuck, fix the problem and retest with a fresh reader.
- Give the analyst only [D05](../cases/escalation.md) and its supporting evidence. Ask where they would resume, who owns the next action, when to escalate and what permits closure. Record their answer before opening the [review instructions](peer.md). Keep the answer key and interview notes out of the exercise.

## 3. Check the live response

Use the [private lab procedure](verification.md) with a separate person. Record V-ACCESS and V-SERVICE with UTC, method, identity role, result, exit status and limitations. A password prompt leaves V-ACCESS inconclusive. Keep the account locked. If a new witnessed exercise is needed, agree fresh scope, window, cleanup and rollback authority first. Label any repeat separately. It cannot retroactively prove the original after-state.

## 4. Replay and challenge

Have the analyst use a clean checkout and the [peer packet](peer.md). Record the commit, Python version, input and decision hashes, route and any mismatch. Ask them to challenge one inference. Record the evidence behind your answer, retain or amend the decision and rerun.

Before any further tuning, have the custodian privately freeze at least eight new synthetic cases from separate families with both benign and actionable outcomes. The published eight cases are already visible. Record family, split, UTC assumptions, provenance, policy revision and separate input and label hashes. Freeze the full comparison set with at least 20 scenarios. Run the sealed replay twice through the supplied runner. Release labels only after preserving the receipt hash. Keep the first score even if something disagrees.

## 5. Close or document open issues

Review [R01](../response/live.md) with the simulated lead, source owner and risk owner. Record actual acknowledgment if known, source recheck, coverage limits, activity review, remaining sessions and alternate paths. There was no live approval feed. Document the simulation boundary and any unresolved gap. Do not claim recovery without evidence. Record a dated risk decision with rationale, scope, owner, expiry and follow-up. Leave the incident open if required proof is missing.

## Return one record per check

Copy this template into private notes. Share only redacted text.

```text
Review ID and role
Commit and UTC
Method, identity context and evidence IDs
Expected result and actual observation
Time, exit status or hash when relevant
Discrepancy and effect on the decision
Owner, next check and due time
Retest result or reason still open
```

Exclude personal names, addresses, credentials, private paths and raw terminal output. Recheck links after publication and repeat affected checks if the candidate changes.

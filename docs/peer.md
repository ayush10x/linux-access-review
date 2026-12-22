# Independent review packet

**Pending human review.** These are instructions for the coordinator. Run the exercises separately. Reading the answers, observing the build or reviewing the script disqualifies someone as an unbriefed reader for that exercise. Keep identities private. Use a role and review ID, adding initials only with permission.

## Discovery test

Send only the public repository URL to an unbriefed reader. Start the clock when the signed-out README renders. Ask the reader to describe the problem, identify what the applicant personally contributed, distinguish measured results from pending claims and open the relevant investigation. Stop when all four are complete. Record the reader's words, elapsed seconds, destination and any dead end. Pass at 30 seconds or less with all four correct. Check the evidence links signed out too. Repair friction and repeat with a new reader on the updated commit.

## Blind shift transfer

Give a different analyst only the [escalation packet](../cases/escalation.md) and its linked evidence. Withhold the interview script and scoring key. Ask “Where would you resume, and what would you do next?” Record the first usable evidence ID, their proposed action and owner, deadline, outstanding source question, approval boundary and closure test. Flag anything they had to ask the author. Fix the packet and repeat blind if they could not safely resume.

## Replay request for a peer

1. Record the agreed full commit and runtime. Clone the public repository into an empty directory, check out that commit with `git checkout --detach <commit>`, then record `git rev-parse HEAD` and confirm `git status --porcelain` is empty.
2. Follow the [README replay steps](../README.md) unchanged. Record the commands, actual input SHA-256, exit codes and evidence IDs for D05. Run `python3 smoke.py` and `python3 -m triage fixtures/dev.json ../peer-known` with a fresh output path. Check that E05 and O05 support provisional routing and authorization stays pending. Compare both routes and decision history with the published development result. Record discrepancies even if the final route agrees.
3. For the unseen exercise, wait for the coordinator to pin the sensor, policies, scoring rules and scorer. An independent custodian keeps the scenario family and labels out of development and automated review. Commit to separate input and label hashes before release. Use only permitted synthetic data. Run the pinned replay on the input alone in two new output directories. Preserve and hash both decision files before obtaining the labels. Stop and report any mismatch. Then check the label hash, run the pinned scorer and retain the original ledger. Report this separately from the known case. A single peer challenge cannot establish holdout performance.
4. Challenge one inference. Cite an alternative, the evidence that could distinguish it, and the original decision ID. Have the analyst record a retained or amended decision with a reason. Rerun on the original inputs and record any new commit and changes. Keep the first result intact.

Return only sanitized observations. Exclude screenshots of account pages, terminal prompts, machine names, addresses, credentials and raw logs.

## Return record · template

Copy once per check. Every row is pending until the coordinator links the evidence to the tested revision.

| Field | Entry |
|---|---|
| Check, UTC, review ID and reviewer role | Pending human reviewer at candidate handoff |
| Commit, runtime, input ID and SHA-256 | Pending reviewer at checkout |
| Steps, elapsed time, first usable link or evidence ID | Pending reviewer during check |
| Expected and actual outcomes, exit, decision and ledger hashes | Pending reviewer after check |
| Friction or discrepancy, challenge and evidence consulted | Pending reviewer at debrief |
| Retain or amend, justification, repair owner and due UTC | Pending analyst at debrief |
| Rerun commit, result, evidence link and resolution | Pending coordinator before release |

Use “not applicable” for unrelated fields. A self-run or automated review belongs in a separate record. Recheck affected gates when the candidate changes.

## Sealed execution without publication

Use the local candidate bundle for prepublication checks. Clone the Git bundle with `git clone candidate.bundle candidate` and enter candidate. The custodian must create genuinely independent families, precommit input and label hashes privately, record the family split and check that no held-out family was used in development. Keep the labels unavailable to the runner until receipt verification. Use the same schema as the example development data and labels. Preserve UTC, permissions, reviewer roles and the full candidate commit.

```sh
python3 evaluation/sealed.py replay ../sealed-input.json INPUT_SHA256 ../private-run
```

Record the printed receipt hash independently before the custodian releases labels. Verify the receipt is unchanged, then use

```sh
python3 evaluation/sealed.py score ../sealed-labels.json LABEL_SHA256 ../private-run
```

The runner compares the two histories, final cases and source issues. It refuses a code change between stages and refuses to overwrite the first result. It cannot prove that the custodian kept labels private. A rehearsal with visible development fixtures is a tooling test only. No hidden inputs should be sent to the implementation agent before the freeze.

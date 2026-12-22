# Independent synthetic evaluation

Generated automatically from triage/README.md and fixtures/labels.json only. No implementation, development observations, network or production records used. Four paired scenario families share assumptions within each pair. Evaluate each case at its single cutoff and keep pairs together. All grants are effective and critical. Actionable means the fictional control owner requires intervention for an unauthorized grant or unresolved critical approval. These are scenario judgments, not empirical incident rates. All times below refer to UTC.

- H01 (offset) The local approval spans both inclusive uncertainty endpoints.
- H02 (offset) The local approval begins one minute after the event.
- H03 (composition) Two distinct partial scopes cannot jointly authorize a grant.
- H04 (composition) One complete scope remains alongside the unrelated record.
- H05 (freshness) The agreeing latest snapshots are exactly seven minutes old.
- H06 (freshness) The agreeing snapshots exceed the freshness limit by one second.
- H07 (visibility) A second independent overlapping authorization becomes visible exactly at cutoff.
- H08 (visibility) The other authorization remains invisible for one more second.

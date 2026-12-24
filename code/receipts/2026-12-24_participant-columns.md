# participants.tsv: upstream demographic and questionnaire columns

**Claim.** `participants.tsv` and `participants.json` carry the eight columns of the upstream participant table of Zenodo record 22110519, which the depositors publish openly; at `main` they were omitted.

**Source.**
- Zenodo record 22110519 (https://doi.org/10.5281/zenodo.22110519): `participants.tsv`, `participants.json`, `README.md`, `dataset_description.json`, each with md5 equal to the record's checksum. Record licence `cc-by-4.0`; the archive's `dataset_description.json` says `"License": "CC0"`. The upstream README says "Participant demographic information and questionnaire scores are provided in participants.tsv."
- NEMAR `main` `cd0ce32`: `participants.tsv` has 28 rows x 1 column (`participant_id`), `participants.json` describes `participant_id` only; the README says the columns were "omitted for privacy".

**Method.** `2026-12-24_participant-columns.py` (Python 3.12 standard library) compares the NEMAR files at the given clone's `HEAD` with the upstream files: participant-ID sets, column names and order, every cell, and the `participants.json` entries. Subject labels: both use `sub-01`..`sub-28`; as a check that they denote the same people, the upstream README says the S1/S2 cue markers are absent for sub-05 to sub-09, and the NEMAR `task-motorimagery` `events.tsv` files without `Stimulus/S 1` or `Stimulus/S 2` rows are exactly those of sub-05 to sub-09. No participant values are printed.

**Result** (at this PR's head):

| check | result |
|---|---|
| upstream files md5 = record (4 files) | 4 of 4 |
| participant_id sets equal | yes (28) |
| columns equal, same order | yes (9) |
| cells equal to upstream | 252 of 252 |
| `participants.json` entries equal to upstream | 8 of 8 (`participant_id` description kept) |
| motorimagery `events.tsv` without S1/S2 cues | sub-05, sub-06, sub-07, sub-08, sub-09 (of 28) |

**Coverage.** 28 of 28 participants, 9 of 9 upstream columns, 28 of 28 `task-motorimagery` `events.tsv`.

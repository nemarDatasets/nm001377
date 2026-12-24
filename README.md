[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001377-blue)](https://doi.org/10.82901/nemar.nm001377)

# A BIDS-formatted TMS–EEG dataset with resting-state recordings in healthy adults

## What this dataset is

Raw concurrent transcranial magnetic stimulation and electroencephalography (TMS-EEG) BIDS dataset (`DatasetType: "raw"`) from 28 healthy right-handed adults completing pre-task resting state (`task-restpre`), single-pulse left-M1 TMS during kinesthetic left/right index-finger motor imagery (`task-motorimagery`), and post-task resting state (`task-restpost`). This deposit contains all 84 continuous BrainVision recordings (`.vhdr`/`.vmrk`/`.eeg`, `26.91 h` total measured from recording headers; 3 recordings per participant).

## Source and upstream citation

- Upstream dataset title: `A BIDS-formatted TMS–EEG dataset with resting-state recordings in healthy adults`
- Pinned source release: Delbari, Motahare; Herrmann, Christoph S.; Debener, Stefan (2026). Zenodo, record `22110519` (published `2026-10-26`), https://doi.org/10.5281/zenodo.22110519 (`https://zenodo.org/records/22110519`).
- Registered licence: `CC-BY-4.0` (Creative Commons Attribution 4.0 International as registered in Zenodo/DataCite metadata for `10.5281/zenodo.22110519`; note that the internal `dataset_description.json` inside the archive carries a `"CC0"` string, and the more specific attribution licence `CC-BY-4.0` is preserved here).
- Companion publication: Delbari, M., Herrmann, C. S., & Debener, S. (2026). bioRxiv preprint, https://doi.org/10.64898/2026.09.10.750602

## Participants, recordings, and hardware

- Participants: 28 (`sub-01` to `sub-28`, numbered continuously in both this BIDS tree and the pinned upstream Zenodo release `participants.tsv` and per-subject archives; 28 participants were retained upstream after 2 of 30 recruited healthy adults were excluded due to technical EEG recording issues as reported in `10.64898/2026.09.10.750602`). `participants.tsv` in this deposit retains subject labels only (questionnaire and demographic columns omitted for privacy).
- Tasks and recordings: 84 continuous BrainVision recordings (`5000 Hz` sampling rate, hardware online filter `0.016-1000 Hz`):
  - `task-restpre` (28 recordings, ~10 min eyes-open fixation before motor imagery),
  - `task-motorimagery` (28 recordings, ~40 min continuous TMS-EEG across 200 kinesthetic finger-tapping imagery trials with single-pulse TMS at 80% resting motor threshold),
  - `task-restpost` (28 recordings, ~10 min eyes-open fixation after motor imagery).
- Hardware and channels: Recorded with a TMS-compatible **Brain Products BrainAmp DC** system (`5000 Hz`, `0.1 uV/bit`). Each upstream BrainVision header stores 65 numbered channels (`1`-`65` in `uV`, comprising the equidistant EasyCap scalp montage alongside EOG and right first dorsal interosseous EMG channels without separate string labels in the raw `.vhdr` headers; preserved as 65 numbered channels in `*_channels.tsv`).
- De-identification: BrainVision files were retained unmodified apart from renaming/referencing and scrubbing `New Segment` marker timestamps to `19000101000000000000` across all 84 `.vmrk` files.

## Event markers and upstream known limitation

All 84 `*_events.tsv` files and their companion `*_events.json` sidecars record the BrainVision marker strings (`trial_type`) defined in the upstream Zenodo `22110519` `README.md`:
- `Stimulus/S  1`: cue for right-hand (right index finger) kinesthetic motor imagery (`task-motorimagery`),
- `Stimulus/S  2`: cue for left-hand (left index finger) kinesthetic motor imagery (`task-motorimagery`),
- `Response/R128`: single-pulse left-M1 transcranial magnetic stimulation (TMS) trigger (`task-motorimagery`),
- `SyncStatus/Sync On` / `SyncStatus/Sync Off`: Brain Products SyncBox TMS-EEG clock synchronization markers.
- Upstream known limitation: As documented in the upstream Zenodo `22110519` `README.md`, motor-imagery stimulus cue markers (`Stimulus/S  1` and `Stimulus/S  2`) are absent in participants `sub-05` to `sub-09` due to a synchronization issue during data acquisition, whereas the `Response/R128` TMS pulse markers remain available.

## What was omitted

The 28 upstream `sub-*.zip` archive wrappers, upstream `sourcedata.zip` (containing 28 per-subject Visor2 TMS neuronavigation coordinate CSV files under `sourcedata/Neuronavigation/`), and root demographic/questionnaire columns in `participants.tsv` are omitted and remain available at https://zenodo.org/records/22110519.

## Participant table (added in 1.0.4)

`participants.tsv` carries the eight columns of the upstream `participants.tsv` of Zenodo record 22110519 (`age`, `sex`, `handedness`, `stimulation_intensity`, `moca_score`, `bdi_score`, `kviq_visual`, `kviq_kinesthetic`), and `participants.json` their upstream descriptions. The depositors publish this table openly in the record, under CC-BY-4.0 (the archive's `dataset_description.json` says CC0), and their README says "Participant demographic information and questionnaire scores are provided in participants.tsv". This supersedes the statements above that these columns are omitted. Evidence: `code/receipts/2026-12-24_participant-columns.md`.

## Ethics

`EthicsApprovals` quotes the upstream Zenodo `22110519` `README.md` verbatim:
"The study was reviewed and approved by the ethics committee of the Carl von Ossietzky University of Oldenburg (Drs. No. EK/2024/057), Oldenburg Germany."

"""nm001377 participants.tsv/json vs the participant table of Zenodo 22110519 (receipt).

python 2026-12-24_participant-columns.py <nm001377 clone> <Zenodo 22110519 dir: record.json, files/>

Reads only the two paths given. Prints file checks, licence strings and equality counts; no participant values.
"""

import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

clone, zenodo = Path(sys.argv[1]), Path(sys.argv[2])


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


def table(text: str) -> list[list[str]]:
    return list(csv.reader(io.StringIO(text.replace("\r\n", "\n")), delimiter="\t"))


record = json.loads((zenodo / "record.json").read_text())
md5 = {f["key"]: f["checksum"] for f in record["files"]}
files = zenodo / "files"
print("nm001377 HEAD:", git("rev-parse", "HEAD").strip())
for name in ("participants.tsv", "participants.json", "README.md", "dataset_description.json"):
    print(f"Zenodo 22110519 {name}: md5 = record checksum:", f"md5:{hashlib.md5((files / name).read_bytes()).hexdigest()}" == md5[name])
print("record licence:", record["metadata"]["license"]["id"], "| archive dataset_description License:",
      json.loads((files / "dataset_description.json").read_text())["License"])
upstream_readme = (files / "README.md").read_text()
quote = "Participant demographic information and questionnaire scores are provided in participants.tsv."
print("upstream README contains:", repr(quote), quote in upstream_readme)

up = table((files / "participants.tsv").read_text())
ours = table(git("show", "HEAD:participants.tsv"))
up_rows, our_rows = {r[0]: r for r in up[1:]}, {r[0]: r for r in ours[1:]}
print(f"\nparticipants.tsv: upstream {len(up_rows)} rows x {len(up[0])} columns, NEMAR {len(our_rows)} rows x {len(ours[0])} columns")
print("same participant_id set:", set(up_rows) == set(our_rows), "| same column names and order:", up[0] == ours[0])
cells = [(p, c) for p in up_rows for c in range(len(up[0]))]
equal = sum(p in our_rows and c < len(our_rows[p]) and our_rows[p][c] == up_rows[p][c] for p, c in cells)
print(f"cells equal to upstream: {equal} of {len(cells)}")
up_json = json.loads((files / "participants.json").read_text())
our_json = json.loads(git("show", "HEAD:participants.json"))
same = [k for k in up_json if k != "participant_id" and our_json.get(k) == up_json[k]]
print(f"participants.json entries equal to upstream (columns other than participant_id): {len(same)} of {len(up_json) - 1}")

# label correspondence: upstream README says sub-05 to sub-09 lack the S1/S2 cue markers
events = sorted(p for p in git("ls-files").splitlines() if p.endswith("_task-motorimagery_events.tsv"))
no_cues = [p.split("/")[0] for p in events if not any(r[2].startswith("Stimulus/S") for r in table(git("show", f"HEAD:{p}"))[1:])]
print(f"\nmotorimagery events.tsv without Stimulus/S 1 or S 2 rows: {no_cues} (of {len(events)} files)")
print("upstream README: 'For participants sub-05 to sub-09, motor imagery stimulus markers (S1 and S2) are absent':",
      "For participants sub-05 to sub-09, motor imagery stimulus markers (S1 and S2) are absent" in upstream_readme)
readme = git("show", "HEAD:README.md")
print("\nNEMAR README lines mentioning the omitted columns:")
for line in readme.splitlines():
    if "omitted for privacy" in line or "demographic/questionnaire columns" in line or line.startswith("## Participant table"):
        print("-", line[:200])

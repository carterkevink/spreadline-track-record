"""Check the Spreadline track record: every day's file is intact and linked to the day before.

    python verify.py            (run in a copy of this repository; needs only Python 3)

Each daily file stores the SHA-256 hash of its own contents (without the "hash" field) and the hash of the
previous day. Editing any past day changes its hash; deleting or reordering a day breaks the link. GitHub's
commit history shows when each day was published, before the prices that score it were known.
"""
import glob
import hashlib
import json
import sys

files = sorted(glob.glob("[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9].json"))
prev, bad = None, 0
for f in files:
    s = json.load(open(f))
    body = {k: v for k, v in s.items() if k != "hash"}
    h = hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    if h != s.get("hash"):
        print(f"{f}: contents don't match its hash (edited after recording)"); bad += 1
    if s.get("previous_hash") != prev:
        print(f"{f}: doesn't link to the day before (a day was changed or removed)"); bad += 1
    prev = s.get("hash")
print(f"{len(files)} days checked: " + ("chain intact" if not bad else f"{bad} problem(s)"))
sys.exit(1 if bad else 0)

"""Recalculate the reported intervals from the two redacted ledgers. Python 3.9+."""
from csv import DictReader
from datetime import datetime
from pathlib import Path

here = Path(__file__).parent
times = {}

def check(value, expected, name):
    if value != expected:
        raise ValueError(f"{name}: {value} != {expected}")

def add(key, stamp):
    if key in times:
        raise ValueError("duplicate key " + key)
    times[key] = datetime.fromisoformat(stamp)

with (here / "events.csv").open(encoding="utf-8-sig", newline="") as stream:
    events = list(DictReader(stream))
for row in events:
    stamp = row["local_timestamp_est"]
    if "-" in stamp[11:]:  # narrative windows, not clock readings at second precision
        continue
    add(row["record_key"], stamp)

with (here / "follow-up.csv").open(encoding="utf-8-sig", newline="") as stream:
    for row in DictReader(stream):
        if row["precision"] != "minute":
            add(row["id"], "2026-12-31 " + row["local_est"])

def diff(start, end):
    return (times[end] - times[start]).total_seconds()

for row in events:
    if row["seconds_from_round_mail"] != "":
        key = row["record_key"]
        first = {"R01":"D31-01", "R02":"D31-08", "R03":"D31-12"}[row["round"]]
        check(diff(first, key), float(row["seconds_from_round_mail"]), key)

for start, end, expected, label in [
    ("D31-01","D31-02",524,"R01 mail to Grok Bot draft"),
    ("D31-01","D31-04",1257,"R01 mail to ChatGPT draft"),
    ("D31-03","D31-04",23.724,"R01 reported start to indexed draft, approximately 24 s"),
    ("D31-03","D31-05",33.513,"R01 reported run duration"),
    ("D31-08","D31-07",-299,"R02 pre-existing Duet draft"),
    ("D31-08","D31-09",724,"R02 manual recovery, approximately 12 min"),
    ("D31-08","D31-10",2109,"R02 start mechanism unresolved"),
    ("F03","D31-10",645,"R02 first synthesis to late result"),
    ("F01","F02",58.965,"Separate council run, action required"),
    ("D31-14","D31-15",134,"Browser calculation round"),
    ("D31-14","F07",166,"Browser round including subsequent cross-check"),
    ("D31-12","D31-13",2699,"R03 first search window"),
]:
    actual=diff(start,end)
    check(actual,expected,label)
    print(f"{actual:9.3f} s   {label}")
print("All recorded times agree.")

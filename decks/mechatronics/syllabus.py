"""Validate the reference course or an alternate sequence over the same inventory."""
import csv
import sys
from pathlib import Path


def read(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def schedule(path):
    inventory = {r["objective"]: r["domain"] for r in read("outline.csv")}
    domains = set(inventory.values())
    assigned = set()
    for n, row in enumerate(read(path), 1):
        group = row["domains"].split()
        if (int(row["week"]) != n or not group or not row["assessment"].strip()
                or any(int(p) not in range(1, n) for p in row["prerequisites"].split())):
            raise ValueError(f"Week {n} needs an assessment and earlier prerequisites")
        for d in group:
            if d not in domains or d in assigned:
                raise ValueError(f"Unknown or repeated domain {d}")
            assigned.add(d)
        focus = row["focus"].split()
        if {inventory.get(k) for k in focus} != set(group):
            raise ValueError(f"Check week {n} focus against the inventory")
        print(f"{n:02}", "(" + " OR ".join("tag:domain::" + d for d in group) + ")",
              row["assessment"])
    if domains != assigned:
        raise ValueError(f"Unassigned domains {domains - assigned}")


if __name__ == "__main__":
    schedule(sys.argv[1] if len(sys.argv) > 1 else "syllabus.csv")

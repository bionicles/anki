"""Check shipped TSVs and their maps. Use the deck tests for package imports."""
import argparse
import csv
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


def read_export(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for line in stream:
            if line.startswith("#columns:"):
                columns = line[9:].rstrip("\r\n").split("\t")
                break
        else:
            raise ValueError(f"{path}: missing #columns")
        rows = list(csv.DictReader(stream, fieldnames=columns, delimiter="\t", strict=True))
    if not rows:
        raise ValueError(f"{path}: empty export")
    return rows


def audit(package):
    rows = read_export(package.with_suffix(".tsv"))
    ids, guids, cues = set(), set(), defaultdict(list)
    binary = 0
    for i, row in enumerate(rows, 1):
        if None in row or None in row.values():
            raise ValueError(f"{package}: wrong width at record {i}")
        for name in ("GUID", "CardID", "Question", "Answer", "Tags",
                     "Source" if "Source" in row else "Citation"):
            if not row.get(name, "").strip():
                raise ValueError(f"{package}: empty {name} at record {i}")
        key = row["CardID"]
        if key in ids or row["GUID"] in guids:
            raise ValueError(f"{package}: duplicate identity at {key}")
        ids.add(key)
        guids.add(row["GUID"])
        cue = tuple(unicodedata.normalize("NFC", " ".join(row.get(k, "").split())).casefold()
                    for k in ("Question", "Choices", "Chart", "Figure"))
        cues[cue].append(key)
        binary += bool(re.fullmatch(r"(yes|no)\.?", row["Answer"].strip(), re.I))
    path = package.with_name("coverage.csv")
    if not path.exists():
        path = path.with_suffix(".tsv")
    mapped, statuses = set(), Counter()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="," if path.suffix == ".csv" else "\t"):
            links = next(row[k] for k in ("card_ids", "card_id", "CardIDs") if k in row).split()
            state = row.get("component_status", "linked")
            if (state not in {"linked", "covered", "partial", "gap"} or
                    (state == "gap") != (not links) or len(set(links)) != len(links)
                    or ("Cards" in row and int(row["Cards"]) != len(links))):
                raise ValueError(f"{path}: inconsistent coverage at {row}")
            statuses[state] += 1
            mapped.update(links)
    if mapped != ids:
        raise ValueError(f"{path}: missing or unknown IDs {sorted(mapped ^ ids)[:10]}")
    print(package.stem, len(rows), dict(statuses), f"binary={binary}")
    for group in cues.values():
        if len(group) > 1:
            print("  Inspect shared prompt:", *group)
    return guids


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("decks"))
    args = parser.parse_args()
    seen = set()
    for package in sorted(args.root.glob("*/*.apkg")) + sorted(args.root.glob("*/release/*.apkg")) + sorted(args.root.glob("*/extension/release/*.apkg")):
        guids = audit(package)
        if seen & guids:
            raise ValueError(f"{package}: GUID collision with another release")
        seen.update(guids)
    if not seen:
        parser.error("no shipped packages found")
    print(f"{len(seen):,} distinct notes")


if __name__ == "__main__":
    main()

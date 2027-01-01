"""Regressions for the current published syllabi, including optional additions."""
import csv
from collections import defaultdict
from pathlib import Path

# Floors describe the published maps. A hit says nothing about factual accuracy.
FLOORS = {
    "acsm-cpt": (170, 3),
    "series-65": (262, 3),
    "cmt": (615, 4),
    "quant-systematic-trading": (138, 5),
    "frontier-ml": (250, 5),
    "aws-security-specialty": (70, 6),
    "law-school": (601, 3),
    "mechatronics": (414, 4),
    "cpa": (112, 4),
}


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t" if path.suffix == ".tsv" else ","))


def check_project(folder, count, minimum):
    project = folder.name
    base = folder / "release" if (folder / "release").is_dir() else folder
    groups = defaultdict(set)
    for row in read(base / "coverage.csv"):
        if project == "aws-security-specialty":
            key = row["component"].split()[0]
        elif project == "series-65":
            key = row["topic_id"]
        else:
            key = row["objective"]
        groups[key].update(row.get("card_ids", row.get("card_id")).split())
    if len(groups) != count:
        raise ValueError(f"{project} has {len(groups)} objectives, expected {count}")
    if project not in {"mechatronics", "cpa", "law-school"}:
        for row in read(folder / "extension/release/coverage.csv"):
            key = row["objective"]
            if key not in groups:
                raise ValueError(f"Unknown addition {project} {key}")
            groups[key].update(row["card_ids"].split())
    short = {k: len(v) for k, v in groups.items() if len(v) < minimum}
    if short:
        raise ValueError(f"{project} below recorded coverage floor {short}")
    print(project, len(groups), "mapped units, minimum links", min(map(len, groups.values())))


def check_medical(folder):
    # Keep the 40 full-length readings distinct from the extension's short drills.
    passages = read(folder / "release/mcat-cars-coverage.tsv")
    if len({p["Passage"] for p in passages}) != 40 or len(passages) != 40:
        raise ValueError("Expected 40 distinct CARS passages")
    components = ("BasicMeaning", "Rhetoric", "Connections", "Argument", "Application", "NewEvidence")
    for row in passages:
        if not 500 <= int(row["PassageWords"]) <= 600:
            raise ValueError(f"Review passage length for {row['Passage']}")
        ids = []
        for skill in components:
            linked = row[skill + "IDs"].split()
            if not linked or len(linked) != int(row[skill + "Cards"]):
                raise ValueError(f"Missing {skill} on {row['Passage']}")
            ids.extend(linked)
        if len(set(ids)) != len(ids) or sorted(ids) != sorted(row["QuestionIDs"].split()):
            raise ValueError(f"Check reasoning classifications for {row['Passage']}")
    print("40 CARS passages checked for length and all six reasoning components")
    science = read(folder / "release/mcat-science-coverage.tsv")
    expected = {"MCAT." + row["Subtopic"].split()[0] for row in science}
    cases = read(folder / "extension/release/coverage.csv")
    actual = {r["objective"]: len(r["card_ids"].split()) for r in cases}
    if len(expected) != 31 or {k for k in actual if k.startswith("MCAT.")} != expected:
        raise ValueError("MCAT supplemental categories differ from the science coverage map")
    if any(actual[k] < 2 for k in expected):
        raise ValueError("Missing MCAT paired exercise")
    for exam in ("Step1", "Step2CK", "Step3"):
        for topic in ("bone", "growth", "skin", "prostate", *(f"evidence{i}" for i in range(1, 7))):
            if actual.get(f"{exam}.{topic}", 0) < 3:
                raise ValueError(f"Incomplete case set {exam} {topic}")
    if sum(k.startswith("CARS.") and n >= 3 for k, n in actual.items()) < 3:
        raise ValueError("Missing CARS passage or exercise")
    print("mcat-usmle", len(expected), "paired science categories, passage and Step exercises verified")


if __name__ == "__main__":
    for name, limits in FLOORS.items():
        check_project(Path("decks") / name, *limits)
    check_medical(Path("decks/mcat-usmle"))

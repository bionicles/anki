"""Check the independent printed-page inventory against the mapped practice cards."""
import csv
from collections import Counter
from pathlib import Path

# January 2027 printed page numbers and representative task counts, in page order.
PAGES = {
    "AUD": (7, [8,7,8,6,8,9,10,9,7,7,7,7,11,9,10,8,9,7]),
    "FAR": (7, [12,10,10,9,6,11,11,8,10,10,9,7]),
    "REG": (6, [12,7,14,10,4,10,7,8,8,10,9,6]),
    "BAR": (7, [11,11,12,4,8,8,10,10,10,8,9,11]),
    "ISC": (7, [8,12,9,11,12,8,12,10,8,5]),
    "TCP": (6, [10,8,7,10,10,9,6,8,9,7,7,7]),
}


def records(name):
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t" if name.endswith(".tsv") else ","))


def check():
    expected = {f"{section}{page}.{row}" for section, (start, counts) in PAGES.items()
                for page, count in enumerate(counts, start) for row in range(1, count + 1)}
    groups = {m["objective"]: set(m["card_ids"].split()) for m in records("components.csv")}
    cards = {c["CardID"]: set(c["Tags"].split()) for c in records("cards.tsv")}
    used, covered, levels = set(), set(), Counter()
    for task in records("tasks.csv"):
        key = task["PrintedPage"] + "." + task["Row"]
        group, card, level = task["Group"], task["CardID"], task["BlueprintSkill"]
        if key not in expected or card in used or not group.startswith(key[:3] + "."):
            raise ValueError(f"Unknown or repeated task or mismatched section at {key}")
        expected.remove(key)
        needed = {"practice::blueprint", "blueprint::" + key, "target::" + level, "section::" + key[:3]}
        if card not in groups[group] or not needed <= cards[card]:
            raise ValueError(f"Check objective or card tags for {key}")
        covered.add(group)
        used.add(card)
        levels[level] += 1
    if expected or covered != set(groups) or len(covered) != 112:
        raise ValueError(f"Missing tasks {sorted(expected)} or groups {sorted(set(groups) - covered)}")
    if levels != Counter(recall=248, application=322, analysis=94, evaluation=6):
        raise ValueError(f"Unexpected blueprint skill totals {levels}")
    if used != {k for k, tags in cards.items() if "practice::blueprint" in tags}:
        raise ValueError("Unmapped blueprint practice card")
    print(f"{len(used)} task references in {len(covered)} groups, links and tags verified")


if __name__ == "__main__":
    check()

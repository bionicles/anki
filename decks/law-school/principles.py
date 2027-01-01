"""Audit shared questions independently of Anki. Render the offline dictionary."""
import argparse
import json
from collections import Counter
from pathlib import Path

from check_scope import records, check


def inventory():
    cards = {r["CardID"]: r for r in records("cards.tsv")}
    terms = {}
    labels = set()
    tracks = Counter()
    for row in records("components.csv"):
        name = row["objective"]
        if not name.startswith("core-"):
            continue
        domain = row["domain"].removeprefix("core-")
        term = row["component"]
        if name in terms or term.casefold() in labels:
            raise ValueError(f"Duplicate concept {name}")
        labels.add(term.casefold())
        ids = row["card_ids"].split()
        triple = []
        for role in ("term", "apply", "contrast"):
            key = "law-" + name.replace(".", "-") + "-" + role
            card = cards[key]
            tags = card["Tags"].split()
            if key not in ids or not {"layer::principles", "subject::"+domain, "skill::"+role} <= set(tags):
                raise ValueError(f"Missing practice or wrong tags at {key}")
            if role == "term" and f"“{term}”" not in card["Question"]:
                raise ValueError(f"Wrong definition cue at {key}")
            triple.append(card)
        if len(ids) != 3 or len({c["Source"] for c in triple}) != 1:
            raise ValueError(f"Expected one cited source and three prompts for {name}")
        definition, application, contrast = triple
        track, = (t for t in definition["Tags"].split() if t.startswith("track::"))
        tracks[track] += 1
        if any([t for t in card["Tags"].split() if t.startswith("track::")] != [track]
               for card in (application, contrast)):
            raise ValueError(f"Inconsistent study track for {name}")
        scope = definition["Question"].split(" — ", 1)[0]
        if not scope or not all(c["Question"].startswith(scope + " — ") for c in triple):
            raise ValueError(f"Inconsistent scope on prompts for {name}")
        source, url = definition["Source"].rsplit(" · ", 1)
        if not url.startswith("https://") or " " in url:
            raise ValueError(f"Invalid source link for {name}")
        terms[name] = dict(term=term, subject=domain, definition=definition["Answer"],
                           scope=scope, source=source, url=url, objective=name,
                           practice=[[c["Question"].split(" — ", 1)[1], c["Answer"]]
                                     for c in (application, contrast)])
    if sum("layer::principles" in c["Tags"].split() for c in cards.values()) != 3 * len(terms):
        raise ValueError("Missing glossary entries")
    if tracks != {"track::language": 179, "track::international": 146, "track::examples": 147}:
        raise ValueError(f"Check the published study track sizes {tracks}")
    return terms


def audit_map(terms):
    targets = {r["objective"] for r in records("outline.csv")}
    counts = Counter()
    seen = set()
    for row in records("crosswalk.csv"):
        key = row["framework"], row["unit"]
        links = row["objectives"].split()
        if (key in seen or not links or not set(links) <= targets or not row["focus"].strip()
                or not row["source"].startswith("https://")):
            raise ValueError(f"Check benchmark {key}")
        prefix = {"ALI": "core-litigation.", "ICCPR": "core-rights."}.get(key[0])
        if prefix and prefix + key[1] not in links:
            raise ValueError(f"Wrong exercise for {key}")
        counts[key[0]] += 1
        seen.add(key)
    expected = {"NCBE": 52, "SRA": 14, "FLSC": 7, "DRiG": 8,
                "ALI": 31, "PICC": 11, "ICCPR": 22}
    if counts != expected:
        raise ValueError(f"Unexpected benchmark counts {counts}")
    for framework, start, stop in (("ALI", 1, 31), ("ICCPR", 6, 27), ("PICC", 1, 11)):
        for n in range(start, stop + 1):
            if (framework, str(n)) not in seen:
                raise ValueError(f"Missing {framework} unit {n}")
    ncbe = {"Business": 9, "Procedure": 7, "Constitutional": 5, "Contracts": 8,
            "Criminal": 4, "Evidence": 6, "Property": 5, "Torts": 8}
    for subject, count in ncbe.items():
        for unit in "I II III IV V VI VII VIII IX".split()[:count]:
            if ("NCBE", f"{subject} {unit}") not in seen:
                raise ValueError(f"Missing NCBE {subject} {unit}")
    print(f"{len(terms)} terms and {len(seen)} benchmark links checked")


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    check()
    terms = inventory()
    audit_map(terms)
    data = sorted(terms.values(), key=lambda entry: entry["term"].casefold())
    template = Path("glossary.template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    document = template.replace("/*ENTRIES*/", payload)
    path = args.directory / "glossary.html"
    if args.write:
        path.write_text(document, encoding="utf-8")
    elif not path.is_file() or path.read_text(encoding="utf-8") != document:
        raise ValueError("Glossary differs from source cards. Rebuild the release.")


if __name__ == "__main__":
    run()

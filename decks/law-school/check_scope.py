"""Check the authority register and keep course, local and sitting selections separate."""
import csv
from collections import Counter
from datetime import date


def records(name):
    with open(name, encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t" if name.endswith(".tsv") else ","))


def check():
    cards = {r["CardID"]: r for r in records("cards.tsv")}
    tasks = Counter()
    for r in records("register.csv"):
        key = r["CardID"]
        card = cards.pop(key)
        tags = set(card["Tags"].split())
        jurisdiction = r["jurisdiction"]
        if (r["authority"] != card["Source"] or "https://" not in r["authority"]
                or not r["forum"] or not r["review_owner"]
                or not date.fromisoformat(r["law_from"]) <= date.fromisoformat(r["law_through"])
                <= date.fromisoformat(r["checked"])):
            raise ValueError(f"Check authority or interval for {key}")
        local = jurisdiction in {"us::ny", "us::ca"}
        layer = "exam" if key.startswith("law-nextgen-") else "local" if local else "course"
        if key.startswith("law-core-"):
            layer = "principles"
        scope_tags = {t for t in tags if t.startswith(("law::", "layer::", "task::", "exam::", "sitting::"))}
        expected = {"law::" + jurisdiction, "layer::" + layer}
        if local:
            state = jurisdiction[-2:]
            prefix = {"ny": "NY CPLR ", "ca": "California Evidence Code "}[state]
            if not key.startswith(f"law-{state}-") or not card["Question"].startswith(prefix):
                raise ValueError(f"Local rule lacks its own authority on {key}")
        if layer == "exam":
            task = key.split("-")[2]
            expected.update({"exam::nextgen", "sitting::2027-02", "task::" + task})
            tasks[task] += 1
            if (r["sitting"] != "2027-02" or r["testable_law_cutoff"] != "supplied facts"
                    or not r["exam_source"].startswith("https://www.ncbex.org/")
                    or r["exam_source"] not in card["Source"]
                    or f"task {int(task)} ·" not in card["Source"]):
                raise ValueError(f"Check exam source and task for {key}")
        elif any(r[field] for field in ("exam_source", "sitting", "testable_law_cutoff")):
            raise ValueError(f"Unexpected exam claim on {key}")
        if scope_tags != expected:
            raise ValueError(f"Inconsistent scope on {key}")
    if cards or set(tasks) != {f"{n:02}" for n in range(1, 29)} or min(tasks.values()) < 3:
        raise ValueError("Missing register entry or insufficient NextGen skill practice")
    print("Authority register and 28 NextGen task selections verified")


if __name__ == "__main__":
    check()

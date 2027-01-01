"""Install all releases in one temporary Anki profile and exercise in-place updates."""
import re
import tempfile
from pathlib import Path

from anki.collection import Collection
from anki.import_export_pb2 import ImportAnkiPackageRequest, ImportCsvRequest

from audit_releases import read_export
from verify_updates import stage_stale_answers


def inventory(col):
    rows = col.db.all("select n.guid, n.id, c.id, c.did, c.due, c.ivl, c.reps "
                      "from notes n join cards c on n.id = c.nid")
    result = {guid: fields for guid, *fields in rows}
    if len(result) != len(rows) or len(rows) != col.note_count():
        raise ValueError("Expected one card per distinct note GUID")
    return result


def verify(col, root):
    releases = sorted(root.glob("*/*.apkg")) + sorted(root.glob("*/release/*.apkg"))
    extra = sorted(root.glob("*/extension/release/*.apkg"))
    if not releases:
        raise ValueError("No base decks found")
    wanted = {}
    for package in releases + extra:
        rows = read_export(package.with_suffix(".tsv"))
        before = inventory(col)
        col.import_anki_package(ImportAnkiPackageRequest(package_path=str(package.resolve())))
        after = inventory(col)
        guids = {r["GUID"] for r in rows}
        if (len(guids) != len(rows) or after.keys() - before.keys() != guids
                or any(after.get(g) != ids for g, ids in before.items())):
            raise ValueError(f"{package} changed other notes or imported unexpected identities")
        for row in rows:
            wanted[row["GUID"]] = row
        print(package.stem, len(rows), flush=True)
    # Give an actual scheduling history to a card targeted by each update.
    patches = sorted(root.glob("*/review-update.tsv"))
    by_guid = inventory(col)
    for patch in patches:
        guid = read_export(patch)[0]["GUID"]
        cid = by_guid[guid][1]
        card = col.get_card(cid)
        card.reps, card.ivl, card.due = 12, 15, 28
        card.type, card.queue = 2, 2
        col.update_card(card)
    before = inventory(col)
    updated = 0
    ids = {guid: fields[1] for guid, fields in before.items()}
    for patch in patches:
        rows = read_export(patch)
        for row in rows:
            old = wanted[row["GUID"]]
            if old != row:
                raise ValueError(f"Wrong update target in {patch}")
        stage_stale_answers(col, rows, ids)
        meta = col.get_csv_metadata(str(patch.resolve()), None)
        result = col.import_csv(ImportCsvRequest(path=str(patch.resolve()), metadata=meta))
        if len(result.log.updated) != len(rows):
            raise ValueError(f"Unexpected update count in {patch}")
        updated += len(rows)
    if before != inventory(col):
        raise ValueError("TSV update changed identities, decks or scheduling values")
    decks = {d.id: d.name for d in col.decks.all_names_and_ids()}
    seen = {}
    for guid, data in col.db.all("select guid, flds from notes"):
        row = wanted[guid]
        fields = data.split("\x1f")
        did = before[guid][2]
        if "Deck" in row and decks[did] != row["Deck"]:
            raise ValueError(f"Unexpected placement of {row['CardID']} in {decks[did]}")
        if any(row[field] not in fields for field in ("CardID", "Question", "Answer")):
            raise ValueError(f"Field mismatch at {row['CardID']}")
        if re.fullmatch(r"(?:yes|no)\.?", row["Answer"].strip(), re.I):
            raise ValueError(f"Bare judgment at {row['CardID']}")
        cue = tuple(" ".join(row.get(k, "").split()).casefold()
                    for k in ("Question", "Choices", "Chart", "Figure"))
        if cue in seen:
            raise ValueError(f"Shared prompt in {seen[cue]} and {row['CardID']}")
        seen[cue] = row["CardID"]
    print(f"Verified {len(wanted):,} cards together, {updated} updated, {len(seen):,} distinct prompts")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        col = Collection(str(Path(tmp) / "combined.anki2"))
        try:
            verify(col, Path("decks"))
        finally:
            col.close()

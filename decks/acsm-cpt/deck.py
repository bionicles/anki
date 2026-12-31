"""Rebuild the original ACSM model from the tagged, HTML-enabled export."""
import argparse
import sys
import tempfile
from pathlib import Path

import genanki

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "deck-builder/scripts"))
from audit_releases import audit, read_export

NAME = "ACSM-CPT"
FIELDS = ["CardID", "Question", "Answer", "Source"]
MODEL = genanki.Model(
    1702507101, "ACSM CPT study note", sort_field_index=1,
    fields=[{"name": k} for k in FIELDS],
    templates=[dict(name="Study", qfmt="{{Question}}",
                    afmt='{{FrontSide}}<hr id="answer">{{Answer}}<div class="source">{{Source}} · {{CardID}}</div>')],
    css=".card {font: 20px/1.5 system-ui; text-align:left; max-width:42em; margin:2em auto; padding:0 1em} "
        ".source{font-size:.72em;opacity:.75;margin-top:2em}",
)


def verify(path, rows):
    from anki.collection import Collection
    from anki.import_export_pb2 import ImportAnkiPackageRequest, ImportCsvRequest
    with tempfile.TemporaryDirectory() as work:
        col = Collection(str(Path(work) / "acsm.anki2"))
        try:
            col.import_anki_package(ImportAnkiPackageRequest(package_path=str(path.resolve())))
            expected = {row["GUID"]: row for row in rows}

            def snapshot():
                found = {}
                for cid in col.find_cards(""):
                    card = col.get_card(cid)
                    note = card.note()
                    row = expected[note.guid]
                    if (note.guid in found or note.fields != [row[k] for k in FIELDS]
                            or set(note.tags) != set(row["Tags"].split())
                            or col.decks.name(card.did) != NAME
                            or note["Question"] not in card.question() or note["Answer"] not in card.answer()):
                        raise ValueError(row["CardID"])
                    found[note.guid] = (note.id, cid)
                if found.keys() != expected.keys() or len(col.find_notes("")) != len(rows):
                    raise ValueError("missing or extra notes")
                return found

            before = snapshot()
            for nid, _ in before.values():
                note = col.get_note(nid)
                note["Answer"] += " [test]"
                col.update_note(note)
            tsv = str(ROOT / (NAME + ".tsv"))
            col.import_csv(ImportCsvRequest(path=tsv, metadata=col.get_csv_metadata(tsv, None)))
            if before != snapshot():
                raise ValueError("identities changed")
        finally:
            col.close()
    print(f"Verified import and TSV updates for {len(rows)} cards")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("build", "test"))
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    audit(ROOT / (NAME + ".apkg"))
    rows = read_export(ROOT / (NAME + ".tsv"))
    if args.action == "test":
        verify(args.package, rows)
    else:
        if args.package.exists() or args.package.suffix != ".apkg":
            parser.error("choose a new .apkg output")
        deck = genanki.Deck(1702507102, NAME, description="Independent study aligned to the July 2025 ACSM-CPT outline.")
        for pos, row in enumerate(rows, 1):
            deck.add_note(genanki.Note(model=MODEL, fields=[row[k] for k in FIELDS],
                                       tags=row["Tags"].split(), guid=row["GUID"], due=pos))
        genanki.Package(deck).write_to_file(args.package)

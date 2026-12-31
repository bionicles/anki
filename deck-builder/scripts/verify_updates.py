"""Verify optional text updates against their exact shipped packages."""
import tempfile
from pathlib import Path

from anki.collection import Collection
from anki.import_export_pb2 import ImportAnkiPackageRequest, ImportCsvRequest

from audit_releases import read_export


def verify(tsv):
    folder = tsv.parent / "release"
    package, = (folder if folder.is_dir() else tsv.parent).glob("*.apkg")
    rows = read_export(tsv)
    keys = {row["CardID"] for row in rows}
    with tempfile.TemporaryDirectory() as work:
        col = Collection(str(Path(work) / "check.anki2"))
        try:
            col.import_anki_package(ImportAnkiPackageRequest(package_path=str(package)))

            def identities():
                return {key: col.find_cards(f'CardID:"{key}"') for key in keys}

            before = identities()
            total = col.card_count(), col.note_count()
            meta = col.get_csv_metadata(str(tsv), None)
            result = col.import_csv(ImportCsvRequest(path=str(tsv), metadata=meta))
            if (before != identities() or len(result.log.updated) != len(rows)
                    or total != (col.card_count(), col.note_count())):
                raise ValueError(f"unexpected update counts for {tsv}")
            for row in rows:
                cid, = before[row["CardID"]]
                card = col.get_card(cid)
                note = card.note()
                if (note.guid != row["GUID"] or any(note[k] != row[k] for k in note.keys())
                        or row["Question"] not in card.question() or row["Answer"] not in card.answer()):
                    raise ValueError(row["CardID"])
            print(f"Verified {len(keys)} in-place updates in {package.name}")
        finally:
            col.close()


if __name__ == "__main__":
    for path in sorted(Path("decks").resolve().glob("*/review-update.tsv")):
        verify(path)

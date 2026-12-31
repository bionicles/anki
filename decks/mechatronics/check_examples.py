"""Regression checks using worked examples independent of the package builder."""
import csv
import html
import sys
from pathlib import Path

with Path(sys.argv[1], "Mechatronics.tsv").open(encoding="utf-8") as stream:
    rows = {r[2].removeprefix("Mechatronics-"): r for r in
            csv.reader((s for s in stream if not s.startswith("#")), delimiter="\t")}

expected = {
    "M05.node1-apply": "6 V",  # two 4k loads make the lower leg 2k
    "M05.node1-open": "8 V",
    "M07.loopcase0-test": "1936",  # 1.56 V of 3.3 V, 4096 bins
    "M11.field163-clear": "0xA1",
    "M12.scan0-read": "2, 6",
    "M13.plant0-size": "5.556 s",  # 50 / (1 + 2 × 4)
    "M14.statecase0-apply": "[2.6, -1.6]ᵀ",
    "M16.axis0-limit": "14 mm",  # 4 mm at full speed and 10 mm braking
}
for key, value in expected.items():
    if rows[key][4] != value:
        raise ValueError(f"Recheck {key} against {value}")
if "(x >> 1) & 0x07u" not in html.unescape(rows["M11.field163-read"][3]):
    raise ValueError("Check escaping of C operators")
if sum("<img " in row[3] for row in rows.values()) < 210:
    raise ValueError("Missing chart or schematic questions")

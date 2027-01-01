"""Render closed-book packets from the very same questions Anki imports."""
from pathlib import Path
import sys

from check_tasks import records


def render():
    lines = ["# CPA task-based simulations", "",
             "Allow 15 minutes per file. Use a blank workpaper and cite the exhibits behind each answer. "
             "Treat each changed fact as an independent alternative to the original file. "
             "Use US GAAP or US federal tax law as applicable. "
             "Award one point per correct output supported by reasoning. "
             "Redo any missed decision before trying the next file in that section. "
             "These are independent drills without an official scoring conversion.", ""]
    cards = {r["CardID"]: r for r in records("cards.tsv")
             if "practice::simulation" in r["Tags"].split()}
    for section in ("AUD", "FAR", "REG", "BAR", "ISC", "TCP"):
        for variant in (1, 2, 3):
            key = section + str(variant)
            group = [cards.pop(f"CPA-TBS-{key}-{i}") for i in range(1, 6)]
            context, = {r["Question"].split(" ◆ ")[0] for r in group}
            title, exhibits = context.split(" — ")
            lines.extend([f"## {key} · {title}", ""])
            a, b_and_c = exhibits.removeprefix("A. ").split(" B. ")
            b, c = b_and_c.split(" C. ")
            for label, facts in zip("ABC", (a, b, c)):
                lines.extend([f"**Exhibit {label}** · {facts}", ""])
            for i, row in enumerate(group, 1):
                if not {"section::" + section, "simulation::" + key} <= set(row["Tags"].split()):
                    raise ValueError(row["CardID"])
                lines.append(f'{i}. {row["Question"].split(" ◆ ")[1]}')
            lines.extend(["", "<details><summary>Score this workpaper</summary>", ""])
            for i, row in enumerate(group, 1):
                lines.append(f'{i}. **{row["Answer"]}** {row["Explanation"]}')
            source, = {r["Source"] for r in group}
            lines.extend(["", source, "", f"Review errors with `tag:simulation::{key}`.",
                          "", "</details>", ""])
    if cards:
        raise ValueError(f"Unassigned simulation decisions {list(cards)}")
    return "\n".join(lines)


if __name__ == "__main__":
    path = Path("simulations.md")
    if sys.argv[1:] == ["--write"]:
        path.write_text(render(), encoding="utf-8")
    elif path.read_text(encoding="utf-8") != render():
        sys.exit("Run python3 simulations.py --write and review the changes")

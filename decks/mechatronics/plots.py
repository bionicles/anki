"""Generate original lab traces. Each row is an independent observation."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
# Skill, trace title, x and y labels, x and y values, accessible description.
TRACES = [
    ("M01.rates", "Position record", "Time (s)", "Position (mm)",
     [0, 1, 2, 3, 4], [0, 4, 6, 6, 2], "Positions at seconds 0 through 4 are 0, 4, 6, 6 and 2 mm."),
    ("M02.springs", "Bench compression test", "Compression (mm)", "Load (N)",
     [0, 2, 4, 6, 8], [0, 6, 12, 18, 24], "Loads of 0, 6, 12, 18 and 24 N at compression increments of 2 mm from zero."),
    ("M03.stress", "Tensile specimen", "Strain (%)", "Stress (MPa)",
     [0, 0.1, 0.2, 0.3, 0.4], [0, 100, 200, 220, 230], "Every 0.1 percent strain from zero gives 0, 100, 200, 220 and 230 MPa."),
    ("M04.gears", "Drive reversal", "Motor position (turns)", "Output position (degrees)",
     [0, 1, 2, 3, 4, 5], [0, 0, 0, 45, 90, 135], "At motor turns 0 to 5, output angles are 0, 0, 0, 45, 90 and 135 degrees."),
    ("M05.transients", "Capacitor charge", "Time (ms)", "Voltage (V)",
     [0, 2, 4, 6, 8], [0, 6.32, 8.65, 9.50, 9.82], "Voltage readings every 2 ms from zero are 0, 6.32, 8.65, 9.50, 9.82 V."),
    ("M06.opamp", "Amplifier sweep", "Input (V)", "Output (V)",
     [0, 1, 2, 3, 4, 5], [0, 2, 4, 6, 6, 6], "Input 0 through 5 V in 1 V steps gives 0, 2, 4, 6, 6 and 6 V."),
    ("M07.calibration", "Pressure channel", "Pressure (kPa)", "Voltage (V)",
     [0, 25, 50, 75, 100], [0.5, 1.5, 2.5, 3.5, 4.5], "From 0 to 100 kPa in steps of 25, voltages are 0.5, 1.5, 2.5, 3.5 and 4.5."),
    ("M08.spectrum", "Vibration spectrum", "Frequency (Hz)", "Amplitude (mm/s)",
     [0, 20, 40, 60, 80, 100, 120], [0, 1, 4, 1, 2, 0, 1], "From 0 to 120 Hz in 20 Hz steps, amplitudes are 0, 1, 4, 1, 2, 0 and 1 mm/s."),
    ("M09.dcdrive", "Motor operating line", "Speed (rad/s)", "Torque (N·m)",
     [0, 50, 100, 150, 200], [4, 3, 2, 1, 0], "From 0 to 200 rad/s in 50 rad/s steps, torques are 4, 3, 2, 1 and 0 N·m."),
    ("M10.heat", "Thermal soak", "Time (min)", "Case temperature (°C)",
     [0, 5, 10, 15, 20, 25], [20, 36, 44, 48, 50, 50], "From 0 to 25 minutes at 5 minute intervals, temperatures are 20, 36, 44, 48, 50 and 50 °C."),
    ("M11.deadlines", "Execution times", "Job number", "CPU time (ms)",
     [1, 2, 3, 4, 5], [2, 3, 6, 4, 2], "Jobs 1 to 5 take 2, 3, 6, 4 and 2 ms."),
    ("M12.sequence", "Sampled input", "Scan number", "Input state",
     [1, 2, 3, 4, 5, 6, 7], [0, 1, 1, 0, 1, 1, 0], "Scans 1 to 7 read low, high, high, low, high, high, low."),
    ("M13.response", "Axis step test", "Time (s)", "Position (mm)",
     [0, 1, 2, 3, 4, 5], [0, 14, 25, 18, 20, 20], "Samples each second starting at zero read 0, 14, 25, 18, 20 and 20 mm."),
    ("M14.estimation", "Estimator record", "Sample", "Innovation (mm)",
     [1, 2, 3, 4, 5], [3, 2, 3, 2, 5], "Innovations are 3, 2, 3, 2 and 5 mm in that order."),
    ("M15.trajectory", "Feed axis", "Time (s)", "Speed (m/s)",
     [0, 1, 3, 4], [0, 2, 2, 0], "Speed rises linearly from zero to 2 m/s at 1 second, stays level to 3 seconds, then falls linearly to zero at 4 seconds."),
    ("M16.loop", "Loop receiver", "Current (mA)", "Voltage (V)",
     [4, 8, 12, 16, 20], [0.8, 1.6, 2.4, 3.2, 4], "Currents of 4, 8, 12, 16 and 20 mA yield 0.8, 1.6, 2.4, 3.2 and 4 V."),
]


def main():
    (ROOT / "media").mkdir(exist_ok=True)
    with (ROOT / "figures.tsv").open(encoding="utf-8", newline="") as source:
        extra = [row for row in csv.reader(source, delimiter="\t")
                 if row and row[0] != "CardID" and not row[0].endswith("-trace")]
    with (ROOT / "figures.tsv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["CardID", "Side", "Filename", "Description"])
        for skill, title, xlabel, ylabel, x, y, description in TRACES:
            path = f"media/mech_{skill.replace('.', '_')}.png"
            fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
            ax.set_title(title, loc="left", weight="bold", pad=12, color="#153047")
            ax.set(xlabel=xlabel, ylabel=ylabel, xticks=x)
            if skill.startswith(("M08", "M11", "M14")):
                ax.bar(x, y, width=(x[1] - x[0]) * .48, color="#087976")
            else:
                ax.plot(x, y, "o-", color="#087976", lw=2.4, markersize=6,
                        drawstyle="steps-post" if skill.startswith("M12") else "default")
            if skill.startswith(("M07", "M16")):
                ax.set_yticks(sorted(set(y)))
            if skill.startswith("M13"):
                ax.set_yticks(range(0, 26, 5))
            if skill.startswith("M12"):
                ax.set_yticks([0, 1])
            ax.set_axisbelow(True)
            ax.grid(axis="y", color="#d2e0e5")
            ax.spines[["top", "right"]].set_visible(False)
            fig.savefig(ROOT / path, dpi=140)
            plt.close(fig)
            writer.writerow([f"Mechatronics-{skill}-trace", "front", path, description])


        writer.writerows(extra)


if __name__ == "__main__":
    main()

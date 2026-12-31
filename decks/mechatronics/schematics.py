"""Original schematic exercises with explicit connectivity and sample times."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon

ROOT = Path(__file__).resolve().parent
INK, TEAL = "#17324c", "#007c74"


def wire(*points):
    plt.plot(*zip(*points), color=INK, lw=2, solid_capstyle="round")


def label(x, y, text):
    plt.text(x, y, text, ha="center", va="center", color=TEAL,
             fontsize=12, weight="bold")


def dot(x, y):
    plt.plot(x, y, 'o', color=INK, ms=5)


def ground(x, y):
    for i in range(3):
        w = .35 - .1*i
        wire((x-w, y-.12*i), (x+w, y-.12*i))


def part(x, y, text, vertical=False, capacitor=False):
    ax = plt.gca()
    if capacitor:
        for offset in (-.1, .1):
            if vertical:
                wire((x-.4, y+offset), (x+.4, y+offset))
            else:
                wire((x+offset, y-.4), (x+offset, y+.4))
        end = .1
    else:
        w, h = (.4, 1.2) if vertical else (1.2, .4)
        ax.add_patch(Rectangle((x-w/2, y-h/2), w, h, ec=INK, fc="#e9f6f5", lw=2))
        end = .6
    for sign in (-1, 1):
        if vertical:
            wire((x, y+sign), (x, y+sign*end))
        else:
            wire((x+sign, y), (x+sign*end, y))
    label(x+1.15 if vertical else x, y if vertical else y+.72, text)


def sheet():
    fig, ax = plt.subplots(figsize=(7, 3.6))
    ax.set(xlim=(0, 11), ylim=(-.3, 5.7), aspect="equal")
    ax.axis("off")
    return fig


def save(fig, name, j):
    fig.savefig(ROOT / "media" / f"mech_{name}_{j}.png", dpi=120,
                bbox_inches="tight", pad_inches=.08)
    plt.close(fig)


def circuits():
    for j, (v, r, s, t) in enumerate([(12,2,4,4),(15,3,6,3),(5,1,2,2),(24,4,12,6),(10,3,3,6),(20,5,10,10)]):
        fig = sheet()
        label(.85, 4, f"+{v} V")
        wire((1.6,4),(2,4))
        part(3,4,f"R1  {r} kΩ")
        wire((4,4),(8,4),(8,3))
        wire((5,4),(5,3))
        dot(5,4)
        label(5.5,4.6,"X")
        for x, name in [(5,f"R2\n{s} kΩ"),(8,f"R3\n{t} kΩ")]:
            part(x,2,name,True)
            wire((x,1),(x,.55))
            ground(x,.55)
        save(fig, "divider", j)

    for j, (r,c) in enumerate([(1,10),(2,20),(4,5),(5,2),(10,4),(8,10)]):
        fig = sheet()
        inv = bool(j % 2)
        label(1,4,"Vin")
        wire((1.7,4),(3,4))
        part(4,4,f"{c} µF" if inv else f"{r} kΩ",capacitor=inv)
        wire((5,4),(9,4))
        label(9.7,4,"Vout")
        dot(7,4)
        wire((7,4),(7,3))
        part(7,2,f"{r} kΩ" if inv else f"{c} µF",True,not inv)
        wire((7,1),(7,.55))
        ground(7,.55)
        save(fig, "filter", j)

    for j, (r,f) in enumerate([(1,4),(2,12),(3,6),(4,20),(5,15),(6,18)]):
        fig = sheet()
        plt.gca().add_patch(Polygon([(5,1),(5,3.6),(8,2.3)],ec=INK,fc="#e9f6f5",lw=2))
        label(5.4,2.9,"−")
        label(5.4,1.7,"+")
        wire((8,2.3),(9.2,2.3))
        label(10,2.3,"Vout")
        wire((4,2.9),(4,4.6),(5.3,4.6))
        part(6.3,4.6,f"Rf  {f} kΩ")
        wire((7.3,4.6),(8.6,4.6),(8.6,2.3))
        dot(8.6,2.3)
        dot(4,2.9)
        wire((3.5,2.9),(5,2.9))
        part(2.5,2.9,f"{r} kΩ")
        if j % 2 == 0:
            label(.75,2.9,"Vin")
            wire((4.6,1.3),(4.6,1.7),(5,1.7))
            ground(4.6,1.3)
        else:
            wire((1.5,2.9),(1.5,2.2))
            ground(1.5,2.2)
            label(.75,1.1,"Vin")
            wire((1.5,1.1),(3.9,1.1),(3.9,1.7),(5,1.7))
        save(fig, "opamp", j)


def contact(x, y, name, inverted):
    label(x,y+.86,name)
    for s in (-1,1):
        wire((x+s*1.5,y),(x+s*.24,y))
        wire((x+s*.24,y-.45),(x+s*.24,y+.45))
    if inverted:
        wire((x-.42,y-.54),(x+.42,y+.54))


def plc():
    for j in range(8):
        fig = sheet()
        wire((.7,.4),(.7,5))
        wire((10.4,.4),(10.4,5))
        wire((.7,3.5),(1.3,3.5))
        contact(2.8,3.5,'A',j in (2,3,6,7))
        contact(5.8,3.5,'C' if j%2==0 else 'B',j%2==0 and j>=4)
        x = 4.3 if j%2 else 1.3
        for dx in (0,3):
            wire((x+dx,3.5),(x+dx,1.2))
            dot(x+dx,3.5)
        contact(x+1.5,1.2,'C' if j%2 else 'B',j%2 and j>=4)
        wire((7.3,3.5),(8.3,3.5))
        plt.gca().add_patch(Circle((8.8,3.5),.5,fill=False,ec=INK,lw=2))
        label(8.8,4.5,'Q')
        wire((9.3,3.5),(10.4,3.5))
        save(fig,"ladder",j)

    for j, bits in enumerate(['01100111','11001010','00111100','01111001','10010011','00011000','10111011','01010101','11101111','00000111','01000001','11100101']):
        fig, ax = plt.subplots(figsize=(6,2.5),layout='constrained')
        values = list(map(int,bits))
        ax.step(range(1,10), values+[values[-1]],where='post',color=TEAL,lw=2)
        ax.scatter(range(1,9),values,color=INK,zorder=5)
        ax.set(xticks=range(1,9),yticks=[0,1],xlabel="Scan",ylabel="Input",
               ylim=(-.2,1.2), xlim=(.7,8.7))
        ax.grid(alpha=.2)
        save(fig,"scan",j)


if __name__ == "__main__":
    circuits()
    plc()

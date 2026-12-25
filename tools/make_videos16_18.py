"""Short (~15 s) bright sales videos 16-18, with a mid-video price tag."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vidlib2 import *

OUT = Path(sys.argv[1]); ONLY = sys.argv[2:]


def tag(fr):
    # small "$79 · link on my channel" chip near the bottom
    fr.d.rounded_rectangle((250, 1700, 830, 1780), 40, fill=(20, 16, 50, 200))
    fr.d.text((540, 1740), "$79 · link on my channel", font=semi(40), fill=YEL + (255,), anchor="mm")


def cta2(fr):
    y = fr.text("Get the whole bot team.", bold(96), 400, INK, 0.0, pop=True)
    y = fr.text("$79 one-time. Runs on your computer.", semi(58), y + 30, YEL, 0.3)
    fr.pill((80, y + 60, 1000, y + 200), MINT, "LINK ON MY CHANNEL", 0.6, font=bold(64))
    fr.text("Subscribe for a new bot breakdown every day", semi(46), y + 260, INK, 1.2)
    fr.text("Paper money only. Educational software, not financial advice. Trading involves risk.",
            reg(38), 1640, (235, 235, 255), 0.2)


def points(title, items, color, ex=False):
    def scene(fr):
        if ex: example(fr)
        fr.text(title, semi(58), 250, color, 0.0)
        y = 400
        for i, (a, b) in enumerate(items):
            st = 0.25 + i * 1.6
            lines = wrap(fr.d, b, reg(42), 820)
            h = 110 + 52 * len(lines)
            k = fr.card((70, y, 1010, y + h), st, alpha=40)
            if k:
                al = int(255 * k)
                fr.d.text((110, y + 26), a, font=bold(52), fill=color + (al,))
                yy = y + 96
                for ln in lines:
                    fr.d.text((110, yy), ln, font=reg(42), fill=INK + (al,)); yy += 52
            y += h + 22
        if fr.T > 2.0: tag(fr)
    return scene


def hook(a, b, col):
    def scene(fr):
        y = fr.text(a, bold(100), 520, INK, 0.0, pop=True)
        fr.text(b, bold(100), y + 20, col, 0.45, pop=True)
    return scene


V16 = [(2.2, hook("My trading bot can copy famous investors.", "It still doesn't trust them.", PINK)),
       (8.0, points("How Copycat works", [
           ("Reads their filings", "What top investors bought and sold last quarter"),
           ("Knows it's old news", "Those filings arrive up to 45 days late"),
           ("Only gives advice", "It never trades and never vetoes on its own"),
           ("Skeptic still decides", "Every buy needs the same 13 checks")], PINK)),
       (4.6, cta2)]

V17 = [(2.2, hook("Options scare most people.", "My bot only takes defined risk.", CYAN)),
       (8.0, points("How Spreads trades options", [
           ("Rising stock?", "A call spread. Falling stock? A put spread"),
           ("Max loss known up front", "It never sells an uncovered option"),
           ("Skeptic signs every spread", "No signature, and the book refuses it"),
           ("Paper only", "Practice options before risking a dollar")], CYAN)),
       (4.6, cta2)]

V18 = [(2.2, hook("My trading bot has a researcher.", "He doesn't believe anything.", YEL)),
       (8.0, points("Scholar's rules for new ideas", [
           ("No source, no entry", "Every idea needs a link to where it came from"),
           ("Test it on history", "It must help in both halves of years of data"),
           ("Don't add risk", "Worst drop can't get more than 2 points worse"),
           ("Reaper checks again", "Scholar never changes the settings himself")], YEL)),
       (4.6, cta2)]

jobs = {"16": (V16, "video-16-copycat.mp4"), "17": (V17, "video-17-options-spreads.mp4"),
        "18": (V18, "video-18-scholar.mp4")}
for k, (sc, name) in jobs.items():
    if not ONLY or k in ONLY:
        render(sc, OUT / name)

"""Brighter sales videos 13-15."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vidlib2 import *

OUT = Path(sys.argv[1]); ONLY = sys.argv[2:]

# ---------- 13: why didn't you buy
def v13_hook(fr):
    y = fr.text("I asked my trading bot:", bold(90), 470, INK, 0.0, pop=True)
    fr.text("\"Why didn't you buy TSLA today?\"", bold(96), y + 20, YEL, 0.4, pop=True)


ANS = [("Charts", CYAN, "The setup was there. A pullback to support."),
       ("Hunter", MINT, "I proposed it: buy 250, stop 238, target 266."),
       ("Skeptic", PINK, "That pays 1.3x the risk. My minimum is 2x."),
       ("Skeptic", PINK, "Not signed. No signature, no order."),
       ("Guardrails", ORANGE, "So nothing was bought. Cash stays safe.")]


def v13_answer(fr):
    example(fr)
    fr.text("Here's what it told me", semi(56), 230, INK, 0.0)
    y = 360
    for i, (who, col, msg) in enumerate(ANS):
        st = 0.25 + i * 1.15
        lines = wrap(fr.d, msg, reg(50), 760)
        h = 96 + 62 * len(lines)
        k = fr.card((80, y, 1000, y + h), st, alpha=40)
        if k:
            a = int(255 * k)
            fr.d.ellipse((104, y + 22, 164, y + 82), fill=col + (a,))
            fr.d.text((134, y + 52), who[0], font=bold(36), fill=(20, 16, 50, a), anchor="mm")
            fr.d.text((190, y + 20), who, font=bold(46), fill=col + (a,))
            yy = y + 84
            for ln in lines:
                fr.d.text((190, yy), ln, font=reg(50), fill=INK + (a,)); yy += 62
        y += h + 24


def v13_end(fr):
    y = fr.text("Every \"no\" comes with a reason.", bold(96), 480, INK, 0.0, pop=True)
    fr.text("You learn more from the trades it skips.", bold(72), y + 40, MINT, 0.5)


V13 = [(3.2, v13_hook), (7.6, v13_answer), (3.4, v13_end), (4.8, cta)]

# ---------- 14: many bots vs this one
ROWS = [("One strategy", "8 bots that check each other"),
        ("Black box", "Explains every trade"),
        ("Keeps trading when losing", "Half size at -12.5%, stops at -25%"),
        ("Real money from day 1", "Paper money first"),
        ("Monthly subscription", "$79 once. You own the code")]


def v14_hook(fr):
    y = fr.text("Most trading bots", bold(104), 480, INK, 0.0, pop=True)
    fr.text("vs. the one I built.", bold(104), y, MINT, 0.35, pop=True)


def v14_table(fr):
    fr.d.text((300, 250), "MANY BOTS", font=bold(44), fill=PINK + (255,), anchor="mm")
    fr.d.text((780, 250), "THIS ONE", font=bold(44), fill=MINT + (255,), anchor="mm")
    y = 330
    for i, (a, b) in enumerate(ROWS):
        st = 0.3 + i * 1.3
        k = fr.card((60, y, 520, y + 210), st, fill=(255, 92, 170), alpha=45, slide=-60)
        k2 = fr.card((560, y, 1020, y + 210), st + 0.35, fill=(60, 255, 180), alpha=45)
        if k:
            yy = y + 40
            for ln in wrap(fr.d, a, semi(44), 400):
                fr.d.text((90, yy), ln, font=semi(44), fill=INK + (int(255 * k),)); yy += 54
        if k2:
            yy = y + 40
            for ln in wrap(fr.d, b, semi(44), 400):
                fr.d.text((590, yy), ln, font=semi(44), fill=INK + (int(255 * k2),)); yy += 54
        y += 236


def v14_end(fr):
    y = fr.text("Built to teach you,", bold(104), 500, INK, 0.0, pop=True)
    fr.text("not to hype you.", bold(104), y, YEL, 0.35, pop=True)


V14 = [(3.0, v14_hook), (7.6, v14_table), (3.0, v14_end), (4.8, cta)]

# ---------- 15: what you get (bright remake)
KIT = [("Full Python source code", "Read it, change it, own it"), ("20-minute setup guide", "Windows and Mac, no coding needed"),
       ("Free Alpaca paper account", "Practice money, real market prices"), ("8-bot decision team", "Every trade explained in plain English"),
       ("History replay", "Test the rules on years of data"), ("Built-in kill switch", "Stops itself at a 25% drop")]


def v15_hook(fr):
    y = fr.text("Most trading bots are black boxes.", bold(96), 470, INK, 0.0, pop=True)
    fr.text("This one shows you exactly why it buys.", bold(96), y + 30, MINT, 0.5, pop=True)


def v15_kit(fr):
    fr.text("Everything you get for $79", semi(58), 250, YEL, 0.0)
    y = 380
    for i, (a, b) in enumerate(KIT):
        st = 0.3 + i * 0.95
        k = fr.card((70, y, 1010, y + 170), st, alpha=40)
        if k:
            al = int(255 * k)
            fr.d.ellipse((100, y + 50, 170, y + 120), fill=MINT + (al,))
            fr.d.line([(118, y + 86), (132, y + 100), (154, y + 70)], fill=(20, 16, 50, al), width=8)
            fr.d.text((200, y + 32), a, font=bold(50), fill=INK + (al,))
            fr.d.text((200, y + 100), b, font=reg(40), fill=SOFT + (al,))
        y += 190


V15 = [(3.4, v15_hook), (7.4, v15_kit), (4.8, cta)]

jobs = {"13": (V13, "video-13-why-no-buy.mp4"), "14": (V14, "video-14-most-bots-vs-mine.mp4"),
        "15": (V15, "video-15-what-you-get-bright.mp4")}
for k, (sc, name) in jobs.items():
    if not ONLY or k in ONLY:
        render(sc, OUT / name)

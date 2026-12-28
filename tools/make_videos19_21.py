"""15 s bright videos 19-21: conflict hook, one animated visual, end question."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vidlib2 import *

OUT = Path(sys.argv[1]); ONLY = sys.argv[2:]


def tag(fr):
    fr.d.rounded_rectangle((250, 1700, 830, 1780), 40, fill=(20, 16, 50, 200))
    fr.d.text((540, 1740), "$79 · link on my channel", font=semi(40), fill=YEL + (255,), anchor="mm")


def hook(a, b, col):
    def scene(fr):
        y = fr.text(a, bold(100), 520, INK, 0.0, pop=True)
        fr.text(b, bold(100), y + 20, col, 0.45, pop=True)
    return scene


def cta_q(question):
    def scene(fr):
        y = fr.text("Get the whole bot team.", bold(92), 360, INK, 0.0, pop=True)
        y = fr.text("$79 one-time. Runs on your computer.", semi(56), y + 24, YEL, 0.3)
        fr.pill((80, y + 50, 1000, y + 190), MINT, "LINK ON MY CHANNEL", 0.6, font=bold(64))
        fr.text(question, bold(60), y + 260, PINK, 1.0)
        fr.text("Paper money only. Educational software, not financial advice. Trading involves risk.",
                reg(38), 1640, (235, 235, 255), 0.2)
    return scene


# ---- 19: Hunter vs Skeptic, 13 checks tick up, one fails
CHECKS = ["Fresh data", "Numbers match", "Trend confirmed", "Payoff check", "Sane stop", "Not chasing",
          "Volatility OK", "Proven edge", "Costs OK", "Not crowded", "Not on tilt", "No desperation", "News check"]


def v19_checks(fr):
    example(fr)
    fr.d.text((540, 260), "HUNTER: \"Buy it.\"", font=bold(64), fill=MINT + (255,), anchor="mm")
    fr.d.text((540, 350), "SKEPTIC: 13 checks first.", font=bold(56), fill=PINK + (255,), anchor="mm")
    n = min(13, int(fr.T / 0.42))
    cx, cy, R = 540, 820, 250
    fr.d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(255, 255, 255, 60), width=34)
    if n:
        fr.d.arc((cx - R, cy - R, cx + R, cy + R), -90, -90 + 360 * min(n, 12) / 13, fill=MINT + (255,), width=34)
    if n == 13:
        fr.d.arc((cx - R, cy - R, cx + R, cy + R), -90 + 360 * 12 / 13, 270, fill=PINK + (255,), width=34)
    fr.d.text((cx, cy - 20), f"{n}/13", font=bold(130), fill=INK + (255,), anchor="mm")
    if n:
        fr.d.text((cx, cy + 90), CHECKS[n - 1], font=semi(48), fill=(MINT if n < 13 else PINK) + (255,), anchor="mm")
    if n == 13:
        fr.d.text((540, 1180), "Fed decision tomorrow.", font=bold(60), fill=INK + (255,), anchor="mm")
        fr.pill((240, 1260, 840, 1390), PINK, "VETOED", 5.6, font=bold(80))
    if fr.T > 2: tag(fr)


V19 = [(2.2, hook("My trading bot argues with itself.", "Guess who wins.", PINK)), (7.8, v19_checks),
       (4.8, cta_q("Team Hunter or Team Skeptic?"))]


# ---- 20: gut vs bot position size
def v20_size(fr):
    example(fr)
    fr.text("$10,000 paper account", semi(58), 250, INK, 0.0)
    # bar of the account, with risk sliver filling
    x0, x1, y0, y1 = 100, 980, 420, 520
    fr.d.rounded_rectangle((x0, y0, x1, y1), 30, fill=(255, 255, 255, 50))
    k = ease((fr.T - 0.5) / 1.5)
    w = (x1 - x0) * 0.015  # true scale
    fr.d.rounded_rectangle((x0, y0, x0 + max(28, w * k), y1), 30, fill=PINK + (255,))
    fr.d.text((540, 580), "Max loss on one trade: 1.5% = $150", font=bold(52), fill=PINK + (255,), anchor="mm")
    rows = [(2.2, "Buy at $100. Stop at $95.", INK), (3.4, "$5 at risk per share", SOFT),
            (4.6, "$150 ÷ $5 = 30 shares", MINT)]
    y = 760
    for st, txt, col in rows:
        k2 = fr.a(st)
        if k2 > 0:
            fr.d.text((540, y + int((1 - k2) * 30)), txt, font=bold(66), fill=col + (int(255 * k2),), anchor="mm")
        y += 150
    if fr.T > 5.6:
        fr.pill((160, 1260, 920, 1390), MINT, "SIZED BY MATH", 5.6, font=bold(70))
    if fr.T > 2: tag(fr)


V20 = [(2.2, hook("Your gut picks the size.", "My bot uses math.", MINT)), (7.8, v20_size),
       (4.8, cta_q("How much do you risk per trade?"))]


# ---- 21: three circuit breakers
LEVELS = [(5, "-5% in a day", "Sells everything. Done for the day.", YEL),
          (10, "-10% in a week", "No new buys until Monday.", ORANGE),
          (25, "-25% from the peak", "Kill switch. Waits for you.", PINK)]


def v21_breakers(fr):
    fr.text("3 circuit breakers", semi(60), 250, INK, 0.0)
    y = 420
    for i, (lvl, a, b, col) in enumerate(LEVELS):
        st = 0.4 + i * 2.2
        k = fr.card((70, y, 1010, y + 330), st, alpha=40)
        if k:
            al = int(255 * k)
            # switch flips from green ON to colored OFF
            flip = ease((fr.T - st - 0.8) / 0.4)
            sx, sy = 120, y + 120
            fr.d.rounded_rectangle((sx, sy, sx + 180, sy + 90), 45, fill=(MINT if flip < 0.5 else col) + (al,))
            kx = sx + 45 + int(90 * flip)
            fr.d.ellipse((kx - 38, sy + 7, kx + 38, sy + 83), fill=(255, 255, 255, al))
            fr.d.text((340, y + 70), a, font=bold(58), fill=col + (al,))
            for j, ln in enumerate(wrap(fr.d, b, reg(44), 620)):
                fr.d.text((340, y + 160 + j * 54), ln, font=reg(44), fill=INK + (al,))
        y += 360
    if fr.T > 2: tag(fr)


V21 = [(2.2, hook("Bad day in the market?", "My bot pulls the plug.", YEL)), (7.8, v21_breakers),
       (4.8, cta_q("Would you follow these rules?"))]

jobs = {"19": (V19, "video-19-hunter-vs-skeptic.mp4"), "20": (V20, "video-20-gut-vs-math.mp4"),
        "21": (V21, "video-21-circuit-breakers.mp4")}
for k, (sc, name) in jobs.items():
    if not ONLY or k in ONLY:
        render(sc, OUT / name)

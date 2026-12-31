"""15 s bright videos 22-24: conflict hook, one animated visual, end question."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vidlib2 import *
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



OUT = Path(sys.argv[1]); ONLY = sys.argv[2:]


# ---- 22: overnight gap, a % counter climbs to +6%
def v22_gap(fr):
    example(fr)
    fr.text("Before the open", semi(60), 250, INK, 0.0)
    v = 6.2 * ease((fr.T - 0.3) / 3.2)
    col = MINT if v < 5 else PINK
    fr.d.text((540, 620), f"+{v:.1f}%", font=bold(220), fill=col + (255,), anchor="mm")
    fr.d.text((540, 800), "since yesterday's close", font=reg(46), fill=SOFT + (255,), anchor="mm")
    # gauge
    x0, x1, y = 120, 960, 920
    fr.d.rounded_rectangle((x0, y, x1, y + 40), 20, fill=(255, 255, 255, 50))
    lim = x0 + (x1 - x0) * 5 / 8
    fr.d.line((lim, y - 30, lim, y + 70), fill=PINK + (255,), width=6)
    fr.d.text((lim, y + 110), "+5% limit", font=semi(40), fill=PINK + (255,), anchor="mm")
    fr.d.rounded_rectangle((x0, y, x0 + max(40, (x1 - x0) * min(v, 8) / 8), y + 40), 20, fill=col + (255,))
    if v >= 5:
        fr.d.text((540, 1180), "Skeptic: \"That's chasing.\"", font=bold(60), fill=INK + (255,), anchor="mm")
        fr.pill((240, 1260, 840, 1390), PINK, "BLOCKED", 4.2, font=bold(80))
    if fr.T > 2: tag(fr)


V22 = [(2.2, hook("The stock jumped 6% overnight.", "My bot refused to buy.", PINK)), (7.8, v22_gap),
       (4.8, cta_q("Would you have bought it?"))]


# ---- 23: five slots fill, the sixth is refused
def v23_slots(fr):
    example(fr)
    fr.text("Open positions", semi(60), 250, INK, 0.0)
    names = ["NVDA", "AAPL", "MSFT", "AMZN", "META", "AMD"]
    y = 400
    for i, nm in enumerate(names):
        st = 0.3 + i * 0.9
        k = fr.card((140, y, 940, y + 130), st, alpha=40 if i < 5 else 0)
        if k:
            al = int(255 * k)
            if i < 5:
                fr.d.text((190, y + 65), f"{i + 1}", font=bold(56), fill=MINT + (al,), anchor="lm")
                fr.d.text((290, y + 65), nm, font=bold(56), fill=INK + (al,), anchor="lm")
                fr.d.text((900, y + 65), "OPEN", font=semi(40), fill=MINT + (al,), anchor="rm")
            else:
                fr.d.rounded_rectangle((140, y, 940, y + 130), 24, outline=PINK + (al,), width=6)
                fr.d.text((290, y + 65), nm, font=bold(56), fill=PINK + (al,), anchor="lm")
                fr.d.text((900, y + 65), "NO SLOT", font=semi(40), fill=PINK + (al,), anchor="rm")
        y += 150
    if fr.T > 5.4:
        fr.d.text((540, 1380), "Max 5 positions. No exceptions.", font=bold(56), fill=INK + (255,), anchor="mm")
    if fr.T > 2: tag(fr)


V23 = [(2.2, hook("My bot found a 6th great trade.", "It said no.", YEL)), (7.8, v23_slots),
       (4.8, cta_q("How many stocks do you hold?"))]


# ---- 24: the filter, a counter drops as rules apply
STEPS = [(0.4, "Every stock in the scan", 100, INK), (2.0, "Under $5? Out.", 72, YEL),
         (3.6, "Thin trading volume? Out.", 41, ORANGE), (5.2, "Leveraged ETFs? Out.", 36, PINK)]


def v24_filter(fr):
    example(fr)
    fr.text("Before Hunter even looks", semi(58), 250, INK, 0.0)
    cur = STEPS[0][2]
    for st, txt, n, col in STEPS:
        if fr.T >= st: cur = n
    shown = cur
    fr.d.text((540, 560), f"{shown}", font=bold(240), fill=MINT + (255,), anchor="mm")
    fr.d.text((540, 720), "stocks left", font=reg(46), fill=SOFT + (255,), anchor="mm")
    y = 840
    for st, txt, n, col in STEPS[1:]:
        k = fr.a(st)
        if k > 0:
            fr.d.text((540, y + int((1 - k) * 30)), txt, font=bold(60), fill=col + (int(255 * k),), anchor="mm")
        y += 120
    if fr.T > 6.2:
        fr.d.text((540, 1300), "Min $5 a share · $20M traded a day", font=semi(44), fill=INK + (255,), anchor="mm")
    if fr.T > 2: tag(fr)


V24 = [(2.2, hook("Penny stocks?", "My bot won't even look.", YEL)), (7.8, v24_filter),
       (4.8, cta_q("Ever lost money on a penny stock?"))]

jobs = {"22": (V22, "video-22-overnight-gap.mp4"), "23": (V23, "video-23-sixth-trade.mp4"),
        "24": (V24, "video-24-penny-stocks.mp4")}
for k, (sc, name) in jobs.items():
    if not ONLY or k in ONLY:
        render(sc, OUT / name)

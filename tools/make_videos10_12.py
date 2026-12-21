"""Brighter sales videos 10-12."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vidlib2 import *

OUT = Path(sys.argv[1])
ONLY = sys.argv[2:]  # optional: render only these numbers

# ---------- video 10: group chat
CHAT = [("Charts", CYAN, "NVDA just broke out above resistance."),
        ("Hunter", MINT, "I want in. Buy 184, stop 171, target 202."),
        ("Chronicle", YEL, "News is quiet. No Fed this week."),
        ("Skeptic", PINK, "Payoff is only 1.4x. I need 2x. Not signing."),
        ("Hunter", MINT, "Fine. Target 212?"),
        ("Skeptic", PINK, "That's 2.2x. 13 checks passed. Signed."),
        ("Guardrails", ORANGE, "Max 1.5% of the account at risk. Sized."),
        ("Broker", INK, "Order sent. Stop-loss placed.")]


def v10_hook(fr):
    y = fr.text("I put 8 trading bots", bold(100), 470, INK, 0.0, pop=True)
    y = fr.text("in a group chat.", bold(100), y, INK, 0.25, pop=True)
    fr.text("They argue about every trade.", bold(80), y + 40, YEL, 0.8)


def v10_chat(fr):
    example(fr)
    fr.text("#trade-desk", semi(56), 220, INK, 0.0)
    step = 1.05
    shown = [i for i in range(len(CHAT)) if fr.T >= 0.2 + i * step]
    # keep the last 5 messages on screen, newest at the bottom
    vis = shown[-6:]
    y = 360
    for i in vis:
        who, col, msg = CHAT[i]
        lines = wrap(fr.d, msg, reg(50), 760)
        h = 96 + 62 * len(lines)
        st = 0.2 + i * step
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


def v10_end(fr):
    y = fr.text("8 bots. 1 trade.", bold(110), 520, INK, 0.0, pop=True)
    fr.text("Nothing gets bought unless Skeptic signs it.", bold(72), y + 40, MINT, 0.4)


V10 = [(3.2, v10_hook), (9.2, v10_chat), (3.2, v10_end), (4.8, cta)]

# ---------- video 11: bad month meter
def v11_hook(fr):
    y = fr.text("What does my trading bot do", bold(96), 470, INK, 0.0, pop=True)
    fr.text("when it has a bad month?", bold(96), y, PINK, 0.35, pop=True)


def meter(fr, v):
    x0, x1, y0, y1 = 140, 940, 520, 1500
    fr.d.rounded_rectangle((x0, y0, x0 + 160, y1), 40, fill=(255, 255, 255, 40))
    fill_h = (y1 - y0) * v / 25.0
    col = MINT if v < 12.5 else (YEL if v < 25 else PINK)
    if fill_h > 0:
        fr.d.rounded_rectangle((x0, y0, x0 + 160, y0 + max(80, fill_h)), 40, fill=col + (255,))
    for lvl, lab, c in [(12.5, "12.5%  PROBATION", YEL), (25, "25%  KILL SWITCH", PINK)]:
        yy = y0 + (y1 - y0) * lvl / 25.0
        fr.d.line((x0 - 20, yy, x0 + 200, yy), fill=c + (255,), width=6)
        fr.d.text((x0 + 230, yy), lab, font=bold(48), fill=c + (255,), anchor="lm")
    fr.d.text((x0 + 80, y0 - 60), f"-{v:.1f}%", font=bold(64), fill=INK + (255,), anchor="mm")
    fr.d.text((x0 + 230, y0 + 30), "drop from the peak", font=reg(40), fill=SOFT + (255,), anchor="lm")


def v11_normal(fr):
    example(fr)
    fr.text("Normal days", semi(60), 260, MINT, 0.0)
    meter(fr, 6.0 * ease(fr.T / 2.5))
    fr.text("Full size. Payoff must be 2x the risk.", semi(48), 1600, INK, 0.8)


def v11_probation(fr):
    example(fr)
    fr.text("Down 12.5%: probation", semi(60), 260, YEL, 0.0)
    meter(fr, 6.0 + 6.5 * ease(fr.T / 1.5))
    y = fr.text("Every trade is cut to half size.", semi(48), 1580, INK, 1.4)
    fr.text("Skeptic now wants 2.5x the risk.", semi(48), y, YEL, 1.9)


def v11_kill(fr):
    example(fr)
    fr.text("Down 25%: kill switch", semi(60), 260, PINK, 0.0)
    meter(fr, 12.5 + 12.5 * ease(fr.T / 1.4))
    if fr.T > 1.4:
        y = fr.text("Sells everything. Stops buying.", semi(48), 1580, INK, 1.4)
        fr.text("Waits for YOU to turn it back on.", semi(48), y, PINK, 1.9)


def v11_end(fr):
    y = fr.text("Most bots keep trading", bold(96), 480, INK, 0.0, pop=True)
    y = fr.text("when they're losing.", bold(96), y, INK, 0.2, pop=True)
    fr.text("This one gets more careful.", bold(96), y + 40, MINT, 0.7, pop=True)


V11 = [(3.0, v11_hook), (3.4, v11_normal), (4.0, v11_probation), (4.0, v11_kill), (3.4, v11_end), (4.8, cta)]

# ---------- video 12: a day in the life
DAY = [("10:00 AM", "Chronicle reads the morning news", YEL),
       ("10:01", "Charts scans your watchlist", CYAN),
       ("10:02", "Hunter proposes the best setups", MINT),
       ("10:03", "Skeptic runs 13 checks on each", PINK),
       ("10:04", "Guardrails sizes it. Order + stop sent", ORANGE),
       ("4:30 PM", "Marks the paper account to market", SOFT),
       ("After a loss", "Reaper runs the post-mortem", PINK)]


def v12_hook(fr):
    y = fr.text("A day in the life", bold(110), 480, INK, 0.0, pop=True)
    fr.text("of my trading bot team.", bold(96), y, YEL, 0.35, pop=True)
    fr.text("(it works while I'm at my day job)", semi(52), y + 140, SOFT, 0.9)


def v12_day(fr):
    fr.text("Every trading day (Eastern time)", semi(52), 250, INK, 0.0)
    y = 380
    for i, (tm, txt, col) in enumerate(DAY):
        st = 0.25 + i * 1.05
        k = fr.card((80, y, 1000, y + 150), st, alpha=38)
        if k:
            a = int(255 * k)
            fr.d.text((120, y + 30), tm, font=bold(44), fill=col + (a,))
            fr.d.text((120, y + 88), txt, font=reg(42), fill=INK + (a,))
        y += 172


def v12_end(fr):
    y = fr.text("You set it up once.", bold(100), 500, INK, 0.0, pop=True)
    y = fr.text("It runs on a schedule on your computer.", bold(72), y + 30, MINT, 0.4)
    fr.text("About 20 minutes to set up. Guide included.", semi(52), y + 40, SOFT, 0.9)


V12 = [(3.2, v12_hook), (8.4, v12_day), (3.4, v12_end), (4.8, cta)]

jobs = {"10": (V10, "video-10-bot-group-chat.mp4"), "11": (V11, "video-11-bad-month.mp4"),
        "12": (V12, "video-12-day-in-the-life.mp4")}
for k, (sc, name) in jobs.items():
    if not ONLY or k in ONLY:
        render(sc, OUT / name)

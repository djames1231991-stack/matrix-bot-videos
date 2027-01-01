"""Upgraded format, videos 25-27: colour themes, word-by-word kinetic hooks, one visual, end question."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import vidlib2
from vidlib2 import *
from PIL import Image, ImageDraw, ImageChops

THEMES = {"teal": ((8, 70, 90), (20, 130, 120), (40, 90, 60)),
          "sunset": ((120, 30, 80), (230, 90, 60), (90, 40, 20)),
          "midnight": ((14, 20, 70), (40, 60, 160), (30, 40, 110))}


def make_bg(name):
    top, bot, gl = THEMES[name]
    col = Image.new("RGB", (1, H + 120))
    for y in range(H + 120):
        k = y / (H + 120)
        col.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3)))
    g = col.resize((W, H + 120))
    glow = Image.new("RGB", (W, H + 120), (0, 0, 0)); gd = ImageDraw.Draw(glow)
    for r in range(700, 0, -20):
        a = 1 - r / 700
        gd.ellipse((W * 0.25 - r, 600 - r, W * 0.25 + r, 600 + r), fill=tuple(int(c * a) for c in gl))
    g = ImageChops.add(g, glow)
    d = ImageDraw.Draw(g, "RGBA")
    for y in range(0, H + 120, 60):
        for x in range(30, W, 60):
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 36))
    return g


def kinetic(fr, words, y, size, start=0.0, step=0.16, hi=(), hicol=YEL, width=920):
    """Words appear one at a time with a pop; words in `hi` are coloured. Returns y below."""
    f = bold(size); lines, cur = [], []
    for w in words.split():
        t = " ".join(cur + [w])
        if fr.d.textlength(t, font=f) <= width: cur.append(w)
        else: lines.append(cur); cur = [w]
    lines.append(cur); i = 0
    for ln in lines:
        x = 80
        for w in ln:
            k = fr.a(start + i * step, 0.18)
            if k > 0:
                sc = 1.0 + 0.25 * math.sin(min(1, k) * math.pi)
                ff = fnt("Inter-Bold.otf", size * sc)
                col = hicol if w.strip(".,?!\"").lower() in hi else INK
                fr.d.text((x, y + size * 0.55), w, font=ff, fill=col + (int(255 * k),), anchor="lm")
            x += fr.d.textlength(w + " ", font=f); i += 1
        y += int(size * 1.18)
    return y


def tag(fr):
    fr.d.rounded_rectangle((250, 1700, 830, 1780), 40, fill=(10, 10, 30, 200))
    fr.d.text((540, 1740), "$79 · link on my channel", font=semi(40), fill=YEL + (255,), anchor="mm")


def hook(text, hi, hicol):
    return lambda fr: kinetic(fr, text, 560, 104, 0.0, 0.17, hi, hicol)


def cta_q(question, qcol=PINK):
    def scene(fr):
        y = kinetic(fr, "Get the whole bot team.", 330, 92, 0.0, 0.1, ("bot", "team."), MINT)
        y = fr.text("$79 one-time. Runs on your computer.", semi(56), y + 24, YEL, 0.5)
        fr.pill((80, y + 50, 1000, y + 190), MINT, "LINK ON MY CHANNEL", 0.8, font=bold(64))
        kinetic(fr, question, y + 250, 76, 1.3, 0.14, tuple(w.strip(".,?!\"").lower() for w in question.split()), qcol)
        fr.text("Paper money only. Educational software, not financial advice. Trading involves risk.",
                reg(38), 1640, (235, 235, 255), 0.2)
    return scene


OUT = Path(sys.argv[1]); ONLY = sys.argv[2:]


# ---- 25: Buy or skip? A chart, a stop way too tight, Skeptic blocks (stop_sane is a hard check)
PX = [100, 98, 101, 99, 103, 102, 106, 104, 108, 107, 111, 110, 114, 113, 117]


def v25_chart(fr):
    example(fr)
    fr.text("BUY OR SKIP?", bold(72), 230, YEL, 0.0)
    x0, x1, yb, yt = 110, 970, 1150, 520
    lo, hi = 95, 120
    Y = lambda p: yb - (p - lo) / (hi - lo) * (yb - yt)
    n = len(PX); shown = max(2, int(n * ease((fr.T - 0.2) / 2.0)))
    pts = [(x0 + i * (x1 - x0) / (n - 1), Y(p)) for i, p in enumerate(PX[:shown])]
    fr.d.line(pts, fill=MINT + (255,), width=10, joint="curve")
    if fr.T > 2.4:
        k = fr.a(2.4)
        ent = Y(117)
        fr.d.line((x0, ent, x1, ent), fill=(255, 255, 255, int(200 * k)), width=4)
        fr.d.text((x0, ent - 50), "Buy 117", font=semi(40), fill=INK + (int(255 * k),))
    if fr.T > 3.4:
        k = fr.a(3.4); st = Y(116.4)
        fr.d.line((x0, st + 6, x1, st + 6), fill=PINK + (int(255 * k),), width=6)
        fr.d.text((x0, st + 24), "Stop 116.40", font=semi(40), fill=PINK + (int(255 * k),))
    if fr.T > 4.6:
        fr.d.text((540, 1250), "Skeptic: \"Normal noise hits that stop.\"", font=bold(50), fill=INK + (255,), anchor="mm")
        fr.d.text((540, 1330), "Stops must sit 1 to 4 ATR away.", font=semi(46), fill=SOFT + (255,), anchor="mm")
        fr.pill((290, 1400, 790, 1520), PINK, "SKIP", 5.4, font=bold(84))
    if fr.T > 2: tag(fr)


V25 = ("teal", [(2.4, hook("Would you buy this chart? My bot said no.", ("no.",), PINK)), (7.8, v25_chart),
                (4.8, cta_q("Buy or skip?"))])


# ---- 26: Rule of the day, 12 trades then the lock
def v26_counter(fr):
    example(fr)
    fr.text("RULE OF THE DAY", bold(64), 230, YEL, 0.0)
    n = min(12, int(12 * ease((fr.T - 0.3) / 4.2)) + (1 if fr.T > 0.3 else 0))
    for i in range(12):
        r, c = divmod(i, 4)
        x, y = 150 + c * 200, 450 + r * 200
        on = i < n
        fr.d.rounded_rectangle((x, y, x + 160, y + 160), 30,
                               fill=(MINT + (230,)) if on else (255, 255, 255, 40))
        fr.d.text((x + 80, y + 80), str(i + 1), font=bold(64), fill=((20, 16, 50, 255) if on else (255, 255, 255, 120)), anchor="mm")
    if fr.T > 5.0:
        k = fr.a(5.0)
        fr.d.rounded_rectangle((150, 1100, 930, 1220), 30, fill=PINK + (int(255 * k),))
        fr.d.text((540, 1160), "LOCKED UNTIL TOMORROW", font=bold(56), fill=(255, 255, 255, int(255 * k)), anchor="mm")
        fr.d.text((540, 1300), "Max 12 trades a day. Overtrading is a leak.", font=semi(44), fill=INK + (255,), anchor="mm")
    if fr.T > 2: tag(fr)


V26 = ("sunset", [(2.4, hook("12 trades a day. Then it locks itself out.", ("12", "locks"), YEL)), (7.8, v26_counter),
                  (4.8, cta_q("Too many or too few?", YEL))])


# ---- 27: Fire a bot, 8 cards with vote bars
BOTS = [("Hunter", "finds trades", MINT), ("Skeptic", "argues with Hunter", PINK), ("Guardrails", "sizes every trade", YEL),
        ("Charts", "reads patterns", CYAN), ("Chronicle", "reads the news", ORANGE), ("Spreads", "models options", MINT),
        ("Reaper", "autopsies losses", PINK), ("Scholar", "tests new ideas", CYAN)]


def v27_cards(fr):
    fr.text("Your team has 8 bots.", bold(62), 230, INK, 0.0)
    for i, (nm, job, col) in enumerate(BOTS):
        r, c = divmod(i, 2)
        x, y = 80 + c * 470, 400 + r * 250
        st = 0.3 + i * 0.35
        k = fr.card((x, y, x + 450, y + 220), st, alpha=44)
        if k:
            al = int(255 * k)
            fr.d.text((x + 30, y + 50), nm, font=bold(54), fill=col + (al,), anchor="lm")
            fr.d.text((x + 30, y + 115), job, font=reg(38), fill=SOFT + (al,), anchor="lm")
            if fr.T > 3.8:
                kk = ease((fr.T - 3.8) / 1.5)
                fr.d.rounded_rectangle((x + 30, y + 160, x + 420, y + 190), 15, fill=(255, 255, 255, 50))
                wobble = 0.3 + 0.6 * abs(math.sin(i * 1.7 + fr.T * 2.2))
                fr.d.rounded_rectangle((x + 30, y + 160, x + 30 + 390 * wobble * kk + 1, y + 190), 15, fill=col + (255,))
    if fr.T > 5.6:
        fr.pill((190, 1440, 890, 1570), YEL, "FIRE ONE", 5.6, font=bold(72))
    if fr.T > 2: tag(fr)


V27 = ("midnight", [(2.4, hook("You can fire one of my 8 bots. Which one?", ("fire",), PINK)), (7.8, v27_cards),
                    (4.8, cta_q("Which bot goes? Comment a name."))])

jobs = {"25": (V25, "video-25-buy-or-skip-1.mp4"), "26": (V26, "video-26-twelve-trades.mp4"),
        "27": (V27, "video-27-fire-a-bot.mp4")}
for k, ((theme, sc), name) in jobs.items():
    if not ONLY or k in ONLY:
        vidlib2.BG = make_bg(theme)
        render(sc, OUT / name)

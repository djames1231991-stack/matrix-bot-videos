"""Brighter, animated style for videos 10+ (1080x1920, 30 fps)."""
import math, subprocess
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
INK = (255, 255, 255)
MINT, PINK, YEL, CYAN, ORANGE = (60, 255, 180), (255, 92, 170), (255, 222, 70), (90, 210, 255), (255, 150, 60)
SOFT = (215, 215, 245)
F = "/usr/share/fonts/opentype/inter/"


@lru_cache(None)
def fnt(name, size):
    return ImageFont.truetype(F + name, max(8, int(size)))


def bold(s): return fnt("Inter-Bold.otf", s)
def semi(s): return fnt("Inter-SemiBold.otf", s)
def reg(s): return fnt("Inter-Regular.otf", s)


def _bg():
    # bright indigo-to-violet gradient with a soft glow, plus a dot grid that drifts
    top, bot = (38, 44, 120), (110, 36, 140)
    col = Image.new("RGB", (1, H + 120))
    for y in range(H + 120):
        k = y / (H + 120)
        col.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3)))
    g = col.resize((W, H + 120))
    glow = Image.new("RGB", (W, H + 120), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r in range(700, 0, -20):
        a = int(70 * (1 - r / 700))
        gd.ellipse((W * 0.75 - r, 500 - r, W * 0.75 + r, 500 + r), fill=(a, a // 2, a))
    from PIL import ImageChops
    g = ImageChops.add(g, glow)
    d = ImageDraw.Draw(g, "RGBA")
    for y in range(0, H + 120, 60):
        for x in range(30, W, 60):
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 40))
    return g


BG = None


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]


class Frame:
    def __init__(self, im, T, dur):
        self.im, self.T, self.dur = im, T, dur
        self.d = ImageDraw.Draw(im, "RGBA")

    def a(self, start, fade=0.25):
        return ease((self.T - start) / fade)

    def text(self, s, f, y, color, start=0.0, x=80, width=920, gap=1.16, pop=False, anchor=None):
        """Wrapped text that slides up and fades in at `start` seconds. Returns the y below it."""
        for i, line in enumerate(wrap(self.d, s, f, width)):
            k = self.a(start + i * 0.07)
            if k > 0:
                ff = f
                if pop:
                    sc = 0.7 + 0.42 * k - 0.12 * max(0, k - 0.75) / 0.25 if k < 1 else 1.0
                    ff = fnt(Path(f.path).name, f.size * sc)
                yy = y + int((1 - k) * 40)
                self.d.text((x, yy), line, font=ff, fill=color + (int(255 * k),))
            y += int(f.size * gap)
        return y

    def card(self, box, start=0.0, fill=(255, 255, 255), alpha=34, r=24, slide=60):
        k = self.a(start)
        if k <= 0: return 0
        x0, y0, x1, y1 = box
        dx = int((1 - k) * slide)
        self.d.rounded_rectangle((x0 + dx, y0, x1 + dx, y1), r, fill=fill + (int(alpha * k),))
        return k

    def pill(self, box, color, label, start=0.0, font=None, ink=(20, 16, 50)):
        k = self.a(start, 0.2)
        if k <= 0: return
        x0, y0, x1, y1 = box
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        sc = 0.6 + 0.4 * k + 0.08 * math.sin(min(1, k) * math.pi)
        hw, hh = (x1 - x0) / 2 * sc, (y1 - y0) / 2 * sc
        self.d.rounded_rectangle((cx - hw, cy - hh, cx + hw, cy + hh), int(hh), fill=color + (int(255 * k),))
        f = font or bold(60)
        self.d.text((cx, cy), label, font=fnt(Path(f.path).name, f.size * sc), fill=ink + (int(255 * k),), anchor="mm")


def render(scenes, out):
    global BG
    if BG is None: BG = _bg()
    tmp = Path("/tmp/tt_frames"); tmp.mkdir(exist_ok=True)
    for f in tmp.glob("*.png"): f.unlink()
    total = sum(s[0] for s in scenes); i = 0; elapsed = 0.0
    for dur, fn in scenes:
        n = int(round(dur * FPS))
        for k in range(n):
            T = k / FPS
            off = int(((elapsed + T) * 25) % 60)
            im = BG.crop((0, off, W, off + H))
            fr = Frame(im, T, dur)
            d = fr.d
            # progress bar + brand
            p = (elapsed + T) / total
            d.rectangle((0, 0, W, 10), fill=(255, 255, 255, 50))
            d.rectangle((0, 0, int(W * p), 10), fill=MINT + (255,))
            d.text((80, 110), "MATRIX BOT PAPER TRADER", font=semi(32), fill=(255, 255, 255, 170))
            fn(fr)
            # scene-start flash
            if k < 5 and elapsed > 0:
                d.rectangle((0, 0, W, H), fill=(255, 255, 255, int(110 * (1 - k / 5))))
            im.save(tmp / f"{i:05d}.png"); i += 1
        elapsed += n / FPS
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "%05d.png"),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", str(out)], check=True)
    print(out, round(i / FPS, 1), "s")


def cta(fr):
    y = fr.text("Get the whole bot team.", bold(96), 440, INK, 0.0, pop=True)
    y = fr.text("$79 one-time. Instant download. Runs on your computer.", semi(58), y + 30, YEL, 0.35)
    fr.pill((80, y + 70, 1000, y + 220), MINT, "LINK IN BIO", 0.7, font=bold(72))
    fr.text("Paper money only. Educational software, not financial advice. Trading involves risk.",
            reg(38), 1640, (235, 235, 255), 0.2)


def example(fr):
    fr.d.text((1000, 112), "EXAMPLE", font=semi(32), fill=(255, 255, 255, 170), anchor="ra")

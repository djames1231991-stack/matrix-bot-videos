"""Royalty-free upbeat loop synthesized from scratch (no samples). Usage: music.py seconds out.wav [seed]"""
import sys, wave
import numpy as np
SR = 44100
secs = float(sys.argv[1]); out = sys.argv[2]; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
bpm = 118 + 4 * (seed % 3); beat = 60 / bpm
n = int(SR * secs); t = np.arange(n) / SR
mix = np.zeros(n)
def env(length, dec):
    x = np.arange(int(SR * length)) / SR
    return np.exp(-x * dec)
def add(sig, start):
    i = int(start * SR); j = min(n, i + len(sig))
    if i < n: mix[i:j] += sig[:j - i]
# kick + hat + clap
k_len = 0.35; kx = np.arange(int(SR * k_len)) / SR
kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-kx * 30)) * kx) * np.exp(-kx * 9)
rng = np.random.default_rng(seed)
hat = rng.standard_normal(int(SR * 0.05)) * env(0.05, 80) * 0.18
clap = rng.standard_normal(int(SR * 0.15)) * env(0.15, 25) * 0.35
b = 0
while b * beat < secs:
    add(kick * 0.9, b * beat)
    add(hat, b * beat + beat / 2)
    if b % 2 == 1: add(clap, b * beat)
    b += 1
# chord progression, plucky saw pads
progs = [[57, 53, 48, 55], [50, 57, 53, 55], [52, 48, 55, 50]]
prog = progs[seed % 3]
def note(m, length, vol, dec):
    f = 440 * 2 ** ((m - 69) / 12)
    x = np.arange(int(SR * length)) / SR
    s = sum(np.sin(2 * np.pi * f * h * x) / h for h in range(1, 7))
    return s * np.exp(-x * dec) * vol
bar = beat * 4; i = 0
while i * bar < secs:
    root = prog[i % 4]
    triad = [root, root + (3 if root in (57, 50, 52) else 4), root + 7]
    for s in range(8):
        for m in triad:
            add(note(m + 12, beat / 2, 0.06, 6), i * bar + s * beat / 2)
    add(note(root - 12, bar, 0.22, 1.5), i * bar)
    i += 1
# fade in/out, normalize
fade = int(SR * 0.4); mix[:fade] *= np.linspace(0, 1, fade); mix[-int(SR * 1.2):] *= np.linspace(1, 0, int(SR * 1.2))
mix = mix / np.max(np.abs(mix)) * 0.8
pcm = (mix * 32767).astype(np.int16)
st = np.repeat(pcm[:, None], 2, axis=1)
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print(out)

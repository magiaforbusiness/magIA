#!/usr/bin/env python3
"""MagIA · música original por estilos (sintetizada con numpy, sin muestras ni material de terceros).
Uso: python3 musica4.py reels/data/<nombre>.json salida.wav
Estilos: noche (lo-fi, 90 bpm), house (128,6 bpm), trailer (120 bpm), trap (150 bpm, medio tiempo), synthwave (112,5 bpm).
Todos los golpes caen en los fotogramas de corte del guion; el pulso (bf fotogramas por tiempo) también es múltiplo exacto de fotograma."""
import sys, json, wave
import numpy as np

G = json.load(open(sys.argv[1], encoding='utf8'))
SR = 48000; FPS = 30; DUR = G['total'] / FPS; N = int(SR * DUR)
STYLE = G['style']; BF = G['bf']; BEAT = BF / FPS; B0 = G['b0']; CTA = G['cta']; G0, G1 = G['groove']
rng = np.random.default_rng({'noche': 3, 'house': 5, 'trailer': 11, 'trap': 7, 'synthwave': 13}[STYLE])
T = lambda f: f / FPS
HITS = {f: i for f, i in G['hits']}; HOOK = G['hookhits']


L = np.zeros(N); R = np.zeros(N)
tt = lambda n: np.arange(n) / SR
def add(sig, t0, gain=1.0, pan=0.0):
    i = int(round(t0 * SR))
    if i >= N or i < 0: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * (1 - max(pan, 0)); R[i:i + len(s)] += s * (1 + min(pan, 0))

def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); m = np.ones_like(f)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1e-9)) ** 4)
    if hi: m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))
def lowpass_sweep(x, f0, f1):
    out = np.zeros_like(x); B = 4096; n = len(x)
    for k in range(0, n, B):
        seg = x[max(0, k - B): k + 2 * B]; fc = f0 + (f1 - f0) * k / n
        y = fft_filter(seg, hi=fc); a = k - max(0, k - B)
        out[k:k + B] = y[a:a + len(out[k:k + B])]
    return out
def reverb_ir(sec, seed=1, damp=3500):
    r = np.random.default_rng(seed); n = int(sec * SR); t = tt(n)
    ir = fft_filter(r.standard_normal(n) * np.exp(-t * (6.9 / sec)), hi=damp)
    ir[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
    return ir / np.sqrt(np.sum(ir ** 2))
def convolve(x, ir):
    n = len(x) + len(ir) - 1; m = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:n]
def with_reverb(x, ir, wet=0.5):
    y = convolve(x, ir); out = np.zeros(len(y)); out[:len(x)] += x * (1 - wet * 0.4); return out + y * wet
env_ad = lambda n, a, d: np.minimum(tt(n) / max(a, 1e-4), 1) * np.exp(-tt(n) / d)
ir_big = reverb_ir(4.5, 2); ir_mid = reverb_ir(1.6, 3, 5000); ir_short = reverb_ir(.6, 5, 6000)

# ---- Sonidos ----
def boom(dur=3.5, f0=95, f1=32, brass=True):
    n = int(dur * SR); tb = tt(n); f = f1 + (f0 - f1) * np.exp(-tb / 0.18)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / (dur * 0.35))
    if brass:
        saw = np.zeros(n)
        for fb in (55, 55.4, 54.6, 82.5, 110.3): saw += 2 * ((tb * fb) % 1) - 1
        x = x + lowpass_sweep(saw / 5, 3500, 250) * np.minimum(tb / 0.05, 1) * np.exp(-tb / (dur * 0.4)) * 0.8
    return x + fft_filter(rng.standard_normal(n), lo=200, hi=6000) * np.exp(-tb / 0.05) * 0.5
def hit(dur=1.2, f0=45, k=90):
    n = int(dur * SR); tb = tt(n); f = f0 + k * np.exp(-tb / 0.05)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / 0.28) + fft_filter(rng.standard_normal(n), lo=150, hi=5000) * np.exp(-tb / 0.04) * 0.7
def kick():
    n = int(0.45 * SR); tb = tt(n); f = 42 + 85 * np.exp(-tb / 0.035)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / 0.17) + fft_filter(rng.standard_normal(n), lo=1500, hi=6000) * np.exp(-tb / 0.006) * 0.25
def tom(f0=85):
    n = int(0.6 * SR); tb = tt(n); f = f0 + 60 * np.exp(-tb / 0.05)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / 0.2) + fft_filter(rng.standard_normal(n), lo=300, hi=2500) * np.exp(-tb / 0.03) * 0.3
def hat(open_=False):
    n = int(0.25 * SR if open_ else 0.06 * SR)
    return fft_filter(rng.standard_normal(n), lo=7000) * env_ad(n, 0.001, 0.09 if open_ else 0.018)
def clap():
    n = int(0.4 * SR); x = fft_filter(rng.standard_normal(n), lo=900, hi=4500)
    e = sum(np.exp(-np.clip(tt(n) - d, 0, None) / 0.03) * (tt(n) >= d) for d in (0, .011, .022)) * 0.4 + np.exp(-tt(n) / 0.09) * 0.6
    return x * e
def bell(f, dur=2.0):
    n = int(dur * SR); tb = tt(n); x = np.zeros(n)
    for r, a, d in [(1, 1, 1.0), (2.01, .5, .7), (3.0, .3, .5), (4.16, .2, .35), (5.4, .1, .25)]:
        x += a * np.sin(2 * np.pi * f * r * tb) * np.exp(-tb / (d * 0.9))
    return x * np.minimum(tb / 0.003, 1)
def bass(f, dur=0.45):
    n = int(dur * SR); tb = tt(n); x = np.sin(2 * np.pi * f * tb) + 0.5 * np.sin(4 * np.pi * f * tb) * np.exp(-tb / 0.2) + 0.25 * (2 * ((tb * f) % 1) - 1)
    return fft_filter(x, hi=500) * np.minimum(tb / 0.004, 1) * np.exp(-tb / (dur * 0.7))
def whoosh(dur, up=True):
    n = int(dur * SR); p = np.linspace(0, 1, n) ** 2
    x = lowpass_sweep(rng.standard_normal(n), 400, 9000) if up else lowpass_sweep(rng.standard_normal(n), 9000, 400)
    return x * (p if up else p[::-1]) * 0.8




# ---------- instrumentos extra ----------
def pad_chord(freqs, dur, lp=1800, att=0.4, det=1.004):
    n = int(dur * SR); tb = tt(n); x = np.zeros(n)
    for f in freqs:
        for d in (1 / det, 1, det): x += 2 * ((tb * f * d) % 1) - 1
    x = fft_filter(x / (len(freqs) * 3), hi=lp)
    return x * np.minimum(tb / att, 1) * np.clip((dur - tb) / 0.4, 0, 1)
def epiano(f, dur=1.6):
    n = int(dur * SR); tb = tt(n); mod = np.sin(2 * np.pi * f * tb) * np.exp(-tb / .35) * 1.2
    x = np.sin(2 * np.pi * f * tb + mod) + .3 * np.sin(2 * np.pi * 2 * f * tb) * np.exp(-tb / .3)
    return x * np.exp(-tb / (dur * .55)) * np.minimum(tb / .004, 1)
def acid(f, dur=.14):
    n = int(dur * SR); tb = tt(n); saw = 2 * ((tb * f) % 1) - 1
    return lowpass_sweep(saw, 3200, 260) * np.exp(-tb / (dur * .9)) * np.minimum(tb / .003, 1)
def pluck(f, dur=.3, lp=3000):
    n = int(dur * SR); tb = tt(n); saw = 2 * ((tb * f) % 1) - 1 + 2 * ((tb * f * 1.004) % 1) - 1
    return lowpass_sweep(saw / 2, lp, 400) * np.exp(-tb / (dur * .5)) * np.minimum(tb / .002, 1)
def sub808(f, dur=.7, glide=1.6):
    n = int(dur * SR); tb = tt(n); fr = f * (1 + (glide - 1) * np.exp(-tb / .05))
    return np.tanh(np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tb / (dur * .55)) * 2.2) * .6
def snare():
    n = int(.3 * SR); tb = tt(n)
    return fft_filter(rng.standard_normal(n), lo=200, hi=7000) * np.exp(-tb / .08) + np.sin(2 * np.pi * 190 * tb) * np.exp(-tb / .07) * .6
def gated_snare():
    n = int(.7 * SR); tb = tt(n)
    x = fft_filter(rng.standard_normal(n), lo=150, hi=9000) * np.exp(-tb / .35) + np.sin(2 * np.pi * 200 * tb) * np.exp(-tb / .1) * .7
    x = convolve(x, ir_big)[:n]; return x * np.clip((.3 - tb) / .02, 0, 1)
def crash(dur=1.8):
    n = int(dur * SR); tb = tt(n); return fft_filter(rng.standard_normal(n), lo=5000) * np.exp(-tb / .6) * np.minimum(tb / .004, 1)
def rim():
    n = int(.08 * SR); tb = tt(n); return np.sin(2 * np.pi * 1700 * tb) * np.exp(-tb / .012) + fft_filter(rng.standard_normal(n), lo=2000) * np.exp(-tb / .01) * .5
def soft_kick():
    n = int(.5 * SR); tb = tt(n); f = 48 + 40 * np.exp(-tb / .04)
    return fft_filter(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / .22), hi=140)
def crackle(dur, dens=40):
    n = int(dur * SR); x = np.zeros(n); idx = rng.integers(0, n, int(dens * dur))
    x[idx] = rng.standard_normal(len(idx)) * rng.random(len(idx)); return fft_filter(x, lo=1500, hi=9000) * .6 + fft_filter(rng.standard_normal(n), lo=2500, hi=7000) * .01

def riser(t0, t1, kind):
    n = int((t1 - t0) * SR)
    if n <= 0: return
    p = np.linspace(0, 1, n)
    if kind == 'soft':
        x = lowpass_sweep(rng.standard_normal(n), 200, 3500) * p ** 2 * .35 + np.sin(2 * np.pi * np.cumsum(220 * 2 ** p) / SR) * p ** 2 * .22
    elif kind == 'house':
        x = lowpass_sweep(rng.standard_normal(n), 300, 12000) * p ** 2 * .7 + np.sin(2 * np.pi * np.cumsum(110 * 2 ** (3 * p)) / SR) * p ** 2.5 * .35
    elif kind == 'trap':
        x = fft_filter(rng.standard_normal(n), lo=2500) * p ** 3 * .8 + np.sin(2 * np.pi * np.cumsum(90 * 2 ** (2 * p)) / SR) * p ** 2 * .3
    elif kind == 'synth':
        saw = 2 * ((np.cumsum(120 * 2 ** (3 * p)) / SR) % 1) - 1
        x = lowpass_sweep(saw, 400, 9000) * p ** 2 * .35 + lowpass_sweep(rng.standard_normal(n), 400, 10000) * p ** 2.2 * .4
    else:
        x = lowpass_sweep(rng.standard_normal(n), 300, 10000) * p ** 2 * .55 + (np.sin(2 * np.pi * np.cumsum(110 * 2 ** (3 * p)) / SR) * p ** 2 * .5 + np.sin(2 * np.pi * np.cumsum(165 * 2 ** (3 * p)) / SR) * p ** 2.5 * .25) * .4
    x[-int(.015 * SR):] *= np.linspace(1, 0, int(.015 * SR)); add(x, t0, 0.75)

def big_hit(t, final=False):
    s = STYLE; g = 1.1 if final else 1.0
    if s == 'noche':
        n = int(4.0 * SR); tb = tt(n); low = np.sin(2 * np.pi * 45 * tb) * np.exp(-tb / 1.1) + .4 * np.sin(2 * np.pi * 90 * tb) * np.exp(-tb / .5)
        add(with_reverb(low, ir_big, .35), t, .85 * g)
        add(convolve(pad_chord([220, 261.63, 329.63, 392, 440], 3.0, lp=2600, att=.05), ir_big)[:int(5 * SR)], t, .3 * g)
        add(convolve(bell(1318.5, 3.0), ir_big)[:int(4 * SR)], t + .02, .25)
    elif s == 'house':
        add(K, t, 1.2 * g); add(sub808(46, 1.2, 2.0), t, .7 * g); add(crash(2.2), t, .5 * g); add(whoosh(.5, up=False), t, .3)
    elif s == 'trap':
        add(sub808(36, 1.8, 3.0), t, 1.0 * g); add(crash(2.0), t, .45 * g); add(with_reverb(snare(), ir_mid, .5), t, .6)
    elif s == 'synthwave':
        add(gated_snare(), t, 1.0 * g); add(sub808(41, 1.4, 2.4), t, .7 * g); add(crash(2.4), t, .4 * g)
    else:
        add(with_reverb(boom(dur=5.0 if final else 3.2, f0=85, f1=30), reverb_ir(5.5, 4) if final else ir_big, .6 if final else .45), t, 1.1 if final else 1.0)
        sh = fft_filter(rng.standard_normal(int(2 * SR)), lo=3000) * env_ad(int(2 * SR), .01, .5); add(convolve(sh, ir_mid)[:int(3 * SR)], t, .25)

def tick(t, i):
    s = STYLE
    if s == 'noche':
        add(convolve(bell(1318.5 if i < .5 else 987.77, 1.6), ir_mid)[:int(2 * SR)], t, .22 * i + .1); add(hit(.7, 48, 50), t, .3 * i)
    elif s == 'house':
        add(with_reverb(hit(.9, 55, 90), ir_short, .3), t, .55 * i + .2); add(whoosh(.3), t - .3, .3 * i); add(hat(True), t, .3)
    elif s == 'trap':
        add(sub808(43.65, .5, 1.8), t, .5 * i + .2); add(rim(), t, .45); add(whoosh(.25), t - .25, .25)
    elif s == 'synthwave':
        add(gated_snare(), t, .5 * i + .1); add(whoosh(.3), t - .3, .3)
    else:
        if i >= .5: add(with_reverb(hit(1.4), ir_mid, .45), t, .85)
        else: add(hat(True), t, .4); add(hit(.5, 90, 160), t, .35)
        add(whoosh(.3), t - .3, .3)

K = kick()
# ---------- ambiente / cama ----------
t = tt(N)
def pad_bed(chords, bar):
    k = 0; tc = 0.0
    while tc < DUR:
        add(pad_chord(chords[k % len(chords)], bar + .5, lp=1500 if STYLE == 'noche' else 2200, att=.5), tc, .16 if STYLE != 'noche' else .22); tc += bar; k += 1

if STYLE == 'noche':
    CH = [[220, 261.63, 329.63, 392], [174.61, 220, 261.63, 329.63], [261.63, 329.63, 392, 493.88], [196, 246.94, 293.66, 329.63]]
    ROOT = [55.0, 43.65, 65.41, 49.0]; BAR = 4 * BEAT
    add(crackle(DUR), 0, .5)
    tk = 0.0
    while tk < T(B0):          # reloj: tic-tac de la noche
        add(rim(), tk, .12 if int(tk * 2) % 2 == 0 else .07); tk += .5
    add(pad_chord([110, 130.81, 164.81], T(B0) + .3, lp=900, att=1.5), 0, .35)
    tc, k = T(G0), 0
    while tc < T(G1) - .1:
        ch = CH[k % 4]
        for j, f in enumerate(ch): add(epiano(f), tc + j * .035, .12 + .02 * (j % 2), pan=(j - 1.5) / 6)
        add(bass(ROOT[k % 4], 1.0), tc, .5); add(bass(ROOT[k % 4], .5), tc + 2.5 * BEAT, .35)
        for b in range(4):
            tb_ = tc + b * BEAT
            if b in (0, 2): add(soft_kick(), tb_, .7)
            if b in (1, 3): add(with_reverb(snare(), ir_short, .35), tb_, .3)
            for j in range(2): add(hat(), tb_ + j * BEAT / 2 + (.09 * BEAT if j else 0), .1 + .06 * rng.random())
        if k % 2 == 1: add(convolve(bell([659.25, 783.99, 987.77, 880][(k // 2) % 4], 2.0), ir_mid)[:int(2.4 * SR)], tc + 2 * BEAT, .12)
        tc += BAR; k += 1
    add(pad_chord(CH[0], DUR - T(CTA), lp=2200, att=.2), T(CTA), .22)
    riser_kind = 'soft'
elif STYLE == 'house':
    ACH = [[220, 261.63, 329.63, 392], [174.61, 220, 261.63, 329.63]]
    BP = [None, 55, None, 55, None, 65.41, None, 55, None, 55, None, 82.41, None, 73.42, 65.41, 55]
    add(fft_filter(rng.standard_normal(N), lo=200, hi=900), 0, .01)
    tc, beat = T(G0), 0
    while tc < T(G1) - .12:
        add(K, tc, 1.0); add(hat(True), tc + BEAT / 2, .3); add(hat(), tc + BEAT / 4, .13); add(hat(), tc + 3 * BEAT / 4, .13)
        if beat % 2 == 1: add(with_reverb(clap(), ir_short, .3), tc, .55)
        for j in range(4):
            f0 = BP[(beat * 4 + j) % 16]
            if f0: add(acid(f0), tc + j * BEAT / 4, .42 if j % 2 else .3)
        if beat % 4 in (1, 3):
            for f in ACH[(beat // 4) % 2]: add(convolve(pluck(f * 2, .22, 3500), ir_short)[:int(.9 * SR)], tc + BEAT / 2, .045, pan=((f % 7) - 3) / 8)
        tc += BEAT; beat += 1
    pad_bed(ACH, 4 * BEAT)
    riser_kind = 'house'
elif STYLE == 'trap':
    STEP = BEAT / 4; BAR = 16 * STEP; BASS = [43.65, 43.65, 51.91, 38.89]; BELL = [698.46, 830.61, 1046.5, 622.25]
    tc, k = T(G0), 0
    while tc < T(G1) - .12:
        for s_ in (0, 6, 10): add(K, tc + s_ * STEP, .7)
        add(with_reverb(clap(), ir_short, .35), tc + 8 * STEP, .75)
        for s_ in range(16):
            roll = s_ >= 14
            add(hat(), tc + s_ * STEP, .1 + .08 * ((s_ % 4) == 2))
            if roll: add(hat(), tc + s_ * STEP + STEP / 2, .09)
        for s_ in (0, 6, 10): add(sub808(BASS[(k + (s_ == 10)) % 4], .6), tc + s_ * STEP, .55)
        for s_, f in zip((0, 3, 7, 12), (BELL[k % 4], BELL[(k + 1) % 4], BELL[(k + 2) % 4], BELL[(k + 3) % 4])):
            add(convolve(bell(f, 1.6), ir_mid)[:int(2 * SR)], tc + s_ * STEP, .09, pan=((s_ * 3) % 5 - 2) / 6)
        tc += BAR; k += 1
    add(pad_chord([87.31, 103.83, 130.81], DUR, lp=700, att=1.5), 0, .3)
    riser_kind = 'trap'
elif STYLE == 'synthwave':
    PCH = [[220, 261.63, 329.63], [174.61, 220, 261.63], [261.63, 329.63, 392], [196, 246.94, 293.66]]; ROOT = [55.0, 43.65, 65.41, 49.0]
    ARP = [440, 523.25, 659.25, 523.25]
    pad_bed(PCH, 4 * BEAT)
    tc, beat = T(G0), 0
    while tc < T(G1) - .12:
        bar = beat // 4; r = ROOT[bar % 4]
        add(K, tc, .85)
        if beat % 2 == 1: add(gated_snare(), tc, .5)
        add(hat(), tc + BEAT / 2, .22)
        for j in range(2): add(pluck(r * (2 if (beat + j) % 4 == 2 else 1), .24, 700), tc + j * BEAT / 2, .38)
        for j in range(4): add(pluck(ARP[(j + bar) % 4] * (2 if (beat + j) % 2 else 1), .12, 3500), tc + j * BEAT / 4, .07, pan=(j - 1.5) / 5)
        tc += BEAT; beat += 1
    riser_kind = 'synth'
else:  # trailer
    drift = 1 + 0.003 * np.sin(2 * np.pi * 0.11 * t); drone = np.zeros(N)
    for f, a in [(41.2, 1.0), (55.0, .6), (82.4, .35), (123.5, .2)]:
        ph = 2 * np.pi * np.cumsum(f * drift) / SR; drone += a * np.sin(ph + 0.4 * np.sin(2 * np.pi * 0.07 * t)) + .3 * a * np.sin(2 * ph * 1.002)
    drone = drone * .5 + fft_filter(rng.standard_normal(N), lo=120, hi=600) * 0.05
    add(drone * np.interp(t, [0, T(B0), T(B0) + 1, T(CTA) - .2, T(CTA), T(CTA) + .5, DUR], [.45, .8, .5, .55, 1.0, .8, .5]), 0, 0.45)
    K2 = kick(); bass_pat = [55.0, 55.0, 65.41, 55.0, 49.0, 55.0, 73.42, 65.41]
    ARPT = [440.0, 523.25, 659.25, 783.99, 987.77, 659.25, 523.25, 783.99]; tc, beat = T(G0), 0
    while tc < T(G1) - 0.12:
        g = 0.85 + 0.15 * min(1, (tc - T(G0)) / 6)
        add(K2, tc, .95 * g); add(bass(bass_pat[beat % 8]), tc + .25, .55 * g)
        add(hat(), tc + .25, .34); add(hat(), tc + .125, .2); add(hat(), tc + .375, .2)
        if beat % 2 == 1: add(with_reverb(clap(), ir_short, .3), tc, .55)
        for j in range(4):
            ta = tc + j * .125; i = beat * 4 + j
            if j % 2 == 0 or tc < T(G0) + 4: add(convolve(bell(ARPT[i % 8] * (2 if (i // 8) % 2 else 1)), ir_short)[:int(1.6 * SR)], ta, .12, pan=((i * 37) % 11 - 5) / 12)
        tc += .5; beat += 1
    riser_kind = 'trailer'

# ---------- gancho, subidas, golpes ----------
for i, f in enumerate(HOOK):
    if STYLE == 'noche': add(convolve(bell(987.77 if i % 2 else 880, 1.6), ir_mid)[:int(2 * SR)], T(f), .25)
    elif STYLE == 'trap': add(sub808(43.65 * (1 + i * .12), .5), T(f), .6); add(rim(), T(f), .4)
    elif STYLE == 'house': add(with_reverb(hit(.8, 60 + i * 10, 100), ir_short, .3), T(f), .6); add(hat(True), T(f), .3)
    else: add(with_reverb(tom(70 + i * 14), ir_short, .35), T(f), .9); add(hit(), T(f), .5)
riser(0 if STYLE != 'noche' else T(HOOK[-1]), T(B0), riser_kind)
for i in range(8):    # redoble antes del primer golpe grande
    tr = T(B0) - .55 + i * .065
    if tr > T(HOOK[-1]) + .1 and STYLE != 'noche': add(clap(), tr, .16 + .03 * i)
big_hit(T(B0))
for f, i in HITS.items():
    if f in HOOK or f in (0, B0, CTA): continue
    tick(T(f), i)
# subida hacia el cierre
a0 = max(T(B0) + 1.0, T(CTA) - 2.0)
riser(a0, T(CTA) - .1, riser_kind)
big_hit(T(CTA), final=True)
for i, f in enumerate([440, 659.25, 880, 1318.5]): add(convolve(bell(f, 4.0), reverb_ir(4.0, 9))[:int(5 * SR)], T(CTA) + .05 + i * .12, .15, pan=(i - 1.5) / 4)
# pausa justo antes del golpe final y fundidos
pause = .08 if STYLE == 'noche' else .12
gate = np.ones(N); a, b = int((T(CTA) - pause) * SR), int(T(CTA) * SR)
gate[a:b] = np.concatenate([np.linspace(1, 0, int(.02 * SR)), np.zeros(b - a - int(.02 * SR))]); L *= gate; R *= gate
fi, fo = int(0.15 * SR), int(1.5 * SR)
for ch in (L, R):
    ch[:fi] *= np.linspace(0.3, 1, fi); ch[-fo:] *= np.linspace(1, 0, fo) ** 1.5
st = np.stack([L, R], 1); st = np.tanh(st / np.max(np.abs(st)) * 1.4 * .9) / np.tanh(.9); st = st / np.max(np.abs(st)) * .9
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('ok', STYLE, sys.argv[2], '%.1f s' % DUR)

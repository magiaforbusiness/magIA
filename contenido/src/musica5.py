#!/usr/bin/env python3
"""MagIA · música cálida original (guitarra, piano, marimba, percusión suave), sintetizada con numpy.
Sin muestras ni material de terceros.  Uso: python3 musica5.py reels/data/<nombre>.json salida.wav
Estilos: calida-noche (piano, 90 bpm), calida-folk (guitarra, 120), calida-uke (ukelele, 128,6),
calida-marimba (marimba, 150), calida-indie (guitarra + piano, 112,5).
Los acentos caen en los fotogramas de corte del guion; el pulso (bf fotogramas por tiempo) es múltiplo exacto de fotograma."""
import sys, json, wave
import numpy as np

G = json.load(open(sys.argv[1], encoding='utf8'))
SR = 48000; FPS = 30; DUR = G['total'] / FPS; N = int(SR * DUR)
STYLE = G['style']; BF = G['bf']; BEAT = BF / FPS; B0 = G['b0']; CTA = G['cta']; G0, G1 = G['groove']
rng = np.random.default_rng({'calida-noche': 3, 'calida-folk': 5, 'calida-uke': 7, 'calida-marimba': 9, 'calida-indie': 13}[STYLE])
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




mf = lambda m: 440.0 * 2 ** ((m - 69) / 12)

# ---------- instrumentos ----------
def ks(f, dur, decay=.996, bright=.5):
    """Cuerda pulsada (Karplus-Strong), vectorizada por bloques."""
    n = int(dur * SR); P = max(2, int(SR / f)); z = np.zeros(n + P + 2)
    init = rng.uniform(-1, 1, P); init = np.convolve(init, np.ones(3) / 3, 'same'); z[1:P + 1] = init
    k = P + 1
    while k < n + P + 1:
        m = min(P, n + P + 1 - k); z[k:k + m] = decay * (bright * z[k - P:k - P + m] + (1 - bright) * z[k - P - 1:k - P - 1 + m]); k += m
    y = z[P + 1:P + 1 + n]; y = y / (np.max(np.abs(y)) + 1e-9)
    return y * np.minimum(tt(n) / .002, 1) * np.clip((dur - tt(n)) / .05, 0, 1)
def guitar(f, dur=1.4): return fft_filter(ks(f, dur, .9975, .5), hi=5000) * .5
def strum(midis, t, gain=.3, up=False, spread=.011, dur=1.2, pan=0.0):
    ms = list(reversed(midis)) if up else list(midis)
    for i, m in enumerate(ms): add(guitar(mf(m), dur), t + i * spread, gain * (1 - .06 * i), pan=pan)
def muted(midis, t, gain=.2):
    for i, m in enumerate(midis): add(fft_filter(ks(mf(m), .12, .95, .4), hi=3500) * .6, t + i * .006, gain)
def piano(f, dur=2.0):
    n = int(dur * SR); tb = tt(n); x = np.zeros(n)
    for h in range(1, 7): x += np.sin(2 * np.pi * f * h * tb * (1 + .0004 * h * h)) * np.exp(-tb / (dur * .42 / h ** .6)) / h ** 1.25
    x += fft_filter(rng.standard_normal(n), lo=300, hi=2500) * np.exp(-tb / .012) * .12
    return x * np.minimum(tb / .003, 1) * .55
def marimba(f, dur=.5):
    n = int(dur * SR); tb = tt(n); x = np.sin(2 * np.pi * f * tb) * np.exp(-tb / .16) + .35 * np.sin(2 * np.pi * f * 4 * tb) * np.exp(-tb / .04)
    return x * np.minimum(tb / .002, 1)
def glock(f, dur=1.8):
    n = int(dur * SR); tb = tt(n); x = np.sin(2 * np.pi * f * tb) * np.exp(-tb / .7) + .3 * np.sin(2 * np.pi * f * 2.76 * tb) * np.exp(-tb / .25) + .15 * np.sin(2 * np.pi * f * 5.4 * tb) * np.exp(-tb / .1)
    return x * np.minimum(tb / .002, 1)
def upright(f, dur=.5):
    return fft_filter(ks(f, dur, .985, .3), hi=600) * 1.4
def shaker(vel=1.0):
    n = int(.09 * SR); return fft_filter(rng.standard_normal(n), lo=5500, hi=12000) * env_ad(n, .012, .03) * vel
def tamb():
    n = int(.22 * SR); tb = tt(n); return fft_filter(rng.standard_normal(n), lo=6500) * np.exp(-tb / .06) * (.6 + .4 * np.sin(2 * np.pi * 38 * tb) ** 2)
def felt_kick():
    n = int(.4 * SR); tb = tt(n); f = 52 + 55 * np.exp(-tb / .03)
    return fft_filter(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / .13), hi=260)
def handclap(): return with_reverb(clap(), ir_short, .3)
def swell(t0, t1, gain=.35):
    n = int((t1 - t0) * SR)
    if n <= 0: return
    p = np.linspace(0, 1, n); x = lowpass_sweep(rng.standard_normal(n), 800, 9000) * p ** 2.2; x[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR)); add(x, t0, gain)
def cymbal(t, gain=.3, dur=2.4):
    n = int(dur * SR); tb = tt(n); add(fft_filter(rng.standard_normal(n), lo=4500, hi=14000) * np.exp(-tb / .8) * np.minimum(tb / .004, 1), t, gain)

# acordes (MIDI): [bajo, ..., voces]
C=[48,55,60,64,67]; Am=[45,52,57,60,64]; F=[41,53,57,60,65]; Gc=[43,55,59,62,67]; D=[50,57,62,66]; Em=[40,52,55,59,64]
PROG={'calida-noche':[C,Am,F,Gc],'calida-folk':[Gc,D,Em,C],'calida-uke':[C,Gc,Am,F],'calida-marimba':[C,Am,F,Gc],'calida-indie':[Am,F,C,Gc]}[STYLE]
PENT=[72,74,76,79,81,84]       # escala pentatónica mayor para acentos
bar = 4 * BEAT

# ---------- cama armónica y ritmo ----------
def piano_bed(t0, t1, gain, arp=True):
    tc = t0
    while tc < t1 - .05:
        k = int((tc - t0) // bar) % 4; ch = PROG[k]
        for b in range(4):
            for j, m in enumerate([ch[1], ch[3], ch[2] + 12, ch[3]] if arp else [ch[1]]):
                tn = tc + b * BEAT + j * BEAT / 4
                if tn < t1: add(piano(mf(m + (12 if j % 2 else 0)), 1.4), tn, gain * (.9 if j else 1.1), pan=(j - 1.5) / 8)
        add(piano(mf(ch[0]), 2.5), tc, gain * 1.2)
        tc += bar
t = tt(N)
if STYLE == 'calida-noche':
    piano_bed(0, DUR - .2, .10)
    tc, beat = T(G0), 0
    while tc < T(G1) - .1:
        k = int((tc - T(G0)) // bar) % 4; ch = PROG[k]
        if beat % 4 == 0: add(felt_kick(), tc, .55); add(upright(mf(ch[0]), .9), tc, .45)
        if beat % 4 == 2: add(felt_kick(), tc + BEAT / 2, .4)
        if beat % 2 == 1: add(handclap(), tc, .22)
        add(shaker(.5), tc, .22); add(shaker(.3), tc + BEAT / 2, .18)
        if beat % 4 == 0: strum(ch[1:], tc, .13, dur=1.6)
        tc += BEAT; beat += 1
elif STYLE == 'calida-folk':
    tc, beat = T(G0), 0
    piano_bed(0, T(G0) + .01, .09, arp=False)
    while tc < T(G1) - .1:
        k = int((tc - T(G0)) // bar) % 4; ch = PROG[k]
        if beat % 2 == 0: add(felt_kick(), tc, .6); add(upright(mf(ch[0]), .5), tc, .5)
        else: add(handclap(), tc, .5)
        strum(ch[1:], tc, .24, dur=.9)
        strum(ch[1:], tc + BEAT / 2, .15, up=True, dur=.6)
        add(tamb(), tc + BEAT / 2, .12); add(shaker(.5), tc + BEAT / 4, .12); add(shaker(.5), tc + 3 * BEAT / 4, .12)
        tc += BEAT; beat += 1
elif STYLE == 'calida-uke':
    tc, beat = T(G0), 0
    piano_bed(0, T(G0) + .01, .09, arp=False)
    while tc < T(G1) - .1:
        k = int((tc - T(G0)) // bar) % 4; ch = PROG[k]
        add(felt_kick(), tc, .5 if beat % 2 == 0 else .3)
        if beat % 2 == 1: add(handclap(), tc, .5)
        strum(ch[2:], tc, .2, dur=.5, spread=.008)
        muted(ch[2:], tc + BEAT / 2, .16)
        add(upright(mf(ch[0] + (7 if beat % 4 == 3 else 0)), .35), tc + BEAT / 2, .4)
        add(shaker(.6), tc + BEAT / 4, .14); add(shaker(.6), tc + 3 * BEAT / 4, .14)
        if beat % 4 in (1, 2): add(convolve(marimba(mf(PENT[(beat * 3) % 6]), .5), ir_short)[:int(.9 * SR)], tc + BEAT / 2, .12, pan=((beat % 3) - 1) / 4)
        tc += BEAT; beat += 1
elif STYLE == 'calida-marimba':
    tc, beat = T(G0), 0
    piano_bed(0, T(G0) + .01, .08, arp=False)
    while tc < T(G1) - .1:
        k = int((tc - T(G0)) // bar) % 4; ch = PROG[k]
        if beat % 2 == 1: add(handclap(), tc, .5)
        if beat % 4 == 0: add(felt_kick(), tc, .45)
        add(upright(mf(ch[0]), .25), tc, .4); add(upright(mf(ch[0] + 7), .2), tc + BEAT / 2, .28)
        for j, m in enumerate([ch[2], ch[3], ch[4] if len(ch) > 4 else ch[3] + 12, ch[3]]):
            add(marimba(mf(m + 12), .45), tc + j * BEAT / 4, .16 if j % 2 == 0 else .1, pan=(j - 1.5) / 6)
        add(shaker(.6), tc + BEAT / 2, .15)
        tc += BEAT; beat += 1
else:   # calida-indie
    tc, beat = T(G0), 0
    piano_bed(0, T(G0) + .01, .09, arp=False)
    while tc < T(G1) - .1:
        k = int((tc - T(G0)) // bar) % 4; ch = PROG[k]
        add(felt_kick(), tc, .5)
        if beat % 2 == 1: add(handclap(), tc, .45)
        for j, m in enumerate([ch[1], ch[2], ch[3], ch[2]]):
            add(guitar(mf(m + 12), .5), tc + j * BEAT / 4, .2 if j % 2 == 0 else .13, pan=(j - 1.5) / 8)
        if beat % 4 in (1, 3):
            for m in ch[2:]: add(piano(mf(m + 12), .6), tc + BEAT / 2, .08)
        add(upright(mf(ch[0]), .45), tc, .42); add(tamb(), tc + BEAT / 2, .13); add(shaker(.5), tc + BEAT / 4, .1)
        tc += BEAT; beat += 1

# ---------- gancho, acentos y cierre ----------
for i, f in enumerate(HOOK):          # notas que suben, una por frase del gancho
    add(convolve(marimba(mf(PENT[min(5, i + 1)] - 12), .6), ir_short)[:int(1.2 * SR)], T(f), .38)
    add(felt_kick(), T(f), .5)
swell(max(0.0, T(B0) - 1.6), T(B0), .3)
def lift(t, final=False):
    ch = PROG[0]
    strum(ch[1:], t, .42 if final else .34, dur=2.2 if final else 1.6)
    add(felt_kick(), t, .8); cymbal(t, .22 if final else .16, 2.4 if final else 1.6)
    for i, m in enumerate([PENT[0], PENT[2], PENT[3], PENT[5]] if final else [PENT[0], PENT[3]]):
        add(convolve(glock(mf(m), 2.2), ir_mid)[:int(2.8 * SR)], t + .02 + i * .09, .16)
    add(piano(mf(ch[0]), 3.0), t, .45)
lift(T(B0))
for f, i in HITS.items():
    if f in HOOK or f in (0, B0, CTA): continue
    add(convolve(glock(mf(PENT[(f // 7) % 6]), 1.4), ir_short)[:int(1.8 * SR)], T(f), .12 + .12 * i)
    if i >= .5: add(felt_kick(), T(f), .5); add(handclap(), T(f), .3)
swell(max(T(B0) + .5, T(CTA) - 1.6), T(CTA) - .1, .28)
lift(T(CTA), final=True)
for i, m in enumerate([72, 76, 79, 84, 88]): add(convolve(glock(mf(m), 3.0), reverb_ir(3.0, 9))[:int(3.6 * SR)], T(CTA) + .3 + i * .22, .12)
# cola suave tras el cierre
if T(CTA) + 1.2 < DUR - .6:
    tc = T(CTA) + 1.0; k = 0
    while tc < DUR - .3:
        ch = PROG[k % 4]; add(piano(mf(ch[2]), 1.8), tc, .16); add(piano(mf(ch[3]), 1.8), tc + .02, .12); tc += BEAT * 2; k += 1
# pausa mínima antes del golpe final y fundidos
pause = .07
gate = np.ones(N); a, b = int((T(CTA) - pause) * SR), int(T(CTA) * SR)
gate[a:b] = np.concatenate([np.linspace(1, .15, int(.02 * SR)), np.full(b - a - int(.02 * SR), .15)]); L *= gate; R *= gate
fi, fo = int(0.15 * SR), int(1.5 * SR)
for ch in (L, R):
    ch[:fi] *= np.linspace(0.3, 1, fi); ch[-fo:] *= np.linspace(1, 0, fo) ** 1.5
st = np.stack([L, R], 1); st = np.tanh(st / np.max(np.abs(st)) * 1.3 * .9) / np.tanh(.9); st = st / np.max(np.abs(st)) * .9
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())
print('ok', STYLE, sys.argv[2], '%.1f s' % DUR)

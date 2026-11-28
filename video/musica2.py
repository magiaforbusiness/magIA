#!/usr/bin/env python3
"""MagIA · reel dinámico — música original de tráiler/electrónica (120 bpm), sintetizada con numpy.
Sin muestras ni material de terceros. Uso: python3 musica2.py salida.wav
Los golpes caen en fotogramas (30 fps) y coinciden con los cortes de reel2.html."""
import sys, wave
import numpy as np

SR = 48000; FPS = 30; DUR = 21.0; N = int(SR * DUR)
rng = np.random.default_rng(11)
BEAT = 0.5                                     # 120 bpm = 15 fotogramas por pulso

# ---- Línea de tiempo (fotogramas) — igual que reel2.html ----
HOOK = [0, 15, 30, 45]; HOOK_BIG = 60; F_LOGO = 90
SV = [120, 180, 240, 300]; SV_TICK = [150, 210, 270, 330]; F_STEPS = [360, 405, 450]; F_CLOSE = 495
T = lambda f: f / FPS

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

# ---- Dron ----
t = tt(N); drift = 1 + 0.003 * np.sin(2 * np.pi * 0.11 * t); drone = np.zeros(N)
for f, a in [(41.2, 1.0), (55.0, .6), (82.4, .35), (123.5, .2)]:
    ph = 2 * np.pi * np.cumsum(f * drift) / SR; drone += a * np.sin(ph + 0.4 * np.sin(2 * np.pi * 0.07 * t)) + .3 * a * np.sin(2 * ph * 1.002)
drone = drone * .5 + fft_filter(rng.standard_normal(N), lo=120, hi=600) * 0.05
env = np.interp(t, [0, 3, 4, 16.3, 16.5, 17, 21], [.45, .8, .5, .55, 1.0, .8, .5])
add(drone * env, 0, 0.45)

# ---- Gancho (0-3 s): toms que suben + riser hasta el BRAAAM del logo ----
for i, f in enumerate(HOOK):
    add(with_reverb(tom(70 + i * 14), ir_short, .35), T(f), 0.9)
    add(hit(), T(f), 0.5)
add(with_reverb(boom(dur=2.2, f0=80, f1=34, brass=False), ir_mid, .4), T(HOOK_BIG), 0.95)   # «SOLO?»
n = int((T(F_LOGO) - 0) * SR); p = np.linspace(0, 1, n)
ris = lowpass_sweep(rng.standard_normal(n), 300, 10000) * p ** 2
fr = 110 * 2 ** (3 * p); tone = np.sin(2 * np.pi * np.cumsum(fr) / SR) * p ** 2 * .5 + np.sin(2 * np.pi * np.cumsum(fr * 1.5) / SR) * p ** 2.5 * .25
ris = (ris * .55 + tone * .4); ris[-int(.015 * SR):] *= np.linspace(1, 0, int(.015 * SR)); add(ris, 0, 0.75)
# redoble de caja acelerando en el último segundo del gancho
for i in range(8):
    tr = T(HOOK_BIG) + 0.45 + i * 0.075 + (0.003 * i)
    if tr < T(F_LOGO): add(clap(), tr, 0.18 + 0.03 * i)
add(with_reverb(boom(dur=3.2), ir_big, .45), T(F_LOGO), 1.0)                                # BRAAAM logo
sh = fft_filter(rng.standard_normal(int(2 * SR)), lo=3000) * env_ad(int(2 * SR), .01, .5); add(convolve(sh, ir_mid)[:int(3 * SR)], T(F_LOGO), .25)

# ---- Ritmo (4.0 s -> 16.5 s): bombo a negras, hats a corcheas, palmas, bajo y arpegio ----
t0, t1 = T(120), T(F_CLOSE)
K = kick(); beat = 0; tcur = t0
bass_pat = [55.0, 55.0, 65.41, 55.0, 49.0, 55.0, 73.42, 65.41]
ARP = [440.0, 523.25, 659.25, 783.99, 987.77, 659.25, 523.25, 783.99]
while tcur < t1 - 0.05:
    g = 0.85 + 0.15 * min(1, (tcur - t0) / 8)
    add(K, tcur, 0.95 * g)
    add(bass(bass_pat[beat % 8]), tcur + 0.25, 0.55 * g)
    add(hat(), tcur + 0.25, 0.34)
    add(hat(), tcur + 0.125, 0.2); add(hat(), tcur + 0.375, 0.2)
    if beat % 2 == 1: add(with_reverb(clap(), ir_short, .3), tcur, 0.55)
    if tcur >= T(360): add(hat(), tcur + 0.0625, 0.14); add(hat(), tcur + 0.3125, 0.14)   # sube la densidad en los pasos
    for j in range(4):    # arpegio a semicorcheas
        ta = tcur + j * 0.125; i = beat * 4 + j
        if tcur < T(360) or j % 2 == 0:
            add(convolve(bell(ARP[i % 8] * (2 if (i // 8) % 2 else 1)), ir_short)[:int(1.6 * SR)], ta, 0.13 if tcur < T(360) else 0.10, pan=((i * 37) % 11 - 5) / 12)
    tcur += BEAT; beat += 1

# ---- Cortes de escena: golpe + cola en cada servicio y paso; ticks en las apariciones de la frase ----
for f in SV + F_STEPS:
    add(with_reverb(hit(1.4), ir_mid, .45), T(f), 0.85)
    add(whoosh(0.35, up=True), T(f) - 0.35, 0.35)
for f in SV_TICK:
    add(hat(True), T(f), 0.4); add(hit(0.5, 90, 160), T(f), 0.35)
# pasos: subida hacia el cierre
n = int((T(F_CLOSE) - 0.12 - T(450)) * SR); p = np.linspace(0, 1, n)
ris2 = lowpass_sweep(rng.standard_normal(n), 500, 11000) * p ** 2.2 * .6 + np.sin(2 * np.pi * np.cumsum(220 * 2 ** (2 * p)) / SR) * p ** 2.5 * .3
add(ris2, T(450), .7)
for i in range(10):
    tr = T(450) + 0.9 + i * 0.1
    if tr < T(F_CLOSE) - 0.12: add(clap(), tr, 0.16 + 0.025 * i)

# ---- Cierre: golpe final con reverb larga y campanas ----
add(with_reverb(boom(dur=5.0, f0=85, f1=30), reverb_ir(5.5, 4), .6), T(F_CLOSE), 1.1)
sh2 = fft_filter(rng.standard_normal(int(3 * SR)), lo=2500) * env_ad(int(3 * SR), .01, .9); add(convolve(sh2, ir_big)[:int(4 * SR)], T(F_CLOSE), .2)
for i, f in enumerate([440, 659.25, 880, 1318.5]):
    add(convolve(bell(f, 4.0), reverb_ir(4.0, 9))[:int(5 * SR)], T(F_CLOSE) + 0.05 + i * 0.12, 0.17, pan=(i - 1.5) / 4)
for i in range(10):     # cola suave de campanas
    f = ARP[(i * 3) % 8]; add(convolve(bell(f, 2.5), ir_big)[:int(3 * SR)], T(F_CLOSE) + 0.9 + i * 0.4, 0.07 * (1 - i / 14), pan=((i * 5) % 7 - 3) / 8)

# ---- Pausa de 0.12 s justo antes del golpe final (efecto tráiler) ----
gate = np.ones(N); a, b = int((T(F_CLOSE) - 0.12) * SR), int(T(F_CLOSE) * SR)
gate[a:b] = np.concatenate([np.linspace(1, 0, int(.02 * SR)), np.zeros(b - a - int(.02 * SR))]); L *= gate; R *= gate
# ---- Fundidos y limitación suave ----
fi, fo = int(0.15 * SR), int(1.5 * SR)
for ch in (L, R):
    ch[:fi] *= np.linspace(0.3, 1, fi); ch[-fo:] *= np.linspace(1, 0, fo) ** 1.5
st = np.stack([L, R], 1); st = np.tanh(st / np.max(np.abs(st)) * 1.4 * .9) / np.tanh(.9); st = st / np.max(np.abs(st)) * .9
pcm = (st * 32767).astype('<i2')
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', sys.argv[1])

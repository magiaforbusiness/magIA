#!/usr/bin/env python3
"""MagIA - música original de tráiler, sintetizada con numpy (sin muestras externas).
Uso: python3 musica.py salida.wav   (genera la mezcla cruda; la normalización a -14 LUFS se hace con ffmpeg)
Los instantes de golpe están en fotogramas (30 fps) para sincronizar con el vídeo al fotograma."""
import sys, wave
import numpy as np

SR = 48000
FPS = 30
DUR = 30.0
N = int(SR * DUR)
rng = np.random.default_rng(7)

# ---- Línea de tiempo (fotogramas) -------------------------------------------------
F_REVEAL = 105                      # 3.5 s  logo revelado -> BRAAAM
CUTS = [135, 270, 368, 465, 563, 660, 700, 740, 780]   # 4.5 manifiesto, 9 servicios..., 26 cierre
F_END_HIT = 780                     # 26.0 s golpe final (precedido de 0.5 s de silencio)
t_of = lambda f: f / FPS

L = np.zeros(N); R = np.zeros(N)

def tt(n): return np.arange(n) / SR
def add(sig, t0, gain=1.0, pan=0.0):
    i = int(round(t0 * SR))
    if i >= N: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * (1 - max(pan, 0))
    R[i:i + len(s)] += s * (1 + min(pan, 0))

def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo: m *= 1 / (1 + (lo / np.maximum(f, 1e-9)) ** 4)     # paso alto suave
    if hi: m *= 1 / (1 + (f / hi) ** 4)                       # paso bajo suave
    return np.fft.irfft(X * m, len(x))

def lowpass_sweep(x, f0, f1):
    """Paso bajo con barrido por bloques (aprox. de filtro variable)."""
    out = np.zeros_like(x); B = 4096; n = len(x)
    for k in range(0, n, B):
        seg = x[max(0, k - B): k + 2 * B]
        fc = f0 + (f1 - f0) * k / n
        y = fft_filter(seg, hi=fc)
        a = k - max(0, k - B)
        out[k:k + B] = y[a:a + len(out[k:k + B])]
    return out

def reverb_ir(sec, seed=1, damp=3500):
    r = np.random.default_rng(seed)
    n = int(sec * SR); t = tt(n)
    ir = r.standard_normal(n) * np.exp(-t * (6.9 / sec))   # -60 dB al final
    ir = fft_filter(ir, hi=damp)
    ir[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
    return ir / np.sqrt(np.sum(ir ** 2))

def convolve(x, ir):
    n = len(x) + len(ir) - 1; m = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:n]

def env_ad(n, a, d):
    t = tt(n); e = np.minimum(t / max(a, 1e-4), 1) * np.exp(-t / d); return e

# ---- Capa 1: dron grave toda la pieza ---------------------------------------------
t = tt(N)
drift = 1 + 0.003 * np.sin(2 * np.pi * 0.11 * t)
drone = np.zeros(N)
for f, a in [(41.2, 1.0), (55.0, 0.6), (82.4, 0.35), (123.5, 0.2), (164.8, 0.12)]:
    ph = 2 * np.pi * np.cumsum(f * drift) / SR
    drone += a * np.sin(ph + 0.4 * np.sin(2 * np.pi * 0.07 * t))
    drone += 0.3 * a * np.sin(2 * ph * 1.002)
nz = fft_filter(rng.standard_normal(N), lo=120, hi=600) * 0.05
drone = drone * 0.5 + nz * (0.5 + 0.5 * np.sin(2 * np.pi * 0.09 * t))
swell = np.interp(t, [0, 3.5, 4.5, 22, 25.5, 26, 30], [0.35, 0.8, 0.9, 1.0, 0.9, 0.0, 0.0])
swell[int(25.5 * SR):int(26.0 * SR)] = np.linspace(swell[int(25.5 * SR)], 0, int(0.5 * SR))
add(drone * swell, 0, 0.5)
# el dron vuelve con el golpe final y se apaga
tail = drone[: int(4 * SR)] * np.exp(-tt(int(4 * SR)) / 1.4)
add(tail, t_of(F_END_HIT), 0.45)

# ---- Capa 2: riser 0 -> 3.5 s ------------------------------------------------------
n = int(t_of(F_REVEAL) * SR); tr = tt(n); p = tr / tr[-1]
noise = rng.standard_normal(n)
ris = lowpass_sweep(noise, 300, 9000) * (p ** 2.2)
fr = 110 * (2 ** (3 * p))                          # subida de tono (3 octavas)
tone = np.sin(2 * np.pi * np.cumsum(fr) / SR) * p ** 2 * 0.5
tone += np.sin(2 * np.pi * np.cumsum(fr * 1.5) / SR) * p ** 2.5 * 0.25
ris = ris * 0.55 + tone * 0.4
ris[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
add(ris, 0, 0.8)

# ---- Impactos --------------------------------------------------------------------
def boom(dur=3.5, f0=95, f1=32, brass=True):
    n = int(dur * SR); tb = tt(n)
    f = f1 + (f0 - f1) * np.exp(-tb / 0.18)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / (dur * 0.35))
    x = sub * 1.0
    if brass:   # BRAAAM: dientes de sierra desafinados con filtro que se cierra
        saw = np.zeros(n)
        for fb in (55, 55.4, 54.6, 82.5, 110.3):
            saw += 2 * ((tb * fb) % 1) - 1
        saw = lowpass_sweep(saw / 5, 3500, 250) * np.minimum(tb / 0.05, 1) * np.exp(-tb / (dur * 0.4))
        x = x + saw * 0.8
    click = fft_filter(rng.standard_normal(n), lo=200, hi=6000) * np.exp(-tb / 0.05)
    return x + click * 0.5

def hit(dur=1.6):   # golpe seco de cambio de escena
    n = int(dur * SR); tb = tt(n)
    f = 45 + 90 * np.exp(-tb / 0.05)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / 0.3)
    x += fft_filter(rng.standard_normal(n), lo=150, hi=5000) * np.exp(-tb / 0.04) * 0.7
    return x

ir_big = reverb_ir(4.5, 2); ir_mid = reverb_ir(1.8, 3, 5000)
def with_reverb(x, ir, wet=0.5, tail=None):
    y = convolve(x, ir)
    out = np.zeros(len(y)); out[:len(x)] += x * (1 - wet * 0.4)
    out += y * wet
    return out

b = boom(); add(with_reverb(b, ir_big, 0.45), t_of(F_REVEAL), 1.0)
# destello (shimmer) en el reveal
sh = fft_filter(rng.standard_normal(int(2 * SR)), lo=3000) * env_ad(int(2 * SR), 0.01, 0.5)
add(convolve(sh, ir_mid)[: int(3 * SR)], t_of(F_REVEAL), 0.25)

for f in CUTS[:-1]:                       # cortes: manifiesto, servicios, pasos
    add(with_reverb(hit(), ir_mid, 0.45), t_of(f), 0.8)
    s = fft_filter(rng.standard_normal(int(0.9 * SR)), lo=4000) * env_ad(int(0.9 * SR), 0.005, 0.18)
    add(s, t_of(f), 0.12)

# golpe final con larga reverberación
fin = boom(dur=5.0, f0=85, f1=30)
add(with_reverb(fin, reverb_ir(6.0, 4), 0.6), t_of(F_END_HIT), 1.1)
sh2 = fft_filter(rng.standard_normal(int(3 * SR)), lo=2500) * env_ad(int(3 * SR), 0.01, 0.9)
add(convolve(sh2, ir_big)[: int(4 * SR)], t_of(F_END_HIT), 0.2)

# ---- Pulso: latido + tom, desde la escena 2 (4.5 s), cada vez más rápido ----------
def kick():
    n = int(0.5 * SR); tb = tt(n)
    f = 38 + 70 * np.exp(-tb / 0.04)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / 0.16)
def tom():
    n = int(0.6 * SR); tb = tt(n)
    f = 85 + 60 * np.exp(-tb / 0.05)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tb / 0.2)
    return x + fft_filter(rng.standard_normal(n), lo=300, hi=2500) * np.exp(-tb / 0.03) * 0.3

K, T = kick(), tom()
tcur, k = t_of(135), 0
while tcur < 25.5:
    prog = (tcur - 4.5) / 21.0
    period = 0.75 - 0.33 * prog                  # 80 -> 140 bpm aprox.
    g = 0.5 + 0.5 * prog
    add(K, tcur, 0.9 * g)                         # latido
    add(K, tcur + period * 0.25, 0.45 * g)       # doble latido
    if k % 2 == 1: add(with_reverb(T, ir_mid, 0.35), tcur + period * 0.5, 0.6 * g, pan=0.2)
    if prog > 0.5: add(tom(), tcur + period * 0.75, 0.3 * g, pan=-0.25)
    tcur += period; k += 1

# ---- Campanas / arpegios "mágicos" sobre los servicios (9 s -> 22 s) y apertura ----
def bell(f, dur=2.2):
    n = int(dur * SR); tb = tt(n)
    x = np.zeros(n)
    for r, a, d in [(1, 1, 1.0), (2.01, 0.5, 0.7), (3.0, 0.3, 0.5), (4.16, 0.2, 0.35), (5.4, 0.1, 0.25)]:
        x += a * np.sin(2 * np.pi * f * r * tb) * np.exp(-tb / (d * 0.9))
    return x * np.minimum(tb / 0.003, 1)

scale = [440.0, 523.25, 659.25, 783.99, 987.77, 659.25, 523.25, 783.99]   # La menor add9 etéreo
def arp(t0, t1, step, vol, notes):
    tcur, i = t0, 0
    while tcur < t1:
        f = notes[i % len(notes)] * (2 if (i // len(notes)) % 2 else 1)
        bl = convolve(bell(f), ir_mid)[: int(2.6 * SR)]
        add(bl, tcur, vol * (0.7 + 0.3 * ((i % 4) == 0)), pan=((i * 37) % 11 - 5) / 12)
        tcur += step; i += 1

arp(t_of(135), 9.0, 0.25, 0.10, scale)                      # manifiesto: tenue
arp(9.0, 22.0, 0.1825, 0.16, scale)                         # servicios: arpegio brillante
arp(22.0, 25.5, 0.25, 0.10, [523.25, 659.25, 783.99, 987.77])
# notas largas al cierre
for i, f in enumerate([440, 659.25, 880, 1318.5]):
    add(convolve(bell(f, 4.0), reverb_ir(4.0, 9))[: int(5 * SR)], t_of(F_END_HIT) + 0.05 + i * 0.12, 0.18, pan=(i - 1.5) / 4)

# ---- Mezcla final ------------------------------------------------------------------
# silencio de 0.5 s antes del cierre (25.5-26.0) salvo la cola del dron/reverb que ya se hace nula
gate = np.ones(N)
a, b_ = int(25.5 * SR), int(26.0 * SR)
gate[a:b_] = np.linspace(1, 0, 400)[0] * 0 + np.concatenate([np.linspace(1, 0, int(0.08 * SR)), np.zeros(b_ - a - int(0.08 * SR))])
L *= gate; R *= gate
# re-añadir el golpe final (después del hueco), ya está en L/R desde 26.0 pero la puerta no lo toca (b_ = 26.0)
# fundidos
fi = int(0.4 * SR); fo = int(1.5 * SR)
for ch in (L, R):
    ch[:fi] *= np.linspace(0, 1, fi)
    ch[-fo:] *= np.linspace(1, 0, fo) ** 1.5
# saturación suave anti-picos
sat = lambda x: np.tanh(x * 0.9) / np.tanh(0.9)
st = np.stack([L, R], 1)
st = sat(st / np.max(np.abs(st)) * 1.4)
st = st / np.max(np.abs(st)) * 0.9
pcm = (st * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print("ok", sys.argv[1])

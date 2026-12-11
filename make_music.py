"""Original, copyright-free dark ambient bed (code se bana hua) -> public/music/ambient-original.wav

Am - F - C - G pads + low drone + soft pulse, 96 sec seamless loop.
"""

import wave
from pathlib import Path

import numpy as np

SR = 44100
BPM = 72
BAR = 60 / BPM * 4
CHORDS = [  # semitones from A2 (110 Hz)
    [0, 3, 7, 12],  # Am
    [-4, 0, 3, 8],  # F
    [3, 7, 10, 15],  # C
    [-2, 2, 5, 10],  # G
]
BARS_PER_CHORD = 2
total_bars = len(CHORDS) * BARS_PER_CHORD * 3
dur = total_bars * BAR
t = np.arange(int(dur * SR)) / SR
rng = np.random.default_rng(7)
L = np.zeros_like(t)
R = np.zeros_like(t)


def hz(semi, base=110.0):
    return base * 2 ** (semi / 12)


# pads
seg = BAR * BARS_PER_CHORD
for k in range(int(dur / seg)):
    chord = CHORDS[k % len(CHORDS)]
    a, b = int(k * seg * SR), int((k + 1) * seg * SR)
    tt = t[a:b] - k * seg
    env = np.minimum(1, tt / 2.5) * np.minimum(1, (seg - tt) / 2.5)
    for j, s in enumerate(chord):
        f = hz(s)
        for det, pan in ((-0.6, 0.8), (0.6, 0.2)):
            w = np.sin(2 * np.pi * (f + det) * tt + j) + 0.3 * np.sin(2 * np.pi * 2 * (f + det) * tt)
            L[a:b] += w * env * 0.05 * pan
            R[a:b] += w * env * 0.05 * (1 - pan)

# drone
drone = 0.10 * np.sin(2 * np.pi * 55 * t) + 0.05 * np.sin(2 * np.pi * 82.4 * t)
drone *= 0.75 + 0.25 * np.sin(2 * np.pi * t / 16)
L += drone
R += drone

# soft sub pulse every beat
beat = 60 / BPM
ph = (t % beat) / beat
pulse = np.sin(2 * np.pi * 45 * t) * np.exp(-ph * 9) * 0.12
L += pulse
R += pulse

# airy noise (filtered)
noise = rng.standard_normal(len(t))
k = np.ones(400) / 400
air = np.convolve(noise, k, mode="same") * 0.6 * (0.6 + 0.4 * np.sin(2 * np.pi * t / 24))
L += air
R += np.roll(air, 900)

mix = np.stack([L, R], axis=1)
mix /= np.abs(mix).max() / 0.8
# seamless loop: short crossfade of tail into head
xf = int(1.5 * SR)
ramp = np.linspace(0, 1, xf)[:, None]
mix[:xf] = mix[:xf] * ramp + mix[-xf:] * (1 - ramp)
mix = mix[:-xf]

out = Path("public/music/ambient-original.wav")
out.parent.mkdir(parents=True, exist_ok=True)
with wave.open(str(out), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print(out, round(len(mix) / SR, 1), "sec")

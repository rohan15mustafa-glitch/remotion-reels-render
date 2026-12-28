"""Edit ki raftaar aur darr ka dhancha (research + Scary Pumpkin naap: median shot 2.5s, 12 cut/min, jhatke par 30-60 cut/min;
jump scare = build -> release -> khamoshi -> hit (aawaz usi frame par) -> foran nikal jao)."""
import numpy as np

def scare_seq(hit, build=6., release=1.2, silence=1.2):
    """ek jhatke ke waqt: dict(build_start, release, silence, hit, out)"""
    return dict(build=hit - build - release - silence, release=hit - release - silence, silence=hit - silence, hit=hit, out=hit + .5)

def shot_lengths(lines, median=2.5, tense=()):
    """har line ko zaviye mein todo: lambi line (> 2.6s) ke 2-3 tukre; tense waqfon mein lamba hold"""
    out = []
    for a, b in lines:
        L = b - a; n = max(1, int(round(L / median)))
        if any(x0 <= a <= x1 for x0, x1 in tense): n = 1
        for k in range(n): out.append((a + L * k / n, a + L * (k + 1) / n))
    return out

KINDS = ["WIDE", "OTS", "SOLO", "FACE", "INSERT", "POV", "LOW", "HIGH"]
def vary(kinds, max_run=2):
    """ek hi qisam ka shot 2 se zyada baar lagatar nahi"""
    out = []
    for k in kinds:
        if len(out) >= max_run and all(q == k for q in out[-max_run:]):
            k = next(q for q in KINDS if q != k)
        out.append(k)
    return out

def cut_rate(times, dur):
    return 60 * len(times) / max(1, dur)

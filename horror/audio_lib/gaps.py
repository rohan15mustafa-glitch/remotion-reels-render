"""Khamoshi ke usool (user: khamoshi sahi hai lekin THORI KAM). Purane (ward13): .3/.45/1.0 sec, jhatke se pehle 1.5.
Naye: same bolne wala .2, bolne wala badla .32, scene badla .7, jhatke se pehle 1.0, reveal se pehle .5.
Lafzon ke beech ki lambi chup (TTS ki) .35s se zyada ho to kaat kar .25."""
import numpy as np
SAME, SWITCH, SCENE, PRESCARE, PREREVEAL = .2, .32, .7, 1.0, .5

def gap(prev, cur, scare=False, reveal=False):
    """prev/cur = (scene, speaker)"""
    if scare: return PRESCARE
    if reveal: return PREREVEAL
    if prev is None: return 0.
    if prev[0] != cur[0]: return SCENE
    return SWITCH if prev[1] != cur[1] else SAME

def tighten(x, sr, words, maxgap=.35, keep=.25):
    """words = [(start, dur, text)] sec. Andar ki lambi chup chhoti; naye word waqt wapas do"""
    cuts = []
    for (a, d, _), (b, _, _) in zip(words, words[1:]):
        g = b - (a + d)
        if g > maxgap: cuts.append((a + d + keep / 2, b - keep / 2))
    if not cuts: return x, words
    keepmask = np.ones(len(x), bool)
    for a, b in cuts: keepmask[int(a * sr):int(b * sr)] = False
    shift = lambda t: t - sum(min(max(0, t - a), b - a) for a, b in cuts)
    nw = [(shift(a), d, w) for a, d, w in words]
    y = x[keepmask]
    return y, nw

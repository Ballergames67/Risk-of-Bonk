# f60.py: Kopf der neuen Kino-Reels. Zeiten in Sekunden; Film wird ueber die Spielzeit angesprochen: K(R, t0, t1, 'bm_a', s0, s1)
import sys, os, json, bisect
H6 = os.path.dirname(os.path.abspath(__file__)); N51 = H6 + '/../n51'; sys.path[:0] = [N51 + '/musik', N51, H6]
import schnitt; schnitt.FILM = H6 + '/film/'
import reel as _r; _r.OUT = H6 + '/out/'
from reel import *
import klang as X, numpy as np, cv2, math
from beat import *
SPEC = json.load(open(H6 + '/spec.json')); _Z = {}; GED = json.load(open(H6 + '/gedreht.json')) if os.path.exists(H6 + '/gedreht.json') else {}   # GED: Fenster, die beim Dreh galten
def zeiten(n):
    if n not in _Z:
        s, k = n.rsplit('_', 1); q = SPEC[s + '_']; a, b = q['kl'][k]; w = GED.get(s + '_', {}).get(k); (a, b) = (max(a, w[0]), min(b, w[1])) if w else (a, b); t = 0.; L = []; e = max(v[1] for v in q['kl'].values())
        while t < e:
            f = 1
            for x, v in q['tempo']:
                if t >= x: f = v
            if a <= t < b: L.append(t)
            t += .033333 * f
        _Z[n] = L
    return _Z[n]
def bn(n, s): return max(0, min(anzahl(n) - 1, bisect.bisect_left(zeiten(n), s)))
def K(R, t0, t1, n, s0, s1, mitte=None, u=None, ud=.16, st=None, z=None, **o):
    """Einstellung n von Spielzeit s0 bis s1; mitte = [(Anteil der Reelzeit, Spielzeit)] fuer Tempowechsel"""
    d = t1 - t0; P = [(0, bn(n, s0))] + [(a * d, bn(n, s)) for a, s in mitte or []] + [(d, bn(n, s1))]
    R.clip(t0, t1, n, P, z=[(0, z[0]), (d, z[1])] if z else 1., **o)
    if u: R.ueber(t0, u, ud, .9)
    if st: R.stoss(t0, st, .3).punch(t0, .05)
    return R
def szene(dauer, seed=1, t60=3.0, ziel='kino', lu=-13.0, **k): return Stueck(60, dauer, seed, t60=t60, ziel=ziel, lu=lu, **k)   # 1 Schlag = 1 Sekunde

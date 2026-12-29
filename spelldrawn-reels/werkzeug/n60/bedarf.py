# bedarf.py: welche Spielzeiten jede Kamera wirklich braucht (aus allen Reels) -> bedarf.json {szene:{kamera:[a,b]}}; gedreht wird nur das
import sys, os, json, glob, importlib.util, types
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import f60; B = {}
def K(R, t0, t1, n, s0, s1, mitte=None, **o): s, k = n.rsplit('_', 1); L = [s0, s1] + [q for _, q in mitte or []]; w = B.setdefault(s + '_', {}).setdefault(k, [9e9, 0]); w[0] = min([w[0]] + L); w[1] = max([w[1]] + L); return R
f60.K = K
for p in sorted(glob.glob(H + '/reels/k*.py')):
    sp = importlib.util.spec_from_file_location('r', p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    try: m.reel()
    except Exception as e: print(os.path.basename(p), type(e).__name__, e)
B = {s: {k: [round(max(0, a - .08), 3), round(b + .1, 3)] for k, (a, b) in v.items()} for s, v in B.items()}
json.dump(B, open(H + '/bedarf.json', 'w')); G = json.load(open(H + '/gedreht.json')) if os.path.exists(H + '/gedreht.json') else {}
def zahl(s, w):
    q = f60.SPEC[s]; c = 0
    for k, (a, b) in q['kl'].items():
        if w is not None:
            if k not in w: continue
            a, b = max(a, w[k][0]), min(b, w[k][1])
        t = 0
        while t < b: f = [v for x, v in q['tempo'] if t >= x][-1]; c += a <= t < b; t += .033333 * f
    return c
print(' '.join(f"{s}{zahl(s, None)}>{zahl(s, B[s])}" for s in f60.SPEC if s in B))

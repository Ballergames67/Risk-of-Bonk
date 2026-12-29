# k12 Mal es nach: eine leuchtende Spirale fuehrt den Finger, exakt am letzten Punkt kommt der Drachenatem in die Kamera
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 9.6; f = 'inter-tight-900'; Z0, Z1 = 1.3, 5.3
a_ = np.linspace(0, 2 * TAU, 260); r_ = np.linspace(20, 330, 260); PX = W / 2 + r_ * np.cos(a_ - TAU / 4); PY = 900 + r_ * np.sin(a_ - TAU / 4); PKT = np.stack([PX, PY], 1)
BO = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(PKT, axis=0).T))]); BO /= BO[-1]
def weg(u): return np.array([np.interp(u, BO, PKT[:, 0]), np.interp(u, BO, PKT[:, 1])])
def stueck():
    S = szene(D, 1212, 2.4, ziel='modern', lu=-13); k = S.K; S.spur('pad', -19, h=.4, lo=140).spur('lin', -15, h=.35, e=.3).spur('sub', -16).spur('fx', -14, h=.3).spur('gr', -12, h=.25).spur('hat', -26).spur('kick', -15)
    S.setz('pad', 0, k.pad(['a2', 'e3', 'b3', 'c4'], Z1, 900, .3), .7); S.setz('sub', 0, k.sub('a1', Z1 - .1), .5)
    L = ['a3', 'c4', 'e4', 'b3', 'e4', 'a4', 'c4', 'g4', 'b4', 'e4', 'a4', 'c5', 'g4', 'b4', 'e5', 'a4', 'c5', 'g5', 'b4', 'e5', 'a5', 'c5', 'g5', 'b5']
    for i, n in enumerate(L): t = Z0 + (Z1 - Z0) * i / 24; S.setz('lin', t, k.pluck(n, .22, 700 + 90 * i, 2600 + 130 * i), .5 + .02 * i); (i % 2 == 0) and S.setz('hat', t, k.hat(.03), .4 + .03 * i); (i % 4 == 0) and S.setz('kick', t, k.kick('trap'), .5 + .02 * i)
    S.setz('fx', Z0, k.steig(Z1 - Z0, 160, 9000), .55); S.setz('fx', Z1 - .02, X.rune_fest(880, .8), .8)
    S.setz('gr', Z1 + .22, k.wucht(2.4, 30, 3.0), 1.2); S.setz('fx', Z1 + .2, X.feuer(2.4, .05), 1.6); S.setz('fx', Z1 + .2, k.growl('a1', 1.8, 9, 5, 200, 2600), .9); S.setz('fx', Z1 + .22, X.explosion(2.0), .8); S.setz('sub', Z1 + .22, k.b808('a0', 2.2, 3), 1.2)
    S.setz('pad', 8.0, k.pad(['a2', 'e3', 'b3', 'c4'], 1.3, 900, .2), .7); return S
def reel():
    R = Reel(12, D, look='nacht' if 0 else 'kino', korn=2.2, vig=1.05, glut=.12)
    K(R, 0, Z1 + .1, 'run_a', .15, 3.55); K(R, Z1 + .1, 7.9, 'run_a', 3.55, 5.5, st=40); K(R, 7.9, D, 'run_a', .4, 1.6)
    def rune(im, t):
        if t > Z1 + .3: return im
        sch = EASE['s'](c01((t - .05) / .3)); im = (im * (1 - .28 * sch)).astype(np.uint8); u = c01((t - Z0) / (Z1 - Z0)); g = np.zeros((H // 2, W // 2, 3), np.uint8); P = (PKT / 2 * 8).astype(np.int32); n = max(2, int(np.searchsorted(BO, u)))
        cv2.polylines(g, [P.reshape(-1, 1, 2)], False, (90, 90, 96), 7, cv2.LINE_AA, 3)
        if u > 0: cv2.polylines(g, [P[:n].reshape(-1, 1, 2)], False, (70, 150, 255), 13, cv2.LINE_AA, 3)
        gl = cv2.GaussianBlur(g, (0, 0), 14); k_ = g.copy(); (u > 0) and cv2.polylines(k_, [P[:n].reshape(-1, 1, 2)], False, (225, 244, 255), 5, cv2.LINE_AA, 3); x, y = weg(u) / 2; p = 1 + .18 * math.sin(t * 9)
        if u < 1: cv2.circle(k_, (int(x), int(y)), int(17 * p), (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(k_, (int(x), int(y)), int(31 * p), (150, 200, 255), 3, cv2.LINE_AA)
        a = 1 if t < Z1 else max(0, 1 - (t - Z1) / .3); y_ = cv2.resize(cv2.add(cv2.add(gl, gl), k_), (W, H)); q = 1 + .35 * max(0, t - Z1) / .3
        if q > 1: y_ = cv2.warpAffine(y_, np.float32([[q, 0, W / 2 * (1 - q)], [0, q, 900 * (1 - q)]]), (W, H))
        return cv2.add(im, (y_ * a * sch).astype(np.uint8))
    R.danach(rune); R.blitz(Z1 + .22, .7, .2, (255, 200, 130))
    R.text('put your finger here', .0, Z0 - .05, 400, f=f, g=86, sp=-3, art='cut', aus=.05); R.text('follow the light', Z0, 3.3, 400, f=f, g=86, sp=-3, art='auf', ein=.2, aus=.08); R.text("don't stop", 3.4, Z1 - .1, 400, f=f, g=86, sp=-3, art='auf', ein=.2, aus=.06)
    R.text('you just cast', 6.2, 7.85, 330, f=f, g=92, sp=-3, art='pop', ein=.15, aus=.06); R.text('DRAGON BREATH', 6.35, 7.85, 445, f=f, g=112, sp=-3, art='pop', ein=.15, aus=.06, farb=(255, 206, 130))
    R.ende(8.05, y=900, dunkel=.35, f=f, g=138, sp=-4)
    R.fuer('t', wort={'put your finger here': 'trace this. trust me', 'follow the light': 'keep going', "don't stop": 'almost', 'you just cast': 'congrats, that was', 'DRAGON BREATH': 'dragon breath'}, ende=dict(frage='did it work for you?'))
    R.fuer('y', wort={'put your finger here': 'can you draw this?', 'follow the light': 'follow the dot', "don't stop": 'faster', 'you just cast': None, 'DRAGON BREATH': 'dragon breath!'}, stil=dict(betont=('DRAW', 'DOT', 'DRAGON')), ende=dict(knopf='LIKE IF YOU TRACED IT'))
    R.cover = 4.4; return R
if __name__ == '__main__': los('k12', reel, stueck)

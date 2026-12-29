# k01 Blutmond x Grimmhauer: Horror, lange Blicke, Schnitt auf Herzschlag mit Lidschlag
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.0; f = 'cinzel-800'
C = [0, 1.25, 2.55, 3.75, 5.15, 5.85, 6.75, 7.35, 8.85, D]
def stueck():
    S = szene(D, 101, 3.4); k = S.K; S.spur('sub', -17).spur('dr', -19, h=.3).spur('str', -21, h=.5, lo=120).spur('chor', -17, h=.55, lo=140).spur('bl', -14, h=.35).spur('fx', -15, h=.3).spur('gr', -12, h=.25).spur('hz', -17)
    S.setz('dr', 0, X.leere(4.2, 36.7), .9); S.setz('fx', 0, X.wind(4), .35)
    S.setz('fx', .12, X.grollen(1.4, 62), .9); S.setz('fx', .1, k.growl('d2', 1.0, 3, 3.0, 180, 1300), .5)
    for i, t in enumerate([1.25, 2.0, 2.55, 3.1, 3.45]): S.setz('hz', t, X.herz(), .7 + .07 * i)
    S.setz('str', 1.25, k.streich(['d4', 'd#4', 'a4'], 2.4, a=1.6, r=.1), .8); S.setz('str', 2.55, k.streich(['a5', 'a#5'], 1.2, a=1.0, r=.05), .55)
    S.setz('fx', 2.35, X.rune_zug(.6, 440), .5); S.setz('fx', 2.55, k.steig(1.2, 200, 9000), .8); S.setz('fx', 3.35, k.rueck(.4), .8)
    # Mond geht auf
    S.setz('gr', 3.75, k.wucht(2.6, 32, 3.0), 1); S.setz('bl', 3.75, k.blech(['d2', 'a2', 'd3', 'f3'], 1.3, a=.02, k=3.5, hell=2200, r=.8), 1); S.setz('chor', 3.75, k.chor(['d4', 'f4', 'a4', 'd5'], 1.5, 'a', a=.08, r=.8), 1)
    S.setz('fx', 4.75, k.steig(.4, 600, 10000), .6)
    # Strahlen: jeder Schnitt ein Schlag
    for t, n in ((5.15, 'a#1'), (5.85, 'g1'), (6.75, 'c2'), (7.35, 'd1')): S.setz('gr', t, k.wucht(1.3, 36, 2.6), .85); S.setz('bl', t, k.blech([n[:-1] + str(int(n[-1]) + 1), n[:-1] + str(int(n[-1]) + 2)], .55, a=.01, k=4, hell=2600, r=.2), .9); S.setz('fx', t, X.explosion(1.6), .75); S.setz('fx', t - .09, X.blitz(.3), .6)
    for i in range(14): S.setz('dr', 5.15 + i * .165, k.taiko(38 + i % 3 * 3, .3), .55 + .03 * i)
    for i, t in enumerate(np.arange(5.3, 7.3, .33)): S.setz('fx', t, X.wusch(.22, 500, 7000), .35)
    S.setz('chor', 5.15, k.chor(['a#3', 'd4', 'f4'], 1.4, 'o', a=.05, r=.2), .9); S.setz('chor', 6.55, k.chor(['c4', 'e4', 'g4'], .75, 'a', a=.05, r=.1), 1)
    # Hoehepunkt, Zeitlupe
    S.setz('gr', 7.35, k.wucht(3.0, 30, 3.2), 1.1); S.setz('chor', 7.35, k.chor(['d4', 'f4', 'a4', 'd5', 'f5'], 2.6, 'a', a=.02, r=1.0), 1.15); S.setz('str', 7.35, k.streich(['d3', 'a3', 'd4', 'f4', 'a4'], 2.6, a=.05, r=.8), 1); S.setz('sub', 7.35, k.sub('d1', 2.8), 1)
    S.setz('gr', 8.85, X.stein(1.2), .5); S.setz('gr', 8.85, k.taiko(33, .9), .8); S.setz('fx', 8.85, k.fall(1.2), .4)
    for t in (9.7, 10.45): S.setz('hz', t, X.herz(), .8)
    S.setz('dr', 8.4, X.leere(2.6, 36.7), .6); return S
def lid(R, t, d=.11):   # Lidschlag: zwei schwarze Balken schliessen sich um den Schnitt
    def f_(im, q):
        e = 1 - abs(q - t) / d
        if e <= 0: return im
        h = int(H * .5 * min(1, e * 1.25) ** .8); im = im.copy(); x = np.arange(W); b = (h - (np.abs(x - W / 2) / W) ** 2 * h * .5).astype(int); yy = np.arange(H)[:, None]; m = (yy < b) | (yy >= H - b); im[m] = 0; return im
    R.danach(f_)
def reel():
    R = Reel(1, D, look='kino', korn=3.2, vig=1.0, glut=.10)
    K(R, C[0], C[1], 'bm_a', .28, 1.36); K(R, C[1], C[2], 'bm_b', .98, 2.05); K(R, C[2], C[3], 'bm_c', 1.75, 2.75)
    K(R, C[3], C[4], 'bm_m', 2.36, 3.5, [(.5, 2.95)], st=26); K(R, C[4], C[5], 'bm_c', 2.95, 3.45, st=20); K(R, C[5], C[6], 'bm_d', 3.02, 3.75, st=20); K(R, C[6], C[7], 'bm_e', 3.95, 4.5, st=20)
    K(R, C[7], C[8], 'bm_f', 4.62, 5.75, [(.25, 4.95)], st=30); K(R, C[8], D, 'bm_g', 6.05, 8.1)
    for t in (C[1], C[2]): lid(R, t)
    for t in (C[3], C[7]): R.blitz(t, .55, .16, (255, 60, 40)); R.split(t, 16, .22)
    for t in (C[4], C[5], C[6]): R.blitz(t, .3, .08, (255, 120, 90))
    R.text("don't look at the boar", .0, C[1] - .06, 330, f='inter-tight-800', g=80, sp=-2, art='cut', aus=.05); R.text('watch the moon', C[1] + .1, C[3] - .1, 330, f='inter-tight-800', g=92, sp=-2, art='auf', ein=.3, aus=.06)
    R.text('BLOOD MOON', C[3] + .12, C[4] - .02, 1080, f=f, g=128, sp=2, art='zoom' if 0 else 'auf', ein=.2, aus=.05, farb=(255, 232, 224)); R.text('mythic spell', C[3] + .3, C[4] - .02, 1185, f='inter-tight-600', g=46, sp=2, art='fade', ein=.2, aus=.05, farb=(255, 200, 190))
    R.ende(9.35, y=1050, dunkel=.25, f=f, g=112, sp=1)
    R.fuer('t', wort={"don't look at the boar": 'why is the moon', 'watch the moon': 'turning red??', 'BLOOD MOON': 'oh. blood moon.', 'mythic spell': None}, ende=dict(frage='would you save it for the boss?'))
    R.fuer('y', wort={"don't look at the boar": 'one spell left', 'watch the moon': 'watch the moon', 'mythic spell': None}, stil=dict(betont=('ONE', 'MOON', 'BLOOD')), ende=dict(knopf='SUBSCRIBE FOR THE NEXT SPELL'))
    R.cover = C[3] + .75; return R
if __name__ == '__main__': los('k01', reel, stueck)

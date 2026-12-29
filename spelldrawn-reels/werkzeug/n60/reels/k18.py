# k18 Ein Kampf, kein Schnitt: Kamera laeuft durch, ein einziges Crescendo, Laufzeit als Zaehler
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.4; f = 'archivo-black-400' if 0 else 'inter-tight-900'; b = 60 / 150
def stueck():
    S = szene(D, 1818, 2.6); k = S.K; S.spur('str', -14, h=.3, lo=120).spur('tk', -13, h=.3).spur('bl', -16, h=.4).spur('sub', -17).spur('fx', -16, h=.3).spur('gr', -12, h=.25).spur('hh', -26)
    P = [('d2', ['d4', 'a4', 'd5', 'f5']), ('d2', ['d4', 'a4', 'd5', 'f5']), ('a#1', ['d4', 'a#4', 'd5', 'f5']), ('c2', ['e4', 'g4', 'c5', 'e5']), ('d2', ['d4', 'a4', 'd5', 'a5']), ('a#1', ['f4', 'a#4', 'd5', 'a#5'])]
    n = int(9.4 / (b / 2))
    for i in range(n):
        t = i * b / 2; u = t / 9.4; g, ch = P[min(5, int(u * 6))]; S.setz('str', t, k.streich([ch[[0, 1, 2, 1, 3, 1, 2, 1][i % 8]]], b * .42, kurz=True), .45 + .6 * u)
        if i % 8 in (0, 3, 6): S.setz('tk', t, k.taiko(38, .5), .35 + .75 * u)
        elif u > .35: S.setz('tk', t, k.taiko(47, .25), .15 + .35 * u)
        if u > .5: S.setz('hh', t, k.hat(.03), .8)
    for j, (g, ch) in enumerate(P): S.setz('sub', j * 9.4 / 6, k.sub(g, 9.4 / 6 * .95), .4 + .12 * j); (j >= 2) and S.setz('bl', j * 9.4 / 6, k.blech([g, ch[0], ch[1]], 1.45, a=.2, k=1.6 + .4 * j, hell=1200 + 350 * j), .35 + .13 * j)
    E = [(1.0, 'blitz'), (2.1, 'wind'), (4.6, 'donner'), (6.8, 'met')]
    S.setz('fx', 1.0, X.blitz(.5), 1); S.setz('fx', 1.02, X.donner(1.6), .6); S.setz('fx', 2.1, X.wusch(.7, 150, 5000), 1.2); S.setz('gr', 2.15, k.wucht(1, 40, 2), .7)
    S.setz('fx', 3.3, k.growl('e1', 1.3, 4, 3, 150, 1100), .9); S.setz('fx', 4.6, X.schwert(1800, .6), .8); S.setz('gr', 5.0, X.donner(2.2), .9); S.setz('fx', 6.8, k.steig(1.1, 200, 9000), .9)
    S.setz('gr', 8.05, k.wucht(3, 29, 3.2), 1.3); S.setz('fx', 8.05, X.explosion(3), 1.2); S.setz('bl', 9.4, k.blech(['d2', 'a2', 'd3', 'f3', 'a3'], 1.6, a=.02, k=3.2, hell=2600, r=.8), 1); S.setz('gr', 9.4, k.wucht(2, 31, 2.6), .9); return S
def reel():
    R = Reel(18, D, look='kino', korn=2.6, vig=.95, glut=.10)
    K(R, 0, D, 'et_a', .12, 10.3)
    for t, s_ in ((1.05, 14), (2.2, 18), (5.0, 26), (8.05, 60)): R.stoss(t, s_, .35)
    R.blitz(8.05, .7, .2, (255, 214, 160))
    R.text('one take.', .0, 1.5, 330, f=f, g=112, sp=-4, art='cut', aus=.08); R.text('zero cuts.', 1.6, 3.1, 330, f=f, g=112, sp=-4, art='auf', ein=.2, aus=.08); R.text("don't blink.", 3.2, 4.5, 330, f=f, g=112, sp=-4, art='auf', ein=.2, aus=.1)
    R.ende(9.45, y=1080, dunkel=.3, f=f, g=138, sp=-4)
    R.fuer('t', wort={'one take.': 'boss fight', 'zero cuts.': 'in one single take', "don't blink.": None}, ende=dict(frage='find the cut. you cannot.'))
    R.fuer('y', wort={'one take.': 'find the cut', 'zero cuts.': 'there is none'}, stil=dict(betont=('CUT', 'NONE')), ende=dict(knopf='LIKE IF YOU BLINKED'))
    R.cover = 4.2; return R
if __name__ == '__main__': los('k18', reel, stueck)

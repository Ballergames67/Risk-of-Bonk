# k08 Auge der Goetter x Skarabaeuskoenig: senkrechte Welt, Schnitt springt zwischen Himmel und Boden, Industrial-Techno mit Laserton
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 10.2; f = 'syncopate-700'; b = 60 / 136
C = [0, 1.0, 2.2, 3.45, 4.35, 5.45, 7.0, 8.3, D]
def stueck():
    S = szene(D, 808, 2.4, ziel='modern', lu=-12.8); k = S.K; S.spur('kick', -12).spur('hat', -24).spur('bas', -15, sc=.6).spur('las', -18, h=.3).spur('chor', -17, h=.5, lo=150).spur('fx', -16, h=.3).spur('gr', -13, h=.2).spur('ton', -22, h=.5)
    S.setz('fx', .04, k.growl('f1', .8, 6, 3, 200, 1600), .7); S.setz('gr', 0, k.wucht(1.1, 36, 2.4), .7)
    S.setz('ton', 1.0, k.streich(['f5', 'f#5'], 1.3, a=1.0, r=.05), .8); S.setz('chor', 1.0, k.chor(['f3', 'c4', 'f#4'], 2.4, 'o', a=1.6, r=.05), .9); S.setz('fx', 2.2, k.steig(1.2, 300, 12000), .8); S.setz('gr', 2.2, k.wucht(1.4, 34, 2.2), .6)
    t0 = 3.45; n = int((8.3 - t0) / b)
    S.setz('gr', t0, k.wucht(2.0, 31, 3.0), 1.1); S.setz('fx', t0, X.explosion(1.8), .8)
    d = 8.3 - t0; t_ = T(d); y = np.sin(TAU * 87.3 * t_ + 2.4 * np.sin(TAU * 174.6 * t_) + 1.2 * np.sin(TAU * 11 * t_)); y = st2(sat(y + .5 * np.sin(TAU * 43.65 * t_), 3)); S.setz('las', t0, kante(y, .01, .05), 1)
    for i in range(n + 1):
        t = t0 + i * b
        if t > 8.15: break
        S.setz('kick', t, k.kick('hard' if 0 else 'trap'), 1); S.pump.append(t); S.setz('hat', t + b / 2, k.ohat(.07), 1)
        for h in (.25, .75): S.setz('hat', t + h * b, k.hat(.03), .6)
        for h, nn in ((.25, 'f1'), (.5, 'f1'), (.75, ['f1', 'g#1', 'f1', 'f#1'][i % 4])): S.setz('bas', t + h * b, k.acid(nn, b * .22, 250, 1800, 5), .9)
    for t, ch in ((3.45, ['f4', 'c5', 'f5']), (4.35, ['f4', 'c#5', 'f5']), (5.45, ['g#4', 'd#5', 'g#5']), (7.0, ['f#4', 'c#5', 'f#5']), (8.3, ['f4', 'c5', 'f5', 'g#5'])): S.setz('chor', t, k.chor(ch, .8 if t < 8 else 1.8, 'a', a=.01, r=.4), 1); S.setz('gr', t, k.wucht(1.0, 38, 2.2), .6)
    S.setz('gr', 8.3, k.wucht(2.6, 29, 3.2), 1.2); S.setz('fx', 8.3, X.explosion(2.0), .8); S.setz('gr', 8.9, X.stein(1.2), .7); return S
def reel():
    R = Reel(8, D, look='kino', korn=2.6, vig=1.0, glut=.12)
    K(R, C[0], C[1], 'ha_a', .12, 1.06, st=12); K(R, C[1], C[2], 'ha_b', 1.05, 2.25); K(R, C[2], C[3], 'ha_m', 1.5, 2.65, u='hoch', ud=.2); K(R, C[3], C[4], 'ha_o', 2.1, 3.4, u='runter', ud=.2, st=30); K(R, C[4], C[5], 'ha_d', 2.6, 3.9, st=20); K(R, C[5], C[6], 'ha_e', 4.1, 6.3, u='hoch', ud=.16); K(R, C[6], C[7], 'ha_i', 8.65, 9.7, st=18); K(R, C[7], D, 'ha_h', 8.9, 10.7)
    R.blitz(C[3], .9, .2, (255, 236, 170)); R.blitz(C[7], .6, .2, (255, 236, 190)); R.split(C[3], 20, .25)
    R.text("don't", .0, C[1] + .1, 300, f=f, g=96, sp=0, art='cut', aus=.05); R.text('look up', .0, C[2] - .1, 415, f=f, g=112, sp=0, art='cut', aus=.05); R.text('you looked up.', C[2] + .35, C[3] - .05, 330, f='inter-tight-700', g=76, sp=-1, art='fade', ein=.2, aus=.05)
    R.text('EYE OF', C[5] + .1, C[6] - .1, 290, f=f, g=84, sp=2, art='pop', ein=.15, aus=.08, farb=(255, 232, 160)); R.text('THE GODS', C[5] + .1, C[6] - .1, 395, f=f, g=112, sp=2, art='pop', ein=.15, aus=.08, farb=(255, 232, 160))
    R.ende(8.75, y=1060, dunkel=.3, f=f, g=92, sp=0)
    R.fuer('t', wort={"don't": 'something is', 'look up': 'watching the boss', 'you looked up.': 'we blinked first', 'EYE OF': 'he has 8 seconds', 'THE GODS': None}, ende=dict(frage='who looked up?'))
    R.fuer('y', wort={"don't": 'do not', 'EYE OF': 'eye of', 'THE GODS': 'the gods'}, stil=dict(betont=('NOT', 'UP', 'GODS')), ende=dict(knopf='SUBSCRIBE, IT SEES YOU'))
    R.cover = 3.1; return R
if __name__ == '__main__': los('k08', reel, stueck)

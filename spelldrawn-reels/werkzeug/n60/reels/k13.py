# k13 Vier Freunde, vier goettliche Zauber, gleichzeitig: Ruhe vor dem Sturm, "on three", dann Hybrid-Drop mit Chor
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.4; f = 'archivo-900' if 0 else 'inter-tight-900'; b = 60 / 140; X0 = 3.95
C = [0, 1.05, 3.2, X0, 5.35, 6.95, 8.6, D]
def stueck():
    S = szene(D, 1313, 3.2, ziel='modern', lu=-12.8); k = S.K; S.spur('kick', -12).spur('sn', -14, h=.25).spur('hat', -25).spur('sub', -13, sc=.4).spur('chor', -14, h=.5, lo=140, sc=.3).spur('str', -20, h=.35, sc=.3).spur('fx', -16, h=.35).spur('gr', -11, h=.3).spur('tick', -20, h=.4)
    S.setz('gr', 0, k.wucht(1.3, 33, 2.6), .8); S.setz('fx', .05, k.growl('d1', 1.0, 3, 3.6, 120, 900), .8); S.setz('chor', 1.0, k.chor(['d3', 'a3'], 2.2, 'o', a=1.2, r=.3), .6)
    for i, t in enumerate((1.35, 2.05, 2.75)): S.setz('tick', t, k.glocke(['d5', 'f5', 'a5'][i], .8, 2, 1), 1); S.setz('gr', t, k.taiko(36, .5), .5)
    S.setz('fx', 2.4, k.steig(1.5, 120, 13000), 1); S.setz('fx', 3.3, X.rune_zug(.6, 520), .7); S.setz('fx', 3.35, k.rueck(.6), .9)
    A = [(X0, 'd1', ['d4', 'a4', 'd5', 'f5']), (5.35, 'a#0', ['d4', 'a#4', 'd5', 'f5']), (6.95, 'f1', ['c4', 'a4', 'c5', 'f5']), (8.2, 'c1', ['c4', 'g4', 'c5', 'e5']), (8.6, 'd1', ['d4', 'a4', 'd5', 'f#5'])]
    for i, (t, g, ch) in enumerate(A): l = (A[i + 1][0] if i < 4 else 11) - t; S.setz('sub', t, k.b808(g, l * .95, 3.2), 1); S.setz('chor', t, k.chor(ch, l * .95, 'a', a=.02, r=.3), 1); S.setz('gr', t, k.wucht(1.6, 32, 2.8), .9)
    i = 0; t = X0
    while t < 8.5:
        j = i % 16
        if j in (0, 3, 10): S.setz('kick', t, k.kick('trap'), 1); S.pump.append(t)
        if j == 8: S.setz('sn', t, k.snare('trap'), 1.1); S.setz('sn', t, k.clap('a'), .7)
        S.setz('hat', t, k.hat(.03), .8 if i % 2 == 0 else .4); S.setz('str', t, k.streich([['d5', 'a4', 'f5', 'a4', 'd5', 'a4', 'g5', 'a4'][i % 8]], .09, kurz=True), .8); t += b / 4; i += 1
    S.setz('fx', X0, X.wasser(2.0), 1); S.setz('fx', X0 + .3, X.tor(1.4), .7); S.setz('fx', X0 + .7, X.holz(.6, 80), .9); S.setz('fx', 5.35, X.explosion(1.8), .7); S.setz('fx', 6.95, X.wusch(.7, 150, 4000), 1)
    S.setz('fx', 8.6, X.explosion(3.0), 1); S.setz('gr', 9.4, X.stein(1.5), .8); return S
def reel():
    R = Reel(13, D, look='satt', korn=2.4, vig=.9, glut=.12)
    K(R, C[0], C[1], 'vier_a', .12, 1.15, st=14); K(R, C[1], C[2], 'vier_b', 1.02, 3.0); K(R, C[2], X0, 'vier_c', 3.02, 3.42); K(R, X0, C[4], 'vier_c', 3.42, 4.85, st=46); K(R, C[4], C[5], 'vier_d', 4.85, 6.4, u='zoom', ud=.14); K(R, C[5], C[6], 'vier_e', 6.45, 7.55, st=26); K(R, C[6], D, 'vier_e', 7.55, 9.3, st=40)
    R.blitz(X0, 1.0, .25, (255, 244, 220)); R.split(X0, 26, .4); R.blitz(C[6], .6, .2, (255, 230, 200))
    R.text('1 last boss', .0, C[1] - .04, 330, f=f, g=124, sp=-4, art='cut', aus=.03)
    for i, w in enumerate(('one', 'two', 'three')): t = (1.35, 2.05, 2.75)[i]; R.text(w, t, t + .62, 330, f=f, g=140, sp=-4, art='pop', ein=.1, aus=.06)
    R.text('4 godly spells', X0 + .1, C[4] - .05, 300, f=f, g=112, sp=-4, art='pop', ein=.12, aus=.05); R.text('all at once', C[4] + .05, C[5] - .1, 300, f=f, g=124, sp=-4, art='pop', ein=.12, aus=.05); R.text('0 regrets', C[5] + .05, C[6] - .1, 300, f=f, g=124, sp=-4, art='pop', ein=.12, aus=.05)
    R.ende(9.35, y=1080, dunkel=.35, f=f, g=138, sp=-4)
    R.fuer('t', wort={'1 last boss': 'ok everyone on 3', '4 godly spells': 'all 4 ults at once', 'all at once': 'on ONE boss', '0 regrets': 'was this necessary? yes'}, ende=dict(frage='tag the one who goes on 2'))
    R.fuer('y', wort={'1 last boss': 'what if all four', 'one': 'cast', 'two': 'at', 'three': 'once?', 'all at once': '1 boss', '0 regrets': 'zero regrets'}, stil=dict(betont=('FOUR', 'ALL', '4', 'ZERO')), ende=dict(knopf='SUBSCRIBE, BRING FRIENDS'))
    R.cover = 4.6; return R
if __name__ == '__main__': los('k13', reel, stueck)

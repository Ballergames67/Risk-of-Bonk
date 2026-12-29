# k05 Weltenbaum x Morl: ruhige Naturdoku, ein Kran am wachsenden Stamm, Harfe und Streicher, erst zart, dann riesig
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.4; f = 'fraunces-700'; b = 60 / 88
C = [0, 1.2, 2.6, 5.0, 5.7, 6.6, 8.3, D]
def stueck():
    S = szene(D, 505, 3.8, ziel='kino'); k = S.K; S.spur('hf', -16, h=.45).spur('str', -17, h=.5, lo=100).spur('chor', -18, h=.55, lo=150).spur('sub', -18).spur('fl', -20, h=.5).spur('gr', -14, h=.3).spur('fx', -19, h=.35)
    P = ['d3', 'f#3', 'a3', 'd4', 'e4', 'a4', 'd5', 'f#5']; S.setz('fx', 0, X.schritt(), 1); S.setz('fx', .55, X.schritt(), 1); S.setz('gr', .05, k.growl('d2', .9, 3, 2.2, 120, 700), .45); S.setz('fx', 0, X.wasser(1.4), .25)
    for i, n in enumerate(['a4', 'b4', 'd5']): S.setz('hf', .25 + i * .3, k.saite(n, 1.6, .5), .8)
    T0 = 1.2; seqs = [('d', ['d3', 'a3', 'd4', 'f#4', 'a4', 'd5', 'a4', 'f#4']), ('g', ['g2', 'd3', 'b3', 'd4', 'g4', 'b4', 'g4', 'd4']), ('b', ['b2', 'f#3', 'b3', 'd4', 'f#4', 'b4', 'f#4', 'd4']), ('a', ['a2', 'e3', 'a3', 'c#4', 'e4', 'a4', 'e4', 'c#4']), ('d', ['d3', 'a3', 'd4', 'f#4', 'a4', 'd5', 'f#5', 'a5'])]
    q = b / 4
    for j in range(5):
        g, s_ = seqs[j]
        for i in range(12): t = T0 + (j * 12 + i) * q
        for i in range(12):
            t = T0 + (j * 12 + i) * q
            if t < 9.6: S.setz('hf', t, k.saite(s_[i % 8], 1.4, .55), .5 + .1 * j + (.2 if i % 4 == 0 else 0))
        t = T0 + j * 12 * q; l = 12 * q; S.setz('str', t, k.streich([s_[0], s_[2], s_[3], s_[4]], l * .96, a=.5 if j < 1 else .15, r=.4), .35 + .16 * j); S.setz('sub', t, k.sub(g + '1', l * .95), .4 + .15 * j)
        if j >= 1: S.setz('chor', t, k.chor([s_[3], s_[4], s_[5]], l * .95, 'o' if j < 3 else 'a', a=.3, r=.4), .4 + .18 * j)
    for i, n in enumerate(['a4', 'd5', 'e5', 'f#5', 'e5', 'd5', 'b4', 'd5', 'f#5', 'a5']): S.setz('fl', 2.6 + i * b, k.lead(n, b * .92, fc=2200, w=.5), .8)
    S.setz('gr', 2.6, X.grollen(2.4, 48), .9); S.setz('fx', 2.6, X.holz(.5, 90), .9); [S.setz('fx', 2.75 + i * .21, X.holz(.3, 120 + 25 * (i % 4)), .5) for i in range(10)]
    for t in (5.0, 5.7, 6.0, 6.6): S.setz('gr', t, k.wucht(1.3, 38, 2.0), .7); S.setz('fx', t, X.holz(.45, 100), 1)
    S.setz('gr', 8.3, k.wucht(2.6, 32, 2.4), .9); S.setz('fx', 8.3, X.glanz(1174, 9, 2.2), .8); S.setz('chor', 8.3, k.chor(['d4', 'f#4', 'a4', 'd5', 'f#5'], 2.6, 'a', a=.05, r=.9), 1.2); S.setz('str', 8.3, k.streich(['d3', 'a3', 'd4', 'f#4', 'a4', 'd5'], 2.6, a=.05, r=.9), 1.1); return S
def reel():
    R = Reel(5, D, look='kino', korn=2.2, vig=.8, glut=.05)
    K(R, C[0], C[1], 'wb_a', .12, 1.15); K(R, C[1], C[2], 'wb_b', 1.32, 2.05); K(R, C[2], C[3], 'wb_k', 1.65, 3.55); K(R, C[3], C[4], 'wb_d', 2.7, 3.3, st=18); K(R, C[4], C[5], 'wb_d', 3.35, 4.1, z=(1.12, 1.18), st=16); K(R, C[5], C[6], 'wb_e', 4.3, 6.4); K(R, C[6], D, 'wb_f', 14.3, 15.8)
    R.blitz(C[6], .7, .4, (255, 244, 200))
    R.text('he stepped on a seed', .0, C[1] - .04, 330, f=f, g=84, sp=-1, art='cut', aus=.04, farb=(255, 246, 224)); R.text('wrong seed.', C[1] + .15, C[2] + .2, 330, f=f, g=96, sp=-1, art='fade', ein=.25, aus=.1, farb=(255, 246, 224))
    for i, t in enumerate((3.0, 3.6, 4.2)): R.text(('1 second', '2 seconds', 'done.')[i], t, t + .58, 1100, f=f, g=80, art='fade', ein=.1, aus=.06, farb=(214, 255, 200))
    R.text('World Tree', C[5] + .15, C[6] - .1, 330, f=f, g=128, sp=-2, art='auf', ein=.4, aus=.1, farb=(255, 232, 170)); R.text('divine spell', C[5] + .4, C[6] - .1, 440, f='inter-tight-600', g=46, art='fade', ein=.3, aus=.1, farb=(255, 246, 224))
    R.ende(9.5, y=700, dunkel=.25, f=f, g=132, sp=-2, text='Spelldrawn', farb=(255, 246, 224))
    R.fuer('t', wort={'he stepped on a seed': 'pov: you step on', 'wrong seed.': 'the wrong seed', 'World Tree': 'it grew a whole tree', 'divine spell': None}, ende=dict(frage='tree or boss, who wins?'))
    R.fuer('y', wort={'he stepped on a seed': 'one tiny seed', 'wrong seed.': 'watch it grow', 'divine spell': None}, stil=dict(betont=('SEED', 'GROW', 'TREE')), ende=dict(knopf='LIKE TO WATER IT'))
    R.cover = 7.4; return R
if __name__ == '__main__': los('k05', reel, stueck)

# k15 100 Skarabaeen, ein Magier, ein Wirbelsturm: Big-Band-Swing, der komplett entgleist
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 10.6; f = 'bowlby-one-400' if 0 else 'inter-tight-900'; b = 60 / 176
C = [0, 1.25, 2.6, 4.4, 6.5, 8.3, D]
def stueck():
    S = szene(D, 1515, 1.5, ziel='modern', lu=-13); k = S.K; S.spur('ride', -24, h=.15).spur('kick', -17).spur('sn', -19, h=.2).spur('bass', -14).spur('bl', -13, h=.25).spur('sax', -17, h=.2).spur('fx', -16, h=.3).spur('gr', -13, h=.25)
    W = ['c2', 'd#2', 'f2', 'f#2', 'g2', 'a#2', 'g2', 'f#2', 'f2', 'g#2', 'c3', 'b2', 'a#2', 'g2', 'f2', 'd2']; n = int(8.3 / b)
    for i in range(n):
        t = i * b; S.setz('bass', t, k.saite(W[i % 16], b * 1.1, .35, .994), 1); S.setz('ride', t, k.ride(.2), .8)
        if i % 2: S.setz('ride', t + b * .66, k.ride(.12), .5); S.setz('ride', t, k.hat(.03), 1)
        if i % 4 == 0 and i > 3: S.setz('kick', t, k.kick('trap'), .6)
        if i % 8 in (3, 6): S.setz('sn', t + b * .66, k.snare('trap'), .5)
        if t > 4.4: S.setz('sn', t, k.snare('trap'), .45 + .1 * (i % 2)); S.setz('kick', t, k.kick('trap'), .6)
    def st_(t, no, l=.14, v=1.): S.setz('bl', t, k.blech(no, l, a=.012, k=3.2, hell=3600, r=.06), v)
    A = ['c4', 'd#4', 'g4', 'a#4', 'd5']; B = ['f3', 'a3', 'd#4', 'g4', 'c5']; G = ['g3', 'b3', 'f4', 'a#4', 'd#5']
    st_(.0, A, .3); st_(b * 1.66, A); 
    for i in range(4, n - 2, 8): st_(i * b, A if i % 16 < 8 else B); st_((i + 1.66) * b, B if i % 16 < 8 else G, .22); st_((i + 4.66) * b, G, .12, .8)
    M = [('g4', 0), ('a#4', .66), ('c5', 1), ('d#5', 1.66), ('d5', 2.66), ('c5', 3), ('a#4', 3.66), ('g4', 4.66), ('f#4', 5), ('f4', 5.66), ('d#4', 6), ('c4', 6.66)]
    for r in range(3): [S.setz('sax', (8 * r + 6 + q) * b, k.lead(nn if r < 2 else nn[:-1] + str(int(nn[-1]) + (1 if r == 2 else 0)), b * .6, w=.32, fc=2600, vib=.2), 1) for nn, q in M if (8 * r + 6 + q) * b < 8.1]
    S.setz('fx', 2.9, k.steig(1.4, 200, 7000), .6); S.setz('fx', 3.4, X.wind(5.0), 1.6); S.setz('gr', 4.4, k.wucht(1.4, 36, 2.6), .9); S.setz('fx', 4.4, X.explosion(1.4), .5); S.setz('gr', 6.5, k.wucht(1.2, 38, 2.4), .8)
    for t in (5.0, 5.7, 6.9, 7.5): S.setz('fx', t, X.wusch(.5, 300, 5000), .7)
    st_(8.3, ['c3', 'g3', 'd#4', 'a#4', 'd5', 'f#5'], 1.1, 1.1); S.setz('ride', 8.3, k.crash(1.0), 1.2); S.setz('kick', 8.3, k.kick('trap'), 1)
    for i, nn in enumerate(['g4', 'f#4', 'f4', 'c4']): S.setz('bass', 9.0 + i * .22, k.saite(nn[0] + ('#2' if '#' in nn else '2'), .5, .35), 1)
    return S
def reel():
    R = Reel(15, D, look='warm', korn=2.4, vig=.8, glut=.10)
    K(R, C[0], C[1], 'hun_b', 1.22, 2.55); K(R, C[1], C[2], 'hun_a', .3, 1.36, u='runter', ud=.18); K(R, C[2], C[3], 'hun_c', 2.22, 3.4, u='hoch', ud=.18); K(R, C[3], C[4], 'hun_c', 3.4, 4.38, st=30); K(R, C[4], C[5], 'hun_d', 4.1, 5.45, u='whip', ud=.18, st=22); K(R, C[5], D, 'hun_e', 5.45, 7.3)
    R.text('100 scarabs', .0, C[1] - .05, 330, f=f, g=124, sp=-4, art='cut', aus=.04, farb=(255, 236, 196)); R.text('0 bug spray', C[1] + .05, C[2] - .05, 330, f=f, g=124, sp=-4, art='pop', ein=.12, aus=.04, farb=(255, 236, 196)); R.text('1 mage', C[2] + .05, C[3] - .1, 330, f=f, g=124, sp=-4, art='pop', ein=.12, aus=.04, farb=(255, 236, 196))
    R.text('housekeeping!', C[4] + .15, C[5] - .1, 330, f=f, g=112, sp=-4, art='pop', ein=.12, aus=.06)
    R.ende(8.9, y=1080, dunkel=.3, f=f, g=138, sp=-4)
    R.fuer('t', wort={'100 scarabs': 'them: 100 bugs', '0 bug spray': 'me: 1 spell left', '1 mage': 'ok. tornado.', 'housekeeping!': 'bye bye bye bye bye'}, ende=dict(frage='how many are still flying?'))
    R.fuer('y', wort={'100 scarabs': '100 bugs vs', '0 bug spray': '1 tornado', '1 mage': 'place your bets', 'housekeeping!': 'cleaning day'}, stil=dict(betont=('100', 'TORNADO', 'BETS')), ende=dict(knopf='LIKE FOR LESS BUGS'))
    R.cover = 5.2; return R
if __name__ == '__main__': los('k15', reel, stueck)

# k17 "watch this": Chatblasen, Lo-Fi-Beat, der abbricht, Lawine, dann Lo-Fi weiter, als waere nichts gewesen
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 9.6; f = 'inter-tight-700'; b = 60 / 84
C = [0, 2.75, 3.9, 5.3, 6.5, D]
def stueck():
    S = szene(D, 1717, 1.4, ziel='modern', lu=-13.5); k = S.K; S.spur('ep', -15, h=.3).spur('bas', -15).spur('kick', -14).spur('sn', -18, h=.15).spur('hat', -26).spur('fx', -13, h=.35).spur('gr', -11, h=.25).spur('kn', -34)
    def lofi(t0, t1, v=1.):
        i = 0
        while t0 + i * b / 2 < t1 - .05:
            t = t0 + i * b / 2 + (.04 if i % 2 else 0); j = i % 8
            if j in (0, 5): S.setz('kick', t, k.kick('trap'), .8 * v)
            if j in (2, 6): S.setz('sn', t, k.snare('trap'), .7 * v)
            S.setz('hat', t, k.hat(.03), (.8 if j % 2 == 0 else .5) * v)
            if j in (0, 3): 
                for q, n in enumerate([['f3', 'a3', 'c4', 'e4'], ['e3', 'g3', 'b3', 'd4'], ['d3', 'f3', 'a3', 'c4'], ['c3', 'e3', 'g3', 'b3']][(i // 8) % 4 if t0 < 1 else 3 - (i // 8) % 4]): S.setz('ep', t + .012 * q, k.epiano(n, b * 1.2, .7), .5 * v)
            if j in (0, 3, 5): S.setz('bas', t, k.sub([['f1', 'f1', 'c2'], ['e1', 'e1', 'b1'], ['d1', 'd1', 'a1'], ['c1', 'c1', 'g1']][(i // 8) % 4][(0, 3, 5).index(j)], b * .7), .8 * v)
            i += 1
    lofi(0, 3.55); S.setz('fx', 3.5, k.rueck(.4), .5); S.setz('gr', 3.9, k.wucht(2.0, 31, 2.8), 1.2); S.setz('gr', 3.9, X.grollen(2.6, 44), 1.4)
    for i in range(6): S.setz('fx', 3.9 + i * .26, X.eis(1.0, 40), 1.0 - .08 * i)
    S.setz('fx', 3.9, X.wind(2.8), 1.4); S.setz('fx', 5.3, X.explosion(1.8), .8); S.setz('gr', 5.3, k.wucht(1.4, 34, 2.4), .9)
    lofi(6.95, D - .15, .95); return S
def reel():
    R = Reel(17, D, look='warm', korn=2.2, vig=.7, glut=.08)
    K(R, C[0], C[1], 'law_a', .12, 1.5, z=(1, 1.07)); K(R, C[1], C[2], 'law_b', 1.52, 1.95); K(R, C[2], C[3], 'law_b', 2.05, 2.95, st=46); K(R, C[3], C[4], 'law_c', 2.35, 3.15, st=40); K(R, C[4], D, 'law_d', 3.25, 5.12, z=(1.07, 1.0))
    R.stoss(4.4, 30, .5).stoss(4.8, 24, .5)
    BL = dict(f=f, g=64, sp=-1, art='pop', ein=.12, aus=.04)
    R.text('him: watch this', .0, 1.25, 330, f=f, g=78, sp=-1, art='cut', aus=.02); R.text('me: do NOT', 1.3, C[1] - .05, 330, f=f, g=78, sp=-1, art='pop', ein=.1, aus=.02)
    R.text('him: *does it anyway*', C[1] + .05, C[2] - .05, 330, f=f, g=78, sp=-1, art='cut', aus=.0)
    R.text('him: told you', C[4] + .5, 8.05, 330, f=f, g=78, sp=-1, art='pop', ein=.1, aus=.08)
    R.ende(8.15, y=330, dunkel=.25, f='inter-tight-900', g=130, sp=-4)
    R.fuer('t', wort={'him: watch this': 'that one friend: "watch this"', 'me: do NOT': 'me: please. no.', 'him: *does it anyway*': None, 'him: told you': 'ok it was kinda cool'}, ende=dict(frage='tag that friend'))
    R.fuer('y', wort={'him: watch this': 'he said watch this', 'me: do NOT': 'we said no', 'him: *does it anyway*': 'he did it anyway', 'him: told you': 'worth it'}, stil=dict(betont=('WATCH', 'NO', 'ANYWAY')), ende=dict(knopf='LIKE IF YOU ARE HIM'))
    R.cover = 4.4; return R
if __name__ == '__main__': los('k17', reel, stueck)

# k19 Fuenf Bosse treten aus dem Dunkel: A bis E, jeder mit eigenem Klang seiner Welt. "Which one do you run from?"
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.6; f = 'inter-tight-900'
C = [0, 1.95, 3.9, 5.85, 7.8, 9.9, D]; N = ['EICHBART', 'HRIMGAR', 'MORL', 'KHERET', 'AZGOROTH']; FA = [(206, 246, 150), (170, 220, 255), (255, 206, 140), (255, 224, 120), (255, 120, 84)]
def stueck():
    S = szene(D, 1919, 3.6, ziel='kino', lu=-13); k = S.K; S.spur('gr', -10, h=.35).spur('stim', -13, h=.4).spur('welt', -18, h=.4).spur('ton', -17, h=.45).spur('herz', -17, h=.2).spur('chor', -18, h=.6, lo=140)
    G = [('d1', 3, 2.4, 110, 700), ('f1', 2, 2.6, 130, 900), ('c1', 5, 2.6, 200, 1500), ('d#1', 8, 3.4, 260, 2400), ('a#0', 3, 4.6, 110, 1300)]; W_ = [X.holz(.6, 80), X.frost(1.4), X.stein(1.1), X.wind(1.6), X.feuer(1.8, .1)]
    for i in range(5):
        t = C[i]; h = .5 if i else .5; S.setz('herz', t + .02, k.kick('trap'), .5); S.setz('herz', t + .24, k.kick('trap'), .35); S.setz('welt', t + .1, W_[i], 1); S.setz('gr', t + h, k.wucht(1.7, 36 - i, 2.4 + .25 * i), .8 + .1 * i); S.setz('stim', t + h, k.growl(G[i][0], 1.25, *G[i][1:]), 1); S.setz('ton', t + h, k.blech([G[i][0][:-1] + '2', G[i][0][:-1] + '3'], 1.1, a=.02, k=2.6 + .3 * i, hell=1500 + 250 * i, r=.3), .7 + .08 * i)
        if i > 1: S.setz('chor', t + h, k.chor([G[i][0][:-1] + '4', G[i][0][:-1] + '3'], 1.1, 'o', a=.05, r=.4), .5 + .15 * i)
    S.setz('gr', 9.9, k.wucht(1.8, 30, 2.6), .9); S.setz('ton', 9.9, k.blech(['d2', 'a2', 'd3'], 1.4, a=.03, k=2.4, hell=1500, r=.7), .8); return S
def reel():
    R = Reel(19, D, look='kino', korn=2.8, vig=1.1, glut=.12)
    for i in range(5): K(R, C[i], C[i + 1] if i < 4 else D, f'en{i + 1}_a', .1, 2.05 if i < 4 else 2.27); R.stoss(C[i] + .5, 24 + 5 * i, .45); R.blitz(C[i] + .5, .25, .1, FA[i])
    for i in range(5): R.text('ABCDE'[i], C[i] + .0, C[i + 1] - .02, 270, f=f, g=150, sp=0, art='cut', aus=0, farb=FA[i])
    R.text('which one do you run from?', .0, C[1] - .05, 400, f=f, g=70, sp=-2, art='cut', aus=.04)
    for i in range(1, 5): R.text(N[i], C[i] + .5, C[i + 1] - .02, 400, f='cinzel-900', g=78, sp=3, art='cut', aus=0)
    R.ende(10.0, y=900, dunkel=.55, f=f, g=138, sp=-4)
    R.fuer('t', wort={'which one do you run from?': 'pick one to fight alone'}, ende=dict(frage='A, B, C, D or E?'))
    R.fuer('y', wort={'which one do you run from?': 'only one of them is scared of fire'} if 0 else {'which one do you run from?': 'who is the scariest?'}, stil=dict(betont=('SCARIEST',)), ende=dict(knopf='COMMENT YOUR LETTER'))
    R.cover = 8.9; return R
if __name__ == '__main__': los('k19', reel, stueck)

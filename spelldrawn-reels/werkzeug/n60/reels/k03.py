# k03 Zorn des Urdrachen x Hrodgrim: ein einziger Flug, alle Schnitte reissen in Flugrichtung weiter, Kriegstrommel trifft Drum and Bass
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 10.0; f = 'anton-400'; b = 60 / 172
C = [0, 1.15, 2.25, 3.45, 4.35, 5.45, 6.15, 7.0, 7.9, D]
def stueck():
    S = szene(D, 303, 1.8); k = S.K; S.spur('sub', -15).spur('kick', -13).spur('sn', -16, h=.12).spur('hat', -25).spur('tk', -17, h=.3).spur('bl', -15, h=.3).spur('chor', -20, h=.45, lo=150).spur('fx', -15, h=.25).spur('gr', -12, h=.2)
    S.setz('fx', 0, X.wind(3.2), .5); S.setz('fx', .08, k.growl('a1', 1.0, 3, 3, 140, 900), .7); S.setz('gr', 0, k.wucht(1.4, 33, 2.6), .7); S.setz('fx', .1, X.frost(1.2), .5)
    for i in range(6): S.setz('tk', 1.15 + i * b, k.taiko(38, .4), .5 + .07 * i)
    S.setz('fx', 1.5, X.feuer(1.9, .5), .7); S.setz('fx', 2.2, k.steig(1.2, 120, 9000), .7); S.setz('bl', 2.25, k.blech(['e2', 'b2', 'e3', 'g3'], 1.15, a=.9, k=3, hell=2200, r=.05), .9)
    t0 = 3.45; S.setz('gr', t0, k.wucht(2.0, 31, 3.0), 1.1); S.setz('fx', t0, k.growl('e1', 1.4, 7, 4.5, 160, 2400, 'saw' if 0 else 'sin'), .9); S.setz('fx', t0, X.explosion(2.2), .7)
    n = int((7.9 - t0) / b)
    for i in range(0, n, 8):
        for q, v in ((0, 1), (2.5, .9), (4.75 if 0 else 5.5, .85)):
            if i + q < n: S.setz('kick', t0 + (i + q) * b, k.kick('trap'), v); S.pump.append(t0 + (i + q) * b)
        for q in (1, 3, 5, 7):
            if i + q < n and q in (1, 3, 5, 7): S.setz('sn', t0 + (i + q) * b, k.snare('trap'), .95)
    for i in range(n * 2): S.setz('hat', t0 + i * b / 2, k.hat(.03), .9 if i % 2 else .5)
    for i, (g, h) in enumerate([('e1', 'e2'), ('e1', 'g2'), ('c1', 'c2'), ('d1', 'd2')]):
        a = t0 + i * 3.2 * b if 0 else t0 + i * (7.9 - t0) / 4; l = (7.9 - t0) / 4; S.setz('sub', a, k.reese(g, l * .95, 700), 1); S.setz('bl', a, k.blech([h, h[0] + '3', {'e2': 'g3', 'g2': 'b3', 'c2': 'e3', 'd2': 'f#3'}[h]], l * .8, a=.02, k=3.5, hell=2500, r=.1), 1); S.setz('chor', a, k.chor([{'e2': 'b4', 'g2': 'd5', 'c2': 'c5', 'd2': 'a4'}[h], 'e4'], l * .9, 'a', a=.05, r=.1), .8)
    for t in C[4:8]: S.setz('fx', t - .12, X.fluegel(1, .5), 1); S.setz('fx', t - .06, X.wusch(.3, 250, 5200), .8)
    S.setz('fx', 6.15, X.explosion(2.4), 1); S.setz('fx', 6.2, X.feuer(2.6, .1), .8); S.setz('fx', 6.15, X.eis(1.0, 34), .8); S.setz('gr', 6.15, k.wucht(1.8, 32, 3.0), 1.1)
    S.setz('gr', 7.9, k.wucht(3, 29, 3.2), 1.2); S.setz('bl', 7.9, k.blech(['e2', 'b2', 'e3', 'g3', 'b3'], 1.6, a=.01, k=3.2, hell=2300, r=.9), 1); S.setz('chor', 7.9, k.chor(['e4', 'g4', 'b4', 'e5'], 1.8, 'a', a=.02, r=.6), 1); S.setz('fx', 7.9, X.feuer(2.1, .05), .5); S.setz('gr', 8.7, X.stein(1.2), .7); return S
def reel():
    R = Reel(3, D, look='kino', korn=2.4, vig=.9, glut=.07); w = dict(ud=.17)
    K(R, C[0], C[1], 'dz_a', .15, 1.18, st=12); K(R, C[1], C[2], 'dz_c', 1.03, 1.85); K(R, C[2], C[3], 'dz_c', 1.85, 2.5); K(R, C[3], C[4], 'dz_b', 2.05, 2.6, u='whip', st=26, **w); K(R, C[4], C[5], 'dz_d', 2.15, 2.85, u='whip', **w)
    K(R, C[5], C[6], 'dz_e', 2.35, 2.85, u='whip', **w); K(R, C[6], C[7], 'dz_f', 2.8, 3.3, st=30); K(R, C[7], C[8], 'dz_g', 2.85, 3.85, u='runter', **w); K(R, C[8], D, 'dz_h', 3.95, 5.4)
    R.blitz(C[3], .5, .12, (255, 150, 80)); R.blitz(C[6], .8, .16, (255, 200, 140)); R.split(C[6], 18, .25); R.blitz(C[8], .4, .12, (255, 180, 120))
    R.text('he brought ice.', .0, C[1] - .04, 330, f=f, g=112, art='cut', aus=.04, farb=(205, 232, 255)); R.text('we brought...', C[1] + .05, C[2] + .15, 330, f=f, g=112, art='auf', ein=.25, aus=.04)
    R.text('WRATH OF THE', C[3] + .05, C[4], 1010, f=f, g=104, sp=2, art='cut', aus=.04, farb=(255, 226, 190)); R.text('ELDER DRAGON', C[3] + .05, C[4], 1130, f=f, g=128, sp=2, art='cut', aus=.04, farb=(255, 176, 92))
    R.ende(8.35, y=330, dunkel=.18, f=f, g=150, sp=3, ab=30)
    R.fuer('t', wort={'he brought ice.': 'ice giant vs', 'we brought...': 'one fire spell', 'WRATH OF THE': 'oh.', 'ELDER DRAGON': 'the spell is a DRAGON'}, ende=dict(frage='fair fight or no?'))
    R.fuer('y', wort={'he brought ice.': 'can fire beat', 'we brought...': 'an ice giant?', 'WRATH OF THE': None, 'ELDER DRAGON': 'elder dragon'}, stil=dict(betont=('FIRE', 'DRAGON')), ende=dict(knopf='SUBSCRIBE FOR MORE SPELLS'))
    R.cover = 3.2; return R
if __name__ == '__main__': los('k03', reel, stueck)

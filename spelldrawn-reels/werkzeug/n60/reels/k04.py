# k04 Tor nach Walhall x Hrimgar: Heldenlied, Breitbild-Balken oeffnen sich mit dem Tor, sieben Zaehlkarten
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.6; f = 'cinzel-900'; b = .5
C = [0, 1.0, 2.0, 3.75, 5.0, 6.25, 8.0, 9.25, D]
def stueck():
    S = szene(D, 404, 3.6); k = S.K; S.spur('sub', -16).spur('tk', -12, h=.35).spur('chor', -14, h=.5, lo=130).spur('horn', -15, h=.45).spur('str', -20, h=.35, lo=140).spur('fx', -17, h=.35).spur('gr', -13, h=.25).spur('gl', -22, h=.5)
    S.setz('fx', 0, X.wind(4), .7); S.setz('gr', 0, k.wucht(1.4, 34, 2.4), .7); S.setz('fx', .1, k.growl('g1', .9, 3, 2.6, 130, 800), .5)
    S.setz('horn', 1.0, k.blech(['g2', 'd3'], 1.9, a=.35, k=1.8, hell=1300, r=.3), .7); S.setz('gr', 1.55, X.stein(.9), .6); S.setz('fx', 2.0, X.tor(1.8), 1); S.setz('fx', 2.2, k.steig(1.5, 200, 8000), .5); S.setz('chor', 2.0, k.chor(['g3', 'd4'], 1.8, 'o', a=.9, r=.1), .7)
    A = [('g1', ['g3', 'd4', 'g4', 'a#4'], 3.75), ('d#1', ['g3', 'd#4', 'g4', 'a#4'], 5.0), ('a#1', ['f3', 'd4', 'f4', 'a#4'], 6.25), ('f1', ['a3', 'c4', 'f4', 'a4'], 7.5), ('g1', ['g3', 'b3', 'd4', 'g4', 'b4', 'd5'], 9.25)]
    for g, ch, t in A:
        l = 1.25 if t < 9 else 2.2; l = 1.7 if t == 7.5 else l; S.setz('chor', t, k.chor(ch, l * .95, 'a', a=.04, r=.3), 1); S.setz('sub', t, k.sub(g, l * .95), 1); S.setz('horn', t, k.blech([g[:-1] + '2', g[:-1] + '3', ch[1]], l * .9, a=.03, k=2.8, hell=2100, r=.3), .95); S.setz('gr', t, k.wucht(1.5, 33, 2.8), .9); S.setz('gl', t, X.glanz(1174, 7, 1.5), .5)
    for i, n in enumerate(['d4', 'g4', 'a4', 'a#4', 'a4', 'g4', 'f4', 'g4', 'a#4', 'c5', 'd5']): S.setz('horn', 3.75 + i * .5, k.blech([n], .46, a=.03, k=2.2, hell=2600, r=.1), .8)
    for t0, t1 in ((3.75, 9.2),):
        i = 0; t = t0
        while t < t1: S.setz('tk', t, k.taiko([36, 0, 42, 38, 36, 0, 42, 45][i % 8] or 40, .42), [1, .25, .5, .7, .9, .25, .6, .75][i % 8]); t += .15625 * 2 / 2 * 2 / 2 if 0 else .15625; i += 1
    for i in range(44): S.setz('str', 3.75 + i * .125, k.streich([['g4', 'a#4', 'd5', 'a#4'][i % 4]], .1, kurz=True), .7)
    for i in range(7): S.setz('fx', 3.8 + i * .17, X.wusch(.4, 700, 8000), .7); S.setz('gl', 3.8 + i * .17, k.glocke(['g5', 'a#5', 'c6', 'd6', 'f6', 'g6', 'a#6'][i], .5), .6)
    for t in (5.45, 5.9, 6.3, 6.8, 7.2, 7.6): S.setz('fx', t, X.schwert(1900 + 200 * (int(t * 10) % 4), .6), .7); S.setz('fx', t - .12, X.fluegel(1, .4), .7)
    S.setz('gr', 8.0, X.explosion(2.2), .9); S.setz('gr', 9.6, X.stein(1.3), .7); return S
def reel():
    R = Reel(4, D, look='warm', korn=2.6, vig=.85, glut=.12)
    K(R, C[0], C[1], 'wh_a', .12, 1.08, st=12); K(R, C[1], C[2], 'wh_b', .75, 1.45); K(R, C[2], C[3], 'wh_c', 1.4, 2.6); K(R, C[3], C[4], 'wh_d', 2.35, 3.15, st=26); K(R, C[4], C[5], 'wh_f', 3.1, 4.4, u='zoom', ud=.14); K(R, C[5], C[6], 'wh_e', 3.6, 5.3); K(R, C[6], C[7], 'wh_g', 5.75, 6.9, st=30); K(R, C[7], D, 'wh_h', 6.6, 8.7)
    def balken(im, t):   # Breitbild, das mit dem Tor aufgeht
        e = 1 - EASE['s'](c01((t - 2.3) / 1.35)); h = int(430 * e)
        if h > 0: im = im.copy(); im[:h] = 0; im[H - h:] = 0
        return im
    R.danach(balken); R.blitz(C[3], .8, .2, (255, 226, 150)); R.blitz(C[6], .6, .14, (255, 236, 190)); R.blitz(C[7], .35, .2, (255, 226, 150))
    R.text('WHAT IS BEHIND', .0, C[2] - .05, 560, f=f, g=84, sp=1, art='cut', aus=.1, farb=(255, 238, 206)); R.text('THIS GATE?', .0, C[2] - .05, 660, f=f, g=104, sp=1, art='cut', aus=.1, farb=(255, 214, 128))
    for i in range(7): R.text('I II III IV V VI VII'.split()[i], C[3] + .05 + i * .165, C[3] + .05 + (i + 1) * .165 + (0 if i < 6 else .35), 330, f=f, g=190, art='cut', aus=0, farb=(255, 222, 150))
    R.text('seven valkyries', C[4] + .3, C[5] + .5, 330, f='cinzel-700', g=84, art='fade', ein=.2, aus=.1, farb=(255, 238, 206))
    R.ende(9.7, y=330, dunkel=.35, f=f, g=112, sp=1, farb=(255, 240, 212))
    R.fuer('t', wort={'WHAT IS BEHIND': 'do NOT open', 'THIS GATE?': 'this gate', 'seven valkyries': '7 valkyries. ok.'}, ende=dict(frage='would you open it?'))
    R.fuer('y', wort={'WHAT IS BEHIND': 'one gate', 'THIS GATE?': 'seven surprises', 'seven valkyries': 'seven valkyries'}, stil=dict(betont=('SEVEN', 'GATE')), ende=dict(knopf='SUBSCRIBE, THE GATE IS OPEN'))
    R.cover = 3.4; return R
if __name__ == '__main__': los('k04', reel, stueck)

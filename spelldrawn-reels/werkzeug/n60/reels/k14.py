# k14 Du bist der Boss: eine einzige Einstellung aus seinen Augen, Gedanken als Untertitel, Fagott und Pizzicato, dann vier Zauber ins Gesicht
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.2; f = 'inter-tight-700'
def stueck():
    S = szene(D, 1414, 2.6, ziel='kino', lu=-14); k = S.K; S.spur('fag', -15, h=.35).spur('piz', -18, h=.4).spur('raum', -25, h=.3).spur('fx', -16, h=.35).spur('gr', -12, h=.3).spur('dr', -20, h=.3)
    S.setz('raum', 0, X.wind(D - .3), .7); S.setz('fx', .5, k.growl('d2', 1.1, 2, 2.0, 100, 500), .35)
    b = 60 / 104
    for i in range(int(6.9 / b)):
        t = .1 + i * b; S.setz('fag', t, k.lead(['d2', 'a2', 'f2', 'a2', 'd2', 'g#2', 'c#2', 'a1'][i % 8], b * .42, w=.28, fc=900, vib=0), .9 if i % 2 == 0 else .7)
        if i % 2: S.setz('piz', t, k.pluck(['f4', 'g#4', 'f4', 'e4'][(i // 2) % 4], .18, 700, 2600), .8); S.setz('piz', t + b / 2, k.pluck(['a4', 'b4', 'a4', 'g4'][(i // 2) % 4], .18, 700, 2600), .6)
        if i > 5: S.setz('dr', t, k.rim(), .5)
    for i in range(8): S.setz('fx', 2.05 + i * .33, X.schritt(), .7)
    S.setz('fx', 5.7, X.rune_zug(.9, 440), .7); S.setz('fx', 6.6, X.rune_fest(), .5)
    for i, t in enumerate((7.15, 7.3, 7.45, 7.6, 7.75)): S.setz('fx', t, X.wurf(.5, ['feuer', 'eis', 'feuer', 'eis', 'feuer'][i]), .9)
    S.setz('gr', 8.3, k.wucht(2.6, 30, 3.0), 1.2); S.setz('fx', 8.3, X.explosion(2.4), 1.1); S.setz('fx', 8.35, X.eis(1.2, 40), .7)
    for i, n in enumerate(['d3', 'c#3', 'c3', 'g#2']): S.setz('fag', 9.15 + i * .3, k.lead(n, .27 if i < 3 else .55, w=.3, fc=1000, vib=.6 if i == 3 else 0), 1.0)
    S.setz('gr', 9.1, X.stein(1.4), .9); return S
def reel():
    R = Reel(14, D, look='kino', korn=2.4, vig=1.25, glut=.09)
    K(R, 0, 8.35, 'pov_a', .12, 7.35); K(R, 8.35, 9.0, 'pov_a', 7.35, 7.93, st=60)
    K(R, 9.0, D, 'pov_a', 5.45, 7.0, z=(1.9, 2.0), r=81, oy=.6)   # er liegt am Boden und sieht alles schief
    def lid(im, t):   # Augenlider: am Anfang blinzelt er, am Ende faellt er um
        e = 0.
        if t < .4: e = .5 * (1 - t / .4)
        if 1.35 < t < 1.6: e = max(0, 1 - abs(t - 1.475) / .125)
        if 8.7 < t < 9.0: e = (t - 8.7) / .3
        if 9.0 <= t < 9.6: e = 1
        if 9.6 <= t < 9.95: e = 1 - .86 * (t - 9.6) / .35
        if t >= 9.95: e = .14 + .1 * max(0, (t - 10.6))
        if e > 0: h = int(H / 2 * e); im = im.copy(); im[:h] = 0; im[H - h:] = 0
        return im
    R.danach(lid); R.stoss(8.33, 60, .6)
    T_ = [('day 4,000 of guarding this cave', .25, 1.75), ('oh. visitors.', 1.9, 3.1), ('four of them. cute.', 3.2, 4.5), ('nice hats.', 4.6, 5.5), ('why is the tall one drawing', 5.6, 6.9), ('why are they ALL drawing', 6.95, 8.2)]
    for tx, a, z_ in T_: R.text(tx, a, z_, 1400, f=f, g=66, sp=-1, art='cut', aus=.03)
    R.text('ow.', 9.05, 9.6, 940, f=f, g=80, sp=-1, art='cut', aus=.05)
    R.text('pov: you are the boss', .0, 1.75, 330, f='inter-tight-900', g=92, sp=-3, art='cut', aus=.05)
    R.ende(9.95, y=900, dunkel=.5, f='inter-tight-900', g=130, sp=-4)
    R.fuer('t', wort={'pov: you are the boss': 'pov: boss, last day at work', 'nice hats.': 'wait. nice hats.'}, ende=dict(frage='do you feel bad for him?'))
    R.fuer('y', wort={'pov: you are the boss': 'you are the boss now'}, stil=dict(betont=('BOSS', 'CUTE', 'ALL')), ende=dict(knopf='LIKE, HE HAD A FAMILY'))
    R.cover = 5.0; return R
if __name__ == '__main__': los('k14', reel, stueck)

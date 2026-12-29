# k02 Klingenthron x Eichbart: Schnitt auf Metallschlaege, immer schneller, dann Stille und das Koenigsschwert
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 10.4; f = 'big-shoulders-display-900'; Q = .19
STAK = [4.05 + i * Q for i in range(12)]; ST = STAK[-1] + Q   # 6.33
def stueck():
    S = szene(D, 202, 2.2); k = S.K; S.spur('sub', -17).spur('tk', -13, h=.25).spur('mt', -16, h=.4, lo=300).spur('bl', -15, h=.3).spur('chor', -20, h=.5, lo=150).spur('fx', -16, h=.25).spur('gr', -12, h=.2).spur('str', -20, h=.3, lo=140)
    S.setz('fx', .05, k.growl('c2', 1.0, 4, 3.5, 150, 1100), .8); S.setz('gr', 0, k.wucht(1.4, 34, 2.6), .7); S.setz('fx', 0, X.donner(2.2), .6); S.setz('fx', 0, X.regen(4.5), .25)
    for i in range(8): S.setz('tk', 1.0 + i * .25, k.taiko(36 + (i % 2) * 4, .35), .45 + .05 * i)
    S.setz('fx', 1.35, k.steig(.65, 300, 8000), .6); S.setz('gr', 2.0, k.wucht(1.8, 33, 2.8), .9); S.setz('bl', 2.0, k.blech(['c2', 'g2', 'c3'], 1.2, a=.02, k=3.2, hell=2200, r=.4), 1)
    for i in range(9): S.setz('mt', 2.05 + i * .13, X.schwert(1500 + i * 170, .9), .35 + .05 * i)
    S.setz('chor', 2.0, k.chor(['c4', 'd#4', 'g4'], 2.0, 'a', a=.2, r=.2), .9)
    for i in range(int((ST - 1.0 - 2.0) / Q)): S.setz('str', 3.1 + i * Q, k.streich([['c4', 'd#4', 'g4', 'd#4', 'c4', 'g4', 'g#4', 'g4'][i % 8]], Q * .8, kurz=True), .7 + .03 * i)
    for i, t in enumerate(STAK):
        S.setz('mt', t, X.schwert([2100, 1700, 2500, 1900, 2800, 2300][i % 6], .7), .95); S.setz('tk', t, k.taiko([38, 43, 36, 41][i % 4], .3), .75 + .03 * i); S.setz('tk', t + Q / 2, k.taiko(48, .15), .35); S.setz('fx', t - .05, X.wusch(.16, 900, 9000), .45)
        if i % 4 == 0: S.setz('bl', t, k.blech([['c2', 'g2'], ['g#1', 'd#2'], ['a#1', 'f2']][i // 4], .6, a=.01, k=3.5, hell=2400, r=.1), 1); S.setz('gr', t, k.wucht(.9, 38, 2.4), .7)
    # Stille, dann faellt das Koenigsschwert
    S.setz('mt', ST + .02, X.schwert(3200, 1.6), .5); S.setz('fx', ST + .25, k.steig(.95, 150, 11000), .7); S.setz('fx', 7.0, X.wusch(.55, 200, 7000), .9)
    S.setz('gr', 7.55, k.wucht(3.0, 29, 3.4), 1.25); S.setz('fx', 7.55, X.explosion(2.4), 1); S.setz('mt', 7.55, X.schwert(900, 2.4), 1.1); S.setz('bl', 7.55, k.blech(['c2', 'g2', 'c3', 'd#3', 'g3'], 1.6, a=.01, k=3.5, hell=2600, r=1.1), 1.1); S.setz('chor', 7.55, k.chor(['c4', 'd#4', 'g4', 'c5'], 2.0, 'a', a=.02, r=.8), 1.1); S.setz('sub', 7.55, k.sub('c1', 2.5), 1)
    S.setz('gr', 9.0, X.stein(1.2), .8); S.setz('tk', 9.0, k.taiko(31, .8), 1); return S
def reel():
    R = Reel(2, D, look='kalt', korn=2.6, vig=.95, glut=.10)
    K(R, 0, 1.0, 'kt_a', .18, 1.26, u=None, st=14); K(R, 1.0, 2.0, 'kt_b', 1.05, 1.98); K(R, 2.0, 3.1, 'kt_b', 2.0, 2.72, st=22); K(R, 3.1, 4.05, 'kt_c', 2.35, 3.0)
    P = [('kt_d', 3.05), ('kt_f', 5.35), ('kt_e', 4.25), ('kt_d', 3.6), ('kt_e', 4.6), ('kt_f', 5.15), ('kt_d', 4.1), ('kt_e', 4.95), ('kt_f', 5.55), ('kt_d', 4.55), ('kt_e', 5.25), ('kt_f', 6.0)]
    for i, (t, (n, s)) in enumerate(zip(STAK, P)): K(R, t, t + Q + (0 if i < 11 else 0), n, s, s + .26, st=12 + i, z=(1.0, 1.05), spiegel=False)
    K(R, ST, 7.55, 'kt_h', 7.42, 8.12, [(.45, 7.62)]); K(R, 7.55, 8.35, 'kt_h', 8.13, 8.38, st=44); K(R, 8.35, D, 'kt_i', 8.32, 10.15)
    R.blitz(7.55, 1.0, .2, (255, 235, 230)); R.split(7.55, 26, .35)
    def still(im, t):   # Stille vor dem Einschlag: Farbe zieht sich zurueck
        e = c01((t - ST) / .15) * (1 - c01((t - 7.5) / .05)); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)[..., None]; return (im * (1 - .8 * e) + g * (.8 * e)).astype(np.uint8) if e > 0 else im
    R.danach(still)
    R.text('COUNT', .0, 1.0, 300, f=f, g=190, sp=0, art='cut', aus=.05); R.text('THE SWORDS', .0, 1.0, 450, f=f, g=150, sp=0, art='cut', aus=.05)
    R.text('and one more.', ST + .3, 7.5, 330, f='inter-tight-700', g=78, sp=-1, art='fade', ein=.25, aus=.04)
    R.text('THRONE OF A', 7.62, 8.6, 300, f=f, g=120, sp=2, art='cut', aus=.08); R.text('THOUSAND BLADES', 7.62, 8.6, 415, f=f, g=132, sp=1, art='cut', aus=.08)
    R.ende(8.95, y=1150, dunkel=.3, f=f, g=150, sp=2, ab=34)
    R.fuer('t', wort={'COUNT': 'how many swords', 'THE SWORDS': 'is too many?', 'and one more.': 'wait. one more', 'THRONE OF A': 'throne of a', 'THOUSAND BLADES': 'thousand blades'}, ende=dict(frage='so how many did you count?'))
    R.fuer('y', wort={'COUNT': 'nobody gets', 'THE SWORDS': 'this number right', 'and one more.': 'plus one', 'THRONE OF A': None, 'THOUSAND BLADES': 'thousand blades'}, stil=dict(betont=('NOBODY', 'ONE', 'BLADES')), ende=dict(knopf='COMMENT YOUR NUMBER'))
    R.cover = 2.7; return R
if __name__ == '__main__': los('k02', reel, stueck)

# k20 Jede Seltenheit klingt groesser: ein Beat, sechs Stufen, jede Stufe bringt eine Schicht mehr
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.8; f = 'inter-tight-900'; b = 60 / 120
C = [0, 1.25, 2.5, 3.75, 5.25, 7.75, 10.0, D]   # gewoehnlich, selten, episch, legendaer, mythisch, goettlich, Schluss
FA = [(206, 206, 214), (96, 176, 255), (196, 124, 255), (255, 200, 72), (255, 60, 74), (255, 246, 214)]; NA = ['COMMON', 'RARE', 'EPIC', 'LEGENDARY', 'MYTHIC', 'GODLY']
def stueck():
    S = szene(D, 2020, 2.6, ziel='modern', lu=-13); k = S.K; S.spur('hat', -23, h=.1).spur('kick', -13).spur('sn', -16, h=.2).spur('bas', -13, sc=.35).spur('ple', -18, h=.3, e=.25, sc=.2).spur('bl', -16, h=.35, sc=.2).spur('chor', -15, h=.55, lo=140, sc=.2).spur('fx', -16, h=.3).spur('gr', -12, h=.25)
    n = int(10.0 / (b / 4)); q = b / 4
    for i in range(n):
        t = i * q; l = sum(t >= c - 1e-6 for c in C[:6]); j = i % 16
        if i % 2 == 0: S.setz('hat', t, k.hat(.03), .9)
        if l >= 2 and j in (0, 6, 8, 11 if l > 3 else 8): S.setz('kick', t, k.kick('trap'), 1); S.pump.append(t)
        if l >= 2 and j in (4, 12): S.setz('sn', t, k.snare('trap') if l > 2 else k.rim(), 1)
        if l >= 3 and j in (0, 3, 6, 8, 11, 14): S.setz('bas', t, k.reese(['a1', 'a1', 'c2', 'f1', 'f1', 'g1'][(0, 3, 6, 8, 11, 14).index(j)], q * 2.2, 700 + 250 * l), .9)
        if l >= 4: S.setz('ple', t, k.pluck(['a4', 'e5', 'c5', 'a5', 'g5', 'e5', 'c5', 'b4'][i % 8], .16, 900, 4500), .7)
    for t, no, l in ((5.25, ['a2', 'e3', 'a3', 'c4'], 1.2), (6.5, ['f2', 'c3', 'a3', 'c4'], 1.2), (7.75, ['a2', 'e3', 'a3', 'e4'], 1.1), (8.9, ['f2', 'c3', 'a3', 'f4'], 1.05), (10.0, ['a2', 'e3', 'a3', 'c#4', 'e4'], 1.7)): S.setz('bl', t, k.blech(no, l, a=.02, k=3.2, hell=2600, r=.3), 1)
    for t, no, l in ((7.75, ['e4', 'a4', 'c5', 'e5'], 1.1), (8.9, ['f4', 'a4', 'c5', 'f5'], 1.05), (10.0, ['e4', 'a4', 'c#5', 'e5', 'a5'], 1.7)): S.setz('chor', t, k.chor(no, l, 'a', a=.02, r=.5), 1)
    for i, t in enumerate(C[:6]): S.setz('gr', t, k.wucht(.8 + .35 * i, 46 - 3 * i, 1.6 + .3 * i), .35 + .16 * i); S.setz('fx', t, X.glanz(660 * 2 ** (i / 6), 4 + i, .8 + .2 * i), .5)
    for t, el in ((.25, 'feuer'), (1.5, 'feuer'), (2.75, 'feuer')): S.setz('fx', t, X.wurf(.5, el), .8)
    S.setz('fx', .62, k.steig(.63, 240, 5000), .55); S.setz('fx', 0, X.wind(1.4), .5)   # der erste Takt atmet durch, keine Tonluecke
    S.setz('fx', 4.55, X.explosion(1.6), .9); S.setz('fx', 5.3, X.feuer(2.4, .2), .8); S.setz('fx', 5.9, X.explosion(1.8), .6); S.setz('fx', 7.2, k.steig(.55, 300, 10000), .7); S.setz('fx', 8.2, X.explosion(2.2), .7); S.setz('gr', 10.0, k.wucht(2, 30, 3), 1.1); return S
def reel():
    R = Reel(20, D, look='satt', korn=2.2, vig=.8, glut=.10)
    K(R, C[0], C[1], 'rar_a', .42, 1.48); K(R, C[1], C[2], 'rar_b', 1.6, 2.72); K(R, C[2], C[3], 'rar_c', 2.8, 4.05); K(R, C[3], C[4], 'rar_d', 4.25, 6.1); K(R, C[4], C[5], 'rar_e', 6.45, 9.1, st=26); K(R, C[5], D, 'rar_f', 12.25, 15.1, st=34)
    def rahmen(im, t):   # Rahmen in der Farbe der Stufe, sechs Punkte unten zeigen den Fortschritt
        if t >= C[6]: return im
        i = max(j for j in range(6) if t >= C[j]); c = FA[i][::-1]; e = math.exp(-(t - C[i]) / .25); im = im.copy(); d = int(10 + 22 * e); cv2.rectangle(im, (0, 0), (W - 1, H - 1), c, d * 2)
        for j in range(6): x = W // 2 + int((j - 2.5) * 74); cv2.circle(im, (x, 1330), 17, FA[j][::-1] if j <= i else (60, 60, 66), -1, cv2.LINE_AA)
        return im
    R.danach(rahmen)
    for i in range(6): R.text(NA[i], C[i] + .0, C[i + 1] - .05, 330, f=f, g=[84, 98, 112, 124, 142, 168][i], sp=-3, art='cut' if i == 0 else 'pop', ein=.12, aus=.04, farb=FA[i])
    R.text('every spell rarity', .0, C[1] - .05, 440, f='inter-tight-700', g=58, sp=-1, art='cut', aus=.04); R.blitz(C[4], .4, .15, (255, 120, 110)); R.blitz(C[5], .6, .2, (255, 246, 214))
    R.ende(10.1, y=1080, dunkel=.35, f=f, g=138, sp=-4)
    R.fuer('t', wort={'every spell rarity': 'sound changes with rarity'}, ende=dict(frage='which one are you pulling?'))
    R.fuer('y', wort={'every spell rarity': 'from common to godly'}, stil=dict(betont=('GODLY', 'MYTHIC')), ende=dict(knopf='SUBSCRIBE FOR LUCK'))
    R.cover = 8.6; return R
if __name__ == '__main__': los('k20', reel, stueck)

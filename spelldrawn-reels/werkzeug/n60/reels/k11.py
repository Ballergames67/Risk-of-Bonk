# k11 Groessenvergleich: immer derselbe Platz, immer dasselbe Mass, die Wesen wachsen; Pizzicato wird Schritt fuer Schritt zum vollen Orchester
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
f = 'inter-tight-900'; HO = json.load(open(H6 + '/hoehen.json'))
# Wesen: (Kamera, englischer Name)
W_ = {'polarfuchs': ('gr2_a', 'arctic fox'), 'skarabaeus_klein': ('gr4_a', 'scarab'), 'frostwolf': ('gr2_b', 'frost wolf'), 'rat': ('gr1_a', 'spore rat'), 'wolf': ('gr1_b', 'thorn wolf'), 'mumie': ('gr4_c', 'mummy'), 'kumpel': ('gr3_c', 'crypt knight'), 'frostritter': ('gr2_c', 'frost knight'), 'keiler': ('gr1_d', 'Grimmhauer'), 'brute': ('gr5_c', 'magma brute'), 'grabwaechter': ('gr4_d', 'tomb guard'), 'frostriese': ('gr2_d', 'Hrodgrim'), 'waechter': ('gr3_f', 'Morl'), 'sandgolem': ('gr4_e', 'Khaz-Ur'), 'skarabaeus': ('gr4_f', 'Kheret'), 'koloss': ('gr2_e', 'Hrimgar'), 'orc': ('gr1_e', 'Eichbart'), 'azgor': ('gr5_e', 'Azgoroth')}
AUS = ['skarabaeus_klein', 'polarfuchs', 'frostwolf', 'mumie', 'frostritter', 'brute', 'frostriese', 'waechter', 'koloss', 'orc', 'azgor']
L = sorted([k for k in AUS if k != 'azgor'], key=lambda k: HO[k]) + ['azgor']   # Endboss zuletzt: nicht der groesste, aber er fliegt
n = len(L)
DU = [.95] + [.74] * (n - 2) + [3.5]; C = [0.]
for d in DU: C.append(C[-1] + d)
D = round(C[-1] + .0, 2)
def stueck():
    S = szene(D, 1111, 2.4, ziel='kino', lu=-13); k = S.K; S.spur('piz', -15, h=.35).spur('str', -17, h=.4, lo=110).spur('tuba', -14, h=.3).spur('tk', -13, h=.3).spur('chor', -17, h=.55, lo=150).spur('fx', -17, h=.3).spur('gr', -12, h=.25)
    no = ['d3', 'e3', 'f3', 'g3', 'a3', 'a#3', 'c4', 'c#4', 'd4', 'e4', 'f4']
    for i in range(n):
        t = C[i]; u = i / (n - 1); l = DU[i]
        for q in range(int(round(l / .185)) if i < n - 1 else 0): S.setz('piz', t + q * .185, k.pluck([no[i], no[i][:-1] + '4', no[i], no[i][:-1] + '5' if u > .4 else no[i]][q % 4], .13, 700, 3000), .9 - .3 * u)
        S.setz('tk', t, k.taiko(44 - int(8 * u), .4 + .3 * u), .25 + .85 * u)
        if i > 1: S.setz('tuba', t, k.blech([no[i][:-1] + '1', no[i][:-1] + '2'], l * .9, a=.02, k=1.8 + 1.8 * u, hell=600 + 1800 * u, r=.15), .3 + .8 * u)
        if i > 3: S.setz('str', t, k.streich([no[i], no[i][:-1] + '4', no[i][:-1] + '5'], l * .95, a=.03, r=.2), .3 + .7 * u)
        if i > 6: S.setz('chor', t, k.chor([no[i][:-1] + '4'], l * .95, 'a', a=.03, r=.3), .5 + .5 * u)
        S.setz('gr', t, k.wucht(.6 + 2.0 * u, 46 - 16 * u, 1.4 + 1.8 * u), .15 + 1.0 * u ** 2)
    S.setz('fx', C[n - 1] + .05, k.growl('a#0', 1.8, 4, 4.2, 110, 1200), 1.0); S.setz('fx', C[n - 1], X.feuer(2.4, .1), .8); S.setz('tk', C[n - 1] + 1.35, k.taiko(30, 1.1), 1.0); S.setz('gr', C[n - 1] + 1.35, k.wucht(2.6, 30, 3.0), 1.0); S.setz('fx', C[n - 1] + 1.4, X.wusch(.9, 120, 2400), 1.0); return S
def reel():
    R = Reel(11, D, look='satt', korn=2.0, vig=.6, glut=.08)
    for i, k_ in enumerate(L):
        c, nm = W_[k_]; q = SPEC[c.rsplit('_', 1)[0] + '_']['kl'][c[-1]]; te = C[i + 1] if i < n - 1 else C[i] + 1.35; K(R, C[i], te, c, q[0] + .1, q[1] - .02, z=(1.0, 1.02)); R.punch(C[i], .02 + .06 * i / n)
        if i > 5: R.stoss(C[i], 6 + 5 * (i - 5), .3)
        R.text(f'{HO[k_]:.1f} m', C[i], C[i + 1] - (.02 if i < n - 1 else 2.2), 330, f=f, g=int(110 + 70 * i / n), sp=-4, art='cut', aus=0); R.text(nm, C[i], C[i + 1] - (.02 if i < n - 1 else 2.2), 450, f='inter-tight-700', g=58, sp=-1, art='cut', aus=0)
    R.text('how big is the last boss?', 0, C[1] - .03, 1180, f='inter-tight-800', g=72, sp=-2, art='cut', aus=0)
    X_ = C[n - 1] + 1.35; K(R, X_, D, 'en5_a', .5, 2.15, st=34); R.text('...and he flies', X_ + .02, X_ + .8, 330, f=f, g=120, sp=-4, art='pop', ein=.1, aus=.08)
    R.ende(C[-1] - 1.3, y=1080, dunkel=.4, f=f, g=138, sp=-4)
    R.fuer('t', ende=dict(frage='at which one do you run?')); R.fuer('y', stil=dict(betont=()), ende=dict(knopf='SUBSCRIBE AND GROW'))
    R.cover = C[n - 1] + .7; return R
if __name__ == '__main__': los('k11', reel, stueck)

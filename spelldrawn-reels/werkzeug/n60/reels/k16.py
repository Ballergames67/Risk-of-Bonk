# k16 Eis-ASMR: fast keine Musik, nur Knistern, Atem und der Moment, in dem es zerspringt. Danach noch einmal in Zeitlupe
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 9.8; f = 'bricolage-grotesque-600'
C = [0, 1.7, 4.9, 6.9, D]
def stueck():
    S = szene(D, 1616, 2.2, ziel='kino', lu=-15); k = S.K; S.spur('eis', -11, h=.3).spur('fein', -16, h=.45).spur('luft', -24, h=.3).spur('ton', -23, h=.6).spur('gr', -15, h=.3)
    S.setz('luft', 0, X.wind(4.8), .6); S.setz('fein', .7, X.rune_fest(880, .7), .3)
    for t in (.85, 1.1, 1.35): S.setz('eis', t, X.eis(.7, 22), .7); S.setz('fein', t, X.frost(1.4), .9)
    r = np.random.default_rng(16)
    for i in range(46): t = 1.7 + 3.1 * r.random() ** .8; x = X.eis(.16, 3); S.setz('eis', t, x, .12 + .3 * (t - 1.7) / 3.1, p=float(r.uniform(-.8, .8)))
    for t in (2.3, 3.2, 4.0, 4.5): S.setz('fein', t, X.frost(1.0), .5)
    S.setz('ton', 1.7, k.pad(['e5', 'b5'], 3.0, 1800, 1.4, .3), .6); S.setz('fein', 4.35, k.rueck(.5), .25)
    for a, v in ((4.9, 1.), (6.9, .9)):
        for j in range(5): S.setz('eis', a + j * .05, X.eis(1.3, 60), v)
        S.setz('gr', a, k.wucht(1.2, 44, 1.6), .8 * v)
        for i in range(34): S.setz('eis', a + .2 + 1.5 * r.random(), X.eis(.12, 2), .2 * v, p=float(r.uniform(-.9, .9)))
    for i, n in enumerate(['e6', 'b5', 'g#6', 'f#6', 'b6']): S.setz('ton', 6.95 + i * .32, k.glocke(n, 1.3, 3.0, .5), .5)
    S.setz('luft', 5.0, X.wind(D - 5.2), .4); return S
def reel():
    R = Reel(16, D, look='kalt', korn=1.6, vig=.8, glut=.05)
    K(R, C[0], C[1], 'eis_a', .35, 1.58); K(R, C[1], C[2], 'eis_b', 1.42, 2.98); K(R, C[2], C[3], 'eis_c', 3.5, 4.35); K(R, C[3], D, 'eis_d', 3.5, 4.85)
    R.text('headphones on.', .0, C[1] - .05, 330, f=f, g=78, sp=-1, art='cut', aus=.1); R.text('listen for the crack', C[1] + .25, C[2] - .6, 330, f=f, g=70, sp=-1, art='fade', ein=.4, aus=.3); R.text('again.', C[3] + .1, C[3] + 1.1, 330, f=f, g=78, sp=-1, art='fade', ein=.2, aus=.2)
    R.ende(8.2, y=1080, dunkel=.25, f='bricolage-grotesque-800', g=116, sp=-3, text='Spelldrawn')
    R.fuer('t', wort={'headphones on.': 'ice spell asmr', 'listen for the crack': 'wait for the crack'}, ende=dict(frage='10/10 crunch or no?'))
    R.fuer('y', wort={'headphones on.': 'sound on', 'listen for the crack': 'oddly satisfying in 3, 2...'}, stil=dict(betont=('SOUND', 'SATISFYING')), ende=dict(knopf='SUBSCRIBE FOR THE CRUNCH'))
    R.cover = 3.6; return R
if __name__ == '__main__': los('k16', reel, stueck)

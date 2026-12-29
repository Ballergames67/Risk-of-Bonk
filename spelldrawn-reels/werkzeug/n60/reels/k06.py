# k06 Singularitaet x Veshra: Orgel, die sich hochschraubt, dann absolute Stille, dann die Nova. Bild wird zur Mitte gesogen
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 10.6; f = 'space-grotesk-700'
C = [0, 1.05, 2.1, 4.6, 6.9, 7.35, 8.6, D]
def stueck():
    S = szene(D, 606, 4.2); k = S.K; S.spur('org', -14, h=.5, lo=90).spur('org2', -19, h=.55, lo=200).spur('sub', -16).spur('fx', -16, h=.35).spur('gr', -11, h=.25).spur('tick', -25, h=.2).spur('ton', -22, h=.4)
    S.setz('fx', .05, k.growl('b1', .9, 5, 2.4, 200, 1500), .5); S.setz('gr', 0, k.wucht(1.1, 36, 2.2), .55); S.setz('fx', 1.35, X.rune_zug(.7, 392), .5); S.setz('gr', 2.1, k.wucht(2.2, 30, 2.8), .9)
    P = [('a', ['a3', 'c4', 'e4', 'a4']), ('f', ['a3', 'c4', 'f4', 'a4']), ('g', ['b3', 'd4', 'g4', 'b4']), ('e', ['b3', 'e4', 'g4', 'b4'])]
    t = 1.05; i = 0
    while t < 6.75:
        g, ch = P[min(3, int((t - 1.05) / 1.43))]; u = (t - 1.05) / 5.7; q = .16 - .055 * u; S.setz('org', t, k.orgel(ch[[0, 2, 1, 3, 2, 3, 1, 2][i % 8]], q * 1.5), .5 + .6 * u); S.setz('org2', t, k.orgel(ch[[3, 1, 2, 0][i % 4]][0] + str(int(ch[[3, 1, 2, 0][i % 4]][1]) + 1), q * 1.4), .2 + .8 * u); t += q; i += 1
    for j, (g, ch) in enumerate(P): S.setz('sub', 1.05 + j * 1.43, k.sub(g + '1', 1.4), .6 + .13 * j); S.setz('org', 1.05 + j * 1.43, k.orgel(g + '2', 1.38), .8)
    S.setz('fx', 2.1, X.wind(4.7), .8); S.setz('fx', 4.6, k.steig(2.3, 100, 12000), 1.1); S.setz('fx', 6.3, k.rueck(.55), 1)
    # 6.90 Stille: nur ein ferner Ton und ein Herzschlag
    S.setz('ton', 6.92, st2(np.sin(TAU * 41 * T(.42)) * np.hanning(N(.42))), .5)
    S.setz('gr', 7.35, k.wucht(3.2, 27, 3.6), 1.3); S.setz('fx', 7.35, X.explosion(3.0), 1.2); S.setz('org', 7.35, k.orgel('a1', 2.6), 1.2); S.setz('org', 7.35, k.orgel('e3', 2.6), .9); S.setz('org', 7.35, k.orgel('a3', 2.6), .9); S.setz('org2', 7.35, k.chor(['a4', 'c5', 'e5'], 2.4, 'a', a=.02, r=.7), 1); S.setz('sub', 7.35, k.sub('a0', 2.8), 1)
    S.setz('ton', 7.5, st2(np.sin(TAU * 3950 * T(2.2)) * np.exp(-T(2.2) / .7)), .18); return S
def reel():
    R = Reel(6, D, look='kalt', korn=2.6, vig=1.05, glut=.12)
    K(R, C[0], C[1], 'sg_a', .1, 1.08); K(R, C[1], C[2], 'sg_b', 1.0, 1.75); K(R, C[2], C[3], 'sg_d', 1.9, 4.3, u='dreh', ud=.18, st=18); K(R, C[3], C[4], 'sg_e', 3.4, 5.65, [(.6, 4.9)]); K(R, C[5], C[6], 'sg_f', 5.7, 6.7, [(.35, 5.95)], st=44); K(R, C[6], D, 'sg_h', 6.95, 8.5)
    def sog(im, t):   # alles wird zur Mitte gezogen, danach Schwarz
        if 5.2 < t < C[4]:
            e = ((t - 5.2) / (C[4] - 5.2)) ** 3; x, y = np.meshgrid(np.linspace(-1, 1, W // 4, dtype=np.float32), np.linspace(-1.78, 1.78, H // 4, dtype=np.float32)); r = np.sqrt(x * x + y * y) + 1e-4; a = np.arctan2(y, x) + e * 2.2 * np.exp(-r * 1.6); q = r * (1 + 2.6 * e * np.exp(-r * .9)); mx = cv2.resize((np.cos(a) * q + 1) * W / 2, (W, H)); my = cv2.resize((np.sin(a) * q / 1.78 + 1) * H / 2, (W, H)); im = cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101); im = zoomblur(im, .5 * e)
        return im
    R.danach(sog); R.blitz(C[5], 1.3, .3, (255, 235, 240)); R.split(C[5], 34, .5)
    R.text('black hole.', .0, C[1] - .04, 330, f=f, g=118, sp=-4, art='cut', aus=.04); R.text('indoors.', C[1] + .05, C[2] - .04, 330, f=f, g=118, sp=-4, art='cut', aus=.04); R.text('what could go wrong?', C[2] + .35, C[3] - .1, 330, f=f, g=78, sp=-2, art='fade', ein=.2, aus=.08)
    R.text('SINGULARITY', C[5] + .25, C[6] + .15, 470, f=f, g=128, sp=2, art='weit', ein=1.4, aus=.1)
    R.ende(9.1, y=330, dunkel=.35, f=f, g=128, sp=0)
    R.fuer('t', wort={'black hole.': 'can you open a', 'indoors.': 'black hole indoors?', 'what could go wrong?': 'testing it on a spider queen', 'SINGULARITY': 'ok so yes'}, ende=dict(frage='what do we test next?'))
    R.fuer('y', wort={'black hole.': 'sound on.', 'indoors.': 'black hole. indoors.', 'what could go wrong?': 'wait for the silence', 'SINGULARITY': 'singularity'}, stil=dict(betont=('ON', 'SILENCE', 'BLACK')), ende=dict(knopf='SUBSCRIBE BEFORE IT CLOSES'))
    R.cover = 3.6; return R
if __name__ == '__main__': los('k06', reel, stueck)

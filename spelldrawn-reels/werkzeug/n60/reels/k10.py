# k10 Urknall x Azgoroth: Countdown, Schwarz, Weiss, dann schwebt alles: Synthwave-Traum in Dur
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 11.0; f = 'unbounded-800'; BA = 3.95; ZU = 3.68
C = [0, 1.0, 2.2, 3.5, BA, 5.6, 7.6, 8.7, D]
def stueck():
    S = szene(D, 1010, 4.5); k = S.K; S.spur('sub', -15).spur('fx', -15, h=.35).spur('gr', -10, h=.3).spur('uhr', -18, h=.4).spur('pad', -14, h=.5, lo=110).spur('arp', -18, h=.4, e=.3).spur('chor', -16, h=.55, lo=150).spur('dr', -17, h=.2).spur('ton', -24, h=.4)
    S.setz('gr', 0, k.wucht(1.2, 35, 2.4), .4); S.setz('fx', .05, k.growl('c1', 1.0, 3, 3.4, 130, 1000), .8); S.setz('fx', .2, X.feuer(1.2, .1), .5)
    for i in range(3): S.setz('uhr', 1.0 + i * .83, k.glocke('c6', .5, 1.5, 1.2), 1); S.setz('gr', 1.0 + i * .83, k.taiko(36, .5), .35)
    S.setz('fx', 1.0, k.steig(2.45, 60, 14000), 1.1); S.setz('fx', 2.7, k.rueck(.8), 1)
    S.setz('gr', BA, k.wucht(4.0, 25, 3.8), 1.4); S.setz('fx', BA, X.explosion(3.6), 1.3); S.setz('fx', BA, k.crash(1.6), .6); S.setz('ton', BA + .1, st2(np.sin(TAU * 4100 * T(1.6)) * np.exp(-T(1.6) / .5)), .4)
    A = [(BA, ['f2', 'c3', 'a3', 'c4', 'e4', 'g4'], 'f1', 1.65), (5.6, ['g2', 'd3', 'b3', 'd4', 'e4', 'a4'], 'g1', 1.55), (7.15, ['a2', 'e3', 'c4', 'e4', 'g4', 'b4'], 'a1', 1.55), (8.7, ['f2', 'c3', 'a3', 'e4', 'g4', 'c5'], 'f1', 2.3)]
    for t, ch, s_, l in A:
        S.setz('pad', t, k.supersaw(ch, l * .97, fc=3400, a=.04, r=.4), .9); S.setz('sub', t, k.sub(s_, l * .95), 1); S.setz('chor', t, k.chor(ch[3:], l * .95, 'a', a=.1, r=.5), .9)
    q = 60 / 116 / 4; i = 0; t = BA + .4
    while t < 9.9: ch = [a for a in A if a[0] <= t][-1][1]; S.setz('arp', t, k.pluck(ch[[1, 3, 4, 5, 4, 3, 5, 4][i % 8]][:-1] + str(int(ch[[1, 3, 4, 5, 4, 3, 5, 4][i % 8]][-1]) + 1), .22, 1200, 4200), .5 + .3 * min(1, (t - BA) / 2)); t += q; i += 1
    for i, t in enumerate(np.arange(5.6, 8.7, 60 / 116)): S.setz('dr', t, k.kick('trap') if i % 2 == 0 else k.snare('trap'), 1)
    for t in (6.0, 6.4, 6.9, 7.3, 7.9, 8.2): S.setz('fx', t, X.wusch(.3, 900, 9000), .4)
    S.setz('gr', 8.7, k.wucht(2.0, 32, 2.2), .5); S.setz('gr', 9.4, X.stein(1.3), .4); return S
def reel():
    R = Reel(10, D, look='satt', korn=2.2, vig=.85, glut=.14)
    K(R, C[0], C[1], 'uk_a', .12, 1.06, st=12); K(R, C[1], C[2], 'uk_b', 1.08, 2.3); K(R, C[2], ZU, 'uk_d', 1.95, 2.9, [(.6, 2.5)]); K(R, BA, C[5], 'uk_e', 2.9, 4.05, [(.3, 3.12)], st=60); K(R, C[5], C[6], 'uk_f', 4.0, 6.1); K(R, C[6], C[7], 'uk_g', 5.7, 6.9); K(R, C[7], D, 'uk_h', 8.15, 9.95)
    def weiss(im, t):
        if BA <= t < BA + 1.1: e = math.exp(-(t - BA) / .24); return cv2.addWeighted(im, 1 - e, np.full_like(im, 255), e, 0)
        if C[2] < t < ZU: e = ((t - C[2]) / (ZU - C[2])) ** 3; return (im * (1 - .62 * e)).astype(np.uint8)
        if ZU <= t < BA:   # Lichtpunkt faellt in sich zusammen
            e = (t - ZU) / (BA - ZU); h, w = im.shape[:2]; yy, xx = np.ogrid[:h, :w]; r = np.sqrt((xx - w / 2) ** 2 + (yy - h * .47) ** 2) / w; m = np.exp(-(r / (.10 * (1 - e) ** 1.5 + .006)) ** 1.2) + .35 * np.exp(-np.abs(yy - h * .47) / (w * .004)) * np.exp(-r / (.5 * (1 - e) + .02)); return np.clip(np.clip(m, 0, 1)[..., None] * np.float32([255, 236, 226]), 0, 255).astype(np.uint8)
        return im
    R.danach(weiss)
    R.text('turn your', .0, C[1] - .04, 300, f=f, g=96, sp=-2, art='cut', aus=.03); R.text('brightness down', .0, C[1] - .04, 410, f=f, g=78, sp=-2, art='cut', aus=.03)
    for i in range(3): t = 1.0 + i * .83; R.text(str(3 - i), t, t + .8, 330, f=f, g=240, art='pop', ein=.12, aus=.12)
    R.text('BIG BANG', C[5] + .1, C[6] - .1, 330, f=f, g=132, sp=0, art='weit', ein=1.6, aus=.1); R.text('godly spell', C[5] + .5, C[6] - .1, 440, f='inter-tight-600', g=46, art='fade', ein=.3, aus=.1)
    R.ende(9.35, y=1060, dunkel=.25, f=f, g=96, sp=-2)
    R.fuer('t', wort={'turn your': 'last boss', 'brightness down': 'vs the big bang', 'BIG BANG': 'we made a universe', 'godly spell': None}, ende=dict(frage='too much for one boss?'))
    R.fuer('y', wort={'turn your': 'wait for', 'brightness down': 'the bang', 'godly spell': None}, stil=dict(betont=('BANG', 'WAIT')), ende=dict(knopf='SUBSCRIBE FOR MORE BANGS'))
    R.cover = 6.6; return R
if __name__ == '__main__': los('k10', reel, stueck)

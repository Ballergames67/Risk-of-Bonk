# k09 Weltenstille x Vharok: volles Tempo, Zeit steht (nur noch eine Uhr), Kamera laeuft um den Schlag herum, dann alles auf einmal
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 10.6; f = 'inter-tight-900'; b = 60 / 174; H0, H1 = 1.75, 6.9
C = [0, 1.2, H0, 5.6, H1, 8.4, D]
def stueck():
    S = szene(D, 909, 2.6, ziel='modern', lu=-13); k = S.K; S.spur('kick', -12).spur('sn', -15, h=.12).spur('hat', -23).spur('bas', -13, sc=.3).spur('uhr', -20, h=.45).spur('eis', -21, h=.55).spur('fx', -15, h=.3).spur('gr', -11, h=.2).spur('pad', -19, h=.5, lo=150)
    def takt(t0, t1, v=1.):
        i = 0
        while t0 + i * b / 2 < t1:
            t = t0 + i * b / 2; j = i % 16
            if j in (0, 5 if 0 else 6, 10): S.setz('kick', t, k.kick('trap'), v); S.pump.append(t)
            if j in (4, 12): S.setz('sn', t, k.snare('trap'), v)
            if j in (7, 9, 15): S.setz('sn', t, k.snare('trap'), .3 * v)
            S.setz('hat', t, k.hat(.03), (.9 if j % 2 == 0 else .55) * v); i += 1
    takt(0, H0 - .12); S.setz('bas', 0, k.reese('f1', .8, 900), 1); S.setz('bas', .85, k.reese('g#1', .8, 1200), 1); S.setz('gr', 0, k.wucht(1.0, 36, 2.4), .8); S.setz('fx', .4, X.feuer(1.2, .1), .6); S.setz('fx', .9, k.steig(.8, 400, 11000), .8)
    S.setz('fx', H0 - .1, k.rueck(.3), .6); S.setz('eis', H0, X.eis(1.6, 40), 1); S.setz('eis', H0, X.frost(1.6), .8); S.setz('gr', H0, k.wucht(1.4, 30, 1.6), .5)
    for i in range(5): S.setz('uhr', H0 + .3 + i * .95, X.ticken(2300), 1); S.setz('uhr', H0 + .3 + i * .95 + .475, X.ticken(1700), .8)
    S.setz('pad', H0 + .2, k.pad(['f4', 'c5', 'g5'], 4.4, 1400, 1.8), .8); [S.setz('eis', H0 + .8 + i * .8, k.glocke(['c6', 'g#5', 'f6', 'd#6', 'c6'][i], 1.6, 3.0, .7), .5) for i in range(5)]
    S.setz('fx', H1 - 1.1, k.steig(1.1, 80, 13000), 1); S.setz('fx', H1 - .5, k.rueck(.5), .9)
    S.setz('gr', H1, k.wucht(2.4, 29, 3.4), 1.3); S.setz('fx', H1, X.eis(1.4, 60), 1.2); S.setz('fx', H1, X.explosion(2.0), .9); [S.setz('gr', H1 + .1 + i * .11, k.wucht(.6, 44, 2.2), .6) for i in range(5)]
    takt(H1, 9.0); [S.setz('bas', H1 + i * .52, k.reese(['f1', 'g#1', 'c1' if 0 else 'd#1', 'f1'][i % 4], .5, 1300), 1) for i in range(4)]; S.setz('pad', 9.0, k.supersaw(['f3', 'g#3', 'c4', 'f4'], 1.3, fc=2600, r=.6), .9); S.setz('gr', 9.0, k.wucht(2.0, 30, 2.8), 1); S.setz('fx', 8.4, X.stein(1.2), .8); return S
def reel():
    R = Reel(9, D, look='satt', korn=2.4, vig=.9, glut=.08)
    K(R, C[0], C[1], 'ws_a', .15, 1.28); K(R, C[1], C[2], 'ws_b', .95, 1.42, st=12); K(R, C[2], C[3], 'ws_o', 1.52, 5.15); K(R, C[3], C[4], 'ws_n', 3.05, 4.55); K(R, C[4], C[5], 'ws_s', 6.25, 7.55, [(.5, 6.75)], st=46); K(R, C[5], D, 'ws_h', 7.45, 8.95)
    def halt(im, t):   # waehrend der Stille entfaerbt und kuehl
        e = c01((t - H0) / .12) * (1 - c01((t - H1) / .05))
        if e <= 0: return im
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)[..., None].astype(np.float32); k_ = g * np.float32([1.14, 1.02, .90]); return np.clip(im * (1 - .72 * e) + k_ * .72 * e, 0, 255).astype(np.uint8)
    R.danach(halt); R.blitz(H0, .9, .12, (214, 240, 255)); R.blitz(H1, 1.0, .18, (255, 244, 230)); R.split(H1, 34, .4)
    R.text('0.1 seconds left', .0, H0 - .08, 330, f=f, g=96, sp=-3, art='cut', aus=.02)
    for i in range(5): t = H0 + .3 + i * .95; R.text(str(5 - i), t, t + .9, 330, f=f, g=230, sp=0, art='pop', ein=.12, aus=.15)
    R.text('time stops for five seconds', H0 + .35, H0 + 2.6, 1120, f='inter-tight-600', g=56, art='fade', ein=.3, aus=.2)
    R.ende(9.05, y=1040, dunkel=.35, f=f, g=132, sp=-4)
    R.fuer('t', wort={'0.1 seconds left': 'pov: you are cooked', 'time stops for five seconds': 'so she paused the game'}, ende=dict(frage='what would you do with 5 seconds?'))
    R.fuer('y', wort={'0.1 seconds left': 'pause it now', 'time stops for five seconds': 'time stop. 5 seconds.'}, stil=dict(betont=('PAUSE', 'STOP')), ende=dict(knopf='LIKE BEFORE TIME RUNS'))
    R.cover = 3.4; return R
if __name__ == '__main__': los('k09', reel, stueck)

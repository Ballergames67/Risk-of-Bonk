# k07 Leviathan x Khaz-Ur: jeder Sprung ist ein Taktschlag, Tiefsee-Trap mit Echolot, Schnitte wie Wellen
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from f60 import *
D = 10.8; f = 'bricolage-grotesque-800'
C = [0, 1.1, 2.2, 3.9, 5.2, 6.6, 8.4, D]; EIN = [3.55, 4.93, 6.42]   # Einschlaege
def stueck():
    S = szene(D, 707, 3.0, ziel='modern', lu=-13); k = S.K; S.spur('kick', -13).spur('sn', -17, h=.25).spur('hat', -26, h=.1).spur('b8', -12, k=1.2).spur('wal', -17, h=.5, e=.3).spur('ping', -20, h=.55, e=.35).spur('pad', -20, h=.4, lo=150, sc=.3).spur('fx', -15, h=.3).spur('gr', -13, h=.25)
    S.setz('gr', 0, k.wucht(1.3, 34, 2.4), .7); S.setz('fx', .05, X.stein(1.0), .8); S.setz('fx', 0, X.wind(2), .4)
    for t in (.55, 1.1, 1.65, 2.2): S.setz('ping', t, k.glocke('d6', .9, 2.0, .6), .8)
    S.setz('fx', 1.1, X.wasser(1.6), 1); S.setz('pad', 1.1, k.pad(['d3', 'a3', 'c4', 'f4'], 2.3, 900, .9), .9); S.setz('fx', 2.5, k.steig(1.0, 90, 5000), .6)
    S.setz('wal', 2.3, k.lead('d3', 1.1, 'a2', w=.5, fc=1200, vib=.5, gl=.4), 1)
    q = 1.38 / 4
    t0 = 3.55; i = 0; t = t0
    while t < 9.1:
        j = i % 16
        if j in (0, 3, 6, 10): S.setz('kick', t, k.kick('808' if 0 else 'trap'), 1 if j == 0 else .8); S.pump.append(t)
        if j in (4, 12): S.setz('sn', t, k.snare('trap'), 1); S.setz('sn', t, k.clap('a'), .6)
        for h in range(3 if j in (7, 15) else 2 if j % 2 else 1): S.setz('hat', t + h * q / (3 if j in (7, 15) else 2) / 2, k.hat(.025), .7)
        i += 1; t += q / 2 if 0 else q / 2
    for a, n, l in ((3.55, 'd1', 1.3), (4.93, 'd1', 1.4), (6.42, 'a#0', 1.3), (7.8, 'c1', .6), (8.4, 'd1', 2.3)): S.setz('b8', a, k.b808(n, l, 3.0), 1)
    for a, ch in ((3.55, ['d3', 'f3', 'a3', 'c4']), (4.93, ['d3', 'f3', 'a3', 'e4']), (6.42, ['a#2', 'd3', 'f3', 'a3']), (8.4, ['d3', 'f3', 'a3', 'd4'])): S.setz('pad', a, k.pad(ch, 1.5, 1600, .05), .9)
    for a, n, v in ((3.9, 'f3', 'd3'), (5.3, 'a3', 'f3'), (6.8, 'g3', 'a3'), (7.5, 'd4', 'g3')): S.setz('wal', a, k.lead(n, .85, v, w=.5, fc=1500, vib=.6, gl=.25), 1)
    for a in EIN + [7.55, 8.62]: S.setz('gr', a, k.wucht(1.8, 34, 2.8), 1); S.setz('fx', a, X.explosion(1.4), .4); S.setz('fx', a, X.wasser(1.3), 1.2); S.setz('fx', a - .5, X.wusch(.55, 200, 3500), .8)
    S.setz('fx', 8.4, X.wasser(2.3), 1.2); S.setz('gr', 9.1, X.stein(1.3), .8); [S.setz('ping', t, k.glocke('d6', .9, 2.0, .6), .8) for t in (9.5, 10.05)]; return S
def reel():
    R = Reel(7, D, look='satt', korn=2.4, vig=.9, glut=.10)
    K(R, C[0], C[1], 'lv_a', .12, 1.08, st=10); K(R, C[1], C[2], 'lv_b', 1.05, 2.05); K(R, C[2], C[3], 'lv_c', 1.85, 3.05, [(.79, 2.80)], u='hoch', ud=.18); K(R, C[3], C[4], 'lv_d', 3.1, 4.3, [(.79, 4.03)], u='runter', ud=.18); K(R, C[4], C[5], 'lv_e', 4.12, 5.45, [(.87, 5.26)], u='hoch', ud=.18); K(R, C[5], C[6], 'lv_f', 5.5, 7.85, u='runter', ud=.18); K(R, C[6], D, 'lv_h', 9.5, 11.35, st=30)
    for t in EIN: R.stoss(t, 34, .4).punch(t, .07); R.blitz(t, .35, .12, (190, 236, 255))
    R.blitz(C[6], .8, .25, (200, 240, 255))
    R.text("it's a desert.", .0, C[1] - .04, 330, f=f, g=104, sp=-3, art='cut', aus=.04, farb=(255, 232, 190)); R.text('why is the floor wet?', C[1] + .08, C[2] + .35, 330, f=f, g=86, sp=-3, art='auf', ein=.25, aus=.08, farb=(190, 238, 255))
    R.text('LEVIATHAN', C[4] + .05, C[5] - .06, 1060, f=f, g=150, sp=2, art='pop', ein=.15, aus=.06, farb=(200, 242, 255)); R.text('godly spell', C[4] + .3, C[5] - .06, 1165, f='inter-tight-600', g=46, art='fade', ein=.2, aus=.06)
    R.ende(9.2, y=1060, dunkel=.25, f=f, g=136, sp=-3, text='Spelldrawn')
    R.fuer('t', wort={"it's a desert.": 'who put water', 'why is the floor wet?': 'in the desert level', 'LEVIATHAN': 'oh. a sea serpent.', 'godly spell': None}, ende=dict(frage='golem can swim, right?'))
    R.fuer('y', wort={"it's a desert.": 'zero water here', 'why is the floor wet?': 'so what is that?', 'godly spell': None}, stil=dict(betont=('ZERO', 'LEVIATHAN')), ende=dict(knopf='SUBSCRIBE, DIVE DEEPER'))
    R.cover = 6.0; return R
if __name__ == '__main__': los('k07', reel, stueck)

"""Trittsteine, Schneehaufen, Schneewehe: runde Umrisse, der Schnee liegt auf (schneidet nicht mehr in den Stein), Rand läuft flach in den Boden."""
from frost import *
from frost import _netz
from teile import REG
import bau
TAU = np.pi * 2


def flach(m, weit):
    """Schnee von oben auf den Streifen gelegt statt strahlenförmig um die Mitte; weit = größter Abstand zweier Ecken."""
    m.U = bau.uv('schnee', m.P[:, 0], m.P[:, 2] + 5, .1, min(1, STREIFEN['schnee'][3] / (weit * 1.1))); return m


def ringnetz(R, stoff, LU, LV, skal=None):
    """R = Liste von Ringen (n, 3) von außen nach innen; der letzte darf ein Punkt sein. Ringsum geschlossen, weiche Normalen auch über die Naht."""
    P = np.array(R).transpose(1, 0, 2); P = np.concatenate([P, P[:1]]); m = _netz(P, P.shape[0], P.shape[1], stoff, LU, LV, skal, zu=True); m = nach_oben(m)
    nv = P.shape[1]; a, b = np.arange(nv), np.arange(nv) + (P.shape[0] - 1) * nv; n = m.N[a] + m.N[b]; m.N[a] = m.N[b] = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    f = np.cross(m.P[m.F[:, 1]] - m.P[m.F[:, 0]], m.P[m.F[:, 2]] - m.P[m.F[:, 0]]); ok = np.linalg.norm(f, axis=1) > 1e-12; m.F, m.K = m.F[ok], m.K[ok]; return m


def steinton(m, c, seed):
    t = 0.10 + 0.46 * np.clip(m.N[:, 1], -0.2, 1) + 0.24 * rauschen(m.P, 7.0, seed, 3) + 2.4 * np.clip(m.P[:, 1], 0, .13); m.C = np.clip(rampe([c[1], c[0], '#c3d2ea'], t) * (m.C if m.C.max() > 1.01 else 1), 0, 1); return m


def trittplatte(a, x, z, r, seed, c):
    n = je(voll=44, pc=22, q=16, pcf=9, qf=7); th = np.arange(n) / n * TAU; g = np.random.default_rng(seed); p = g.uniform(0, TAU, 6)
    um = 1 + .080 * np.sin(2 * th + p[0]) + .070 * np.sin(3 * th + p[1]) + .045 * np.sin(5 * th + p[2]); neig = g.uniform(-.07, .07, 2); rk = g.uniform(.60, .74); mx, mz = g.uniform(-.10, .10, 2) * r
    def ring(f, y, w=0.0, s=1.0): q = r * um * f * (1 + w * np.sin(4 * th + p[3])); X, Z = np.cos(th) * q, np.sin(th) * q * .93; return np.stack([x + X, y * s + (neig[0] * X + neig[1] * Z) * min(1, max(0, y / .1)), z + Z], 1)
    # Stein: Flanke, gebrochene Kante, Oberseite bis unter den Schnee
    st = [ring(1.03, -.10), ring(1.03, .030, .012), ring(.985, .082, .020)] + ([ring(.93, .106, .018)] if nah() else []) + [ring(.45, .118)]
    if S.art == 'voll': st.insert(2, ring(1.012, .060, .02))
    a += steinton(ringnetz(st, 'stein', TAU * r, .34), c, seed)
    # Schneekissen: Rand unter der Steinfläche, wulstige Kante, flache Kuppe
    s = rk + .075 * np.sin(3 * th + p[4]) + .060 * np.sin(2 * th + p[5]) + .03 * np.sin(5 * th + p[0])
    def sch(f, y): q = ring(1.0, .11); q = np.stack([x + mx + (q[:, 0] - x) * s * f, q[:, 1] + y, z + mz + (q[:, 2] - z) * s * f], 1); return q
    k = [sch(1.0, -.012), sch(.985, .022)] + ([sch(.90, .046)] if nah() else []) + ([sch(.70, .060), sch(.35, .069)] if S.art in ('voll', 'pc') else [sch(.52, .064)] if nah() else []) + [sch(0, .071)]
    a += schneeton(flach(ringnetz(k, 'schnee', TAU * r * .8, .4), r * .4))


@modell('Trittsteine', 'Verschneite Trittsteine', 'Fels', 'RF_Trittsteine', stufen=2, ao=0.18, note='Sechs runde Platten, Schneekissen liegen auf')
def tritt(a):
    for i, (x, z, r) in enumerate(((-0.92, 0.10, 0.37), (-0.15, 0.55, 0.39), (-0.25, -0.38, 0.35), (0.62, -0.08, 0.38), (0.42, -0.74, 0.31), (0.98, 0.66, 0.33))): trittplatte(a, x, z, r, 2500 + i, (FELS, FELS2, FELS3)[i % 3])


def huegelnetz(a, w, t, h, seed, nx, nr, kamm, asym, versatz=0.0, unten=-.13):
    """Schneewehe mit rundem Umriss: Ringe zum Rand hin dichter, flach auslaufend."""
    th = np.arange(nx) / nx * TAU; g = np.random.default_rng(seed); ph = g.uniform(0, 9, 4); R = []
    for r in list(1 - np.linspace(0, 1, nr) ** 1.35):
        c = np.cos(th) * r * (1 + 0.07 * np.sin(3 * th + ph[0]) + .035 * np.sin(5 * th + ph[3])); s = np.sin(th) * r * (1 + 0.08 * np.sin(2 * th + ph[1])); k = 1 - r ** 2
        X, Z = c * w / 2 * .985, s * t / 2 * .985 + asym * t * 0.3 * k; grat = np.clip(np.abs(s + 0.25 * np.sin(c * 2.2 + ph[2])) * 1.2, 0, 1)
        y = h * (k ** 1.35) * (1 - kamm * grat) + (0.014 * np.sin(X * 13 + 3 * np.sin(Z * 4)) * k if S.art == 'voll' else 0.010 * np.sin(X * 6 + 3 * np.sin(Z * 3)) * k); R.append(np.stack([X, y + .010 * (r > .99), Z], 1))
    aus = R[0].copy(); aus[:, 0] *= 1.045; aus[:, 2] = R[0][:, 2] * 1.045; aus[:, 1] = unten; a += schneeton(flach(ringnetz([aus] + R, 'schnee', np.pi * (w + t) / 2, max(w, t) / 2), max(w, t) / 2 / nr * 1.3))


@modell('Schneewehe', 'Schneewehe', 'Schnee', 'RF_Schneewehe', stufen=2, ao=0.4, note='Windgeformter Rücken, runder Umriss')
def schneewehe(a): huegelnetz(a, 5.75, 2.3, 0.74, 1541, je(voll=110, pc=52, q=30, pcf=18, qf=14), je(voll=22, pc=9, q=5, pcf=4, qf=3), .35, .25)


@modell('Schneehaufen', 'Schneehaufen', 'Schnee', 'RF_Schneehaufen', stufen=2, ao=0.4, note='Weicher Hügel, lose Schneebälle')
def schneehaufen(a):
    huegelnetz(a, 2.35, 2.3, 0.64, 1551, je(voll=80, pc=40, q=26, pcf=16, qf=12), je(voll=18, pc=8, q=5, pcf=4, qf=3), .12, .1)
    if nah():
        for i, (x, y, z, q) in enumerate(((0.78, 0.07, 0.66, 0.15), (-0.86, 0.06, 0.48, 0.12), (0.45, 0.05, 0.96, 0.09), (-0.35, 0.07, 0.88, 0.10))):
            n = je(voll=22, pc=12, q=8); th = np.arange(n) / n * TAU; p = np.random.default_rng(1552 + i).uniform(0, TAU, 2); u = 1 + .10 * np.sin(2 * th + p[0]) + .07 * np.sin(3 * th + p[1])
            a += schneeton(ringnetz([np.stack([x + np.cos(th) * q * u * c, np.full(n, y + q * .88 * s), z + np.sin(th) * q * u * c], 1) for c, s in [(np.cos(e), np.sin(e)) for e in np.radians(je(voll=[-50, -25, 0, 20, 40, 60, 76, 90], pc=[-45, -10, 25, 55, 90], q=[-40, 2, 45, 90]))]], 'schnee', TAU * q, q * 2.2))

"""Druckwelle des Wolfsgeheuls (Ebene 2, wird siebenfach vergrößert): auf der Brille runde Ringe statt 14- und 32-Ecke. Die PC-Fassung bleibt, wie sie ist.
Bau: STAGES=<Ordner stages> python3 fx_geheul.py ZIELORDNER"""
import os, sys
sys.path.insert(0, os.path.join(os.environ.get('STAGES', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')), '2-reifkrone', 'Quelle'))
import fx_frost as F
from fx_frost import *


def frostgeheul():
    f = FX('frostgeheul', 'Frostgeheul', 'FrostWolf', 'Ruf', 'Das Heulen wird sichtbar: Lichtvorhänge und gezackte Kältewellen laufen nach außen, Eisblumen wachsen über den Boden, Flocken steigen in Schrauben.'); add = f.phase('area', 1.6)
    for k in range(3):
        def fn(u, k=k): x = np.clip((u - 0.13 * k) / 0.52, 0, 1); return {'s': np.array([1, 1.3 * (1 - ease((x - 0.25) / 0.75)), 1]) * (0.06 + 0.92 * out(x)) * (0 < x < 0.995) + 1e-4, 'r': (0, 40 * x * (1 if k % 2 else -1), 0)}
        add(vorhang(1.0, 0.34 - 0.05 * k, POLAR, 0.62, 72, 3, k + 1, 0.06, 9 + k), True, fn); stoss(add, welle(0.99, 0.20, LICHT, 0.7, 96, 3, 0.03, 24, 0.05, 0.03, k), 0.06, 0.98, 0.13 * k, 0.13 * k + 0.6, 0.13 * k + 0.28, 0.13 * k + 0.6, 1.0, 40 * (1 if k % 2 else -1))
    add(eisblume(9, 5, 0.96, 0.75, LICHT, 0.06, breite=0.013), True, lambda u: {'s': np.array([1, 1, 1]) * (0.05 + 0.95 * out(u / 0.5)), 't': (0, -0.06 * ease((u - 0.72) / 0.28), 0)}); add(boden(0.95, POLAR, 0.35, 0.012, n=40), True, lambda u: {'s': pop(u, 0, 0.35, 0.5, 1.0) + 1e-4})
    for k in range(3): add(band(1.4, 0.75, 0.10, 0.5, 0.07, POLAR, 0.6, k * TAU / 3, 32, 3, 0.02, k), True, lambda u: {'r': (0, -330 * u, 0), 's': np.array([1 + 0.5 * u, 1, 1 + 0.5 * u]) * pop(u, 0, 0.2, 0.45, 0.9) + 1e-4})
    flockentanz(add, 14, 1.0, 3, 0.042, 0.55, 0.02, 0, 1.6); return f


if __name__ == '__main__': K.setze(True); F.LEICHT = True; e = frostgeheul(); d = sys.argv[1]; os.makedirs(d, exist_ok=True); print(e.write(f'{d}/frostgeheul_mobil.glb', f'{d}/frostgeheul_mobil.json', 20))

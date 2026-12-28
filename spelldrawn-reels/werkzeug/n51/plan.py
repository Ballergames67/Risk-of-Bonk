# plan.py: Postplan ab 27.12.2026, 2 Posts am Tag je Plattform (Wunsch vom 26.12. abends). Quelle ist plan.json (tag, p, zeit, nr, slot, name); neue Reels dort hinten anhängen.
# "plan.py" zeigt ihn, "plan.py tag 2026-12-27 <commit>" gibt die Karten eines Tages aus
import sys, json, subprocess, collections as C
from texte import R
A = json.load(open('plan.json'))
for p in 'ity':
    N = [a['nr'] for a in A if a['p'] == p]; assert len(N) == len(set(N)), ('doppelt', p)
    assert max(C.Counter(a['tag'] for a in A if a['p'] == p and not a.get('ersatz')).values()) <= 2, ('mehr als 2 am Tag', p)
M = lambda z: int(z[:2]) * 60 + int(z[3:])
for a in A:
    for b in A: assert a['p'] >= b['p'] or a['tag'] != b['tag'] or a['nr'] != b['nr'] or abs(M(a['zeit']) - M(b['zeit'])) >= 90, ('gleiches Reel zur gleichen Zeit', a, b)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'tag':
        for x in A:
            if x['tag'] == a[1] and (len(a) < 4 or x['p'] in a[3]): print('##', x['p'], x['nr'], x['zeit']); print(subprocess.run([sys.executable, 'karte.py', a[2], x['nr'], x['p'], f"{x['tag']}T{x['zeit']}:00"], capture_output=True, text=True).stdout)
    else:
        for t in sorted({x['tag'] for x in A}): print(t, *[p + ': ' + ' '.join(f"{x['zeit']}={x['nr']}" for x in A if x['tag'] == t and x['p'] == p) for p in 'ity'], sep='  ')

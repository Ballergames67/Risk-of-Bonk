# plan_bau.py: Postplan der 20 neuen Reels ab 29.12.2026 abends. 2 am Tag je Plattform, nie dasselbe Reel zur selben Zeit, die staerksten drei hintereinander
import json, datetime as dt, collections as C
from texte import R
I = 'k03 k01 k06 k09 k10 k14 k02 k11 k07 k13 k04 k12 k08 k15 k05 k19 k18 k16 k20 k17'.split()
T = 'k01 k14 k03 k12 k06 k15 k09 k17 k10 k16 k02 k11 k13 k07 k19 k04 k20 k08 k18 k05'.split()
Y = 'k02 k03 k09 k10 k18 k01 k11 k13 k06 k20 k14 k07 k15 k04 k12 k05 k17 k19 k16 k08'.split()
def slots(p):
    d = dt.date(2026, 12, 29); n = 0
    while True:
        w = (d + dt.timedelta(n)).weekday(); a = {'i': ['10:00', '19:00' if w == 0 else '18:30' if w == 6 else '18:00'], 't': ['10:20', '17:00' if w == 5 else '16:30' if w == 6 else '18:20'], 'y': ['09:40', '16:00']}[p]
        for z in (a[1:] if n == 0 else a): yield str(d + dt.timedelta(n)), z
        n += 1
A = []
for p, L in (('i', I), ('t', T), ('y', Y)):
    assert len(set(L)) == 20 == len(L), p
    for nr, (tag, z) in zip(L, slots(p)): A.append(dict(tag=tag, p=p, zeit=z, nr=nr, name=R.get(nr, {}).get('name', '')))
M = lambda z: int(z[:2]) * 60 + int(z[3:]); K = 0
for a in A:
    for b in A:
        if a['p'] < b['p'] and a['tag'] == b['tag'] and a['nr'] == b['nr'] and abs(M(a['zeit']) - M(b['zeit'])) < 150: print('gleich', a, b); K += 1
json.dump(A, open('plan.json', 'w'), indent=0)
for t in sorted({x['tag'] for x in A}): print(t, *[p + ': ' + ' '.join(f"{x['zeit']}={x['nr']}" for x in A if x['tag'] == t and x['p'] == p) for p in 'ity'], sep='  ')
print('Konflikte', K)

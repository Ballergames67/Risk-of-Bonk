# offen60.py [nr…]: Karten aller fertigen (im Repo liegenden), noch nicht eingeplanten Posts; geplant.txt fuehrt Buch: "<tag> <p> <nr> <id>"
import json, os, subprocess, sys, datetime as dt
from texte import R
c = open('commit.txt').read().strip(); G = {tuple(l.split()[1:3]) for l in open('geplant.txt')} if os.path.exists('geplant.txt') else set(); K = '/home/user/Risk-of-Bonk/spelldrawn-reels/posts/'
PL = dict(i='instagram', t='tiktok', y='youtube'); jetzt = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1, minutes=10)).strftime('%Y-%m-%d%H:%M')
for a in sorted(json.load(open('plan.json')), key=lambda a: a['tag'] + a['zeit']):
    if (a['p'], a['nr']) in G or (len(sys.argv) > 1 and a['nr'] not in sys.argv[1:]) or not os.path.exists(f"{K}{a['nr']}_{R[a['nr']]['name']}_{PL[a['p']]}.mp4"): continue
    if a['tag'] + a['zeit'] < jetzt: print('## VERPASST', a); continue
    print('##', a['tag'], a['p'], a['nr'], a['zeit']); print(subprocess.run([sys.executable, 'karte.py', c, a['nr'], a['p'], f"{a['tag']}T{a['zeit']}:00"], capture_output=True, text=True).stdout.split('\n', 1)[1].strip())

# seite60.py: Uebersicht der 20 neuen Reels bauen (seite/index.html + seite/v), Daten aus texte.py und plan.json
import json, os, re, subprocess, sys
from texte import R, text
A = json.load(open('plan.json')); neu = []
def bau(nr, p):
    q, z = f'out/{nr}_{p}.mp4', f'seite/v/{nr}_{p}'
    if not os.path.exists(q) or (os.path.exists(z + '.mp4') and os.path.getmtime(z + '.mp4') > os.path.getmtime(q)): return None
    if not os.path.exists(f'out/{nr}_{p}_cover.jpg') or subprocess.run(['ffprobe', '-v', 'error', q]).returncode: return None
    subprocess.run(['nice', 'ffmpeg', '-v', 'error', '-y', '-i', q, '-vf', 'scale=360:640', '-c:v', 'libx264', '-crf', '32', '-preset', 'fast', '-threads', '2', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', z + '.mp4'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'out/{nr}_{p}_cover.jpg', '-vf', 'scale=360:-1', '-q:v', '4', z + '.jpg'], check=True); return f'v/{nr}_{p}'
if len(sys.argv) < 2:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as T: neu = [x for x in T.map(lambda a: bau(*a), [(n, p) for n in sorted(R) for p in 'ity']) if x]
X = {}
for p, g in zip('ity', ('g1', 'g3', 'g5')):
    X[g] = []
    for a in sorted((a for a in A if a['p'] == p), key=lambda a: a['tag'] + a['zeit']):
        nr = a['nr']; r = R[nr]; f = os.path.exists(f'seite/v/{nr}_{p}.mp4'); X[g].append(dict(t=r['titel'] if p == 'i' else r[p][0], w=f"{a['tag']}T{a['zeit']}:00", c=text(nr, p)[0], **(dict(b=f'v/{nr}_{p}.jpg', v=f'v/{nr}_{p}.mp4') if f else {})))
H = open('../n51/seite/index.html').read(); i = H.index('<script>{const X=') + len('<script>{const X='); e = H.index(',$=i=>document'); H = H[:i] + json.dumps(X, ensure_ascii=False).replace('</', '<\\/') + H[e:]
S = lambda i, k, h, t, g: f'<section id="{i}"{k}><h2>{h}</h2><p>{t}</p><div class="g" id="{g}"></div></section>'
m = '<main>\n' + S('ig', '', '20 neue Reels, zwei am Tag', 'Zehnmal ein mythischer oder göttlicher Zauber gegen einen Boss, dazu zehn ganz neue Ideen. Zur gleichen Zeit läuft auf jeder Plattform ein anderes Video.', 'g1') + '\n' + S('tt', ' hidden', '20 neue Videos, zwei am Tag', 'Eigene Fassung für TikTok: weiße Untertitel, eigener Einstieg, Frage am Ende.', 'g3') + '\n' + S('yt', ' hidden', '20 neue Shorts, zwei am Tag', 'Eigene Fassung für YouTube: große Schrift mit Umriss, eigener Einstieg, Aufruf zum Liken oder Abonnieren.', 'g5') + '\n</main>'
H = re.sub(r'<main>.*?</main>', lambda _: m, H, flags=re.S); H = re.sub(r': 50 neue Reels in je drei', ': 20 neue Reels in je drei', H)
open('seite/index.html', 'w').write(H); print('neu', len(neu), '| fertig', {g: sum('v' in r for r in X[g]) for g in X}, len(H))

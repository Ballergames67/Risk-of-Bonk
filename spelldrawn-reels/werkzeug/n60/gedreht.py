# gedreht.py <szene>: merkt sich, welche Zeitfenster beim Dreh galten, und schreibt sie fuer die Buehne
import json, sys, os
H = '/tmp/reelwerkstatt/n60/'; n = sys.argv[1]; p = H + 'gedreht.json'; G = json.load(open(p)) if os.path.exists(p) else {}; B = json.load(open(H + 'bedarf.json')); G.pop(n, None)
if n in B: G[n] = B[n]
json.dump(G, open(p, 'w')); open(H + 'bed_' + n + '.js', 'w').write('F.BED=' + json.dumps({n: B[n]} if n in B else {}) + ';return 1')

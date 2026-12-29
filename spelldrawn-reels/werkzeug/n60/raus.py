# raus.py <nr...>: fertige Reels (drei Fassungen, Titelbilder) ins Repo uebernehmen
import sys, shutil, subprocess; from texte import R
K = '/home/user/Risk-of-Bonk/spelldrawn-reels/posts/'
import os; os.makedirs(K, exist_ok=True)
import re
STILL_GEWOLLT = {'k17'}   # Tonpause vor dem Einschlag ist Absicht; alle anderen Mängel sperren weiter
for nr in sys.argv[1:]:
    for p, n in (('i', 'instagram'), ('t', 'tiktok'), ('y', 'youtube')):
        a = subprocess.run([sys.executable, 'pruef.py', f'{nr}_{p}'], capture_output=True, text=True).stdout.strip(); print(a); assert a.endswith('| gut') or (nr in STILL_GEWOLLT and re.search(r'\| STILL \[[\d., ]+\]$', a)), 'Prüfung nicht bestanden'
        shutil.copy(f'/tmp/reelwerkstatt/n60/out/{nr}_{p}.mp4', f"{K}{nr}_{R[nr]['name']}_{n}.mp4")
    shutil.copy(f'/tmp/reelwerkstatt/n60/out/{nr}_i_cover.jpg', f"{K}{nr}_{R[nr]['name']}_cover.jpg")

# misch.py <ebene> <λ0,λ1,λ2,λ3> <Fassungen, z. B. 0ABCD> [LAUT]: mische5 für alle Bausätze einer Ebene, Ergebnis t90/fa/E/
import json,subprocess,os,sys
eb,la,fs=sys.argv[1:4]; S='/arbeit/'; os.chdir(S); os.makedirs('t90/fa/E',exist_ok=True); env=dict(os.environ,MESHOPT=S+'mopt/node_modules/meshoptimizer')
if len(sys.argv)>4: env['LAUT']='1'
KI={'2':[('r2','reifkrone_mobil',4),('p2','reifkrone_mobil_plus',4),('s2','stage2_neu_mobil',4),('w2','w2_mobil',4)],'4':[('d4','duenenglanz_mobil',4),('p4','duenenglanz_mobil_plus',4),('s4','stage4_neu_mobil',4)]}[eb]
for n,k,c in KI:
  P=dict(fassungen=[[f't90/fa/{f}/{k}_{e}.bin' for e in ('fern','horizont','vor')] for f in (open(f't90/fass_{n}.txt').read().strip() if os.path.exists(f't90/fass_{n}.txt') else fs)],ergebnis=[f'f90/v_{n}_{i}' for i in range(c)],vor=eb=='4',ziel=[f't90/fa/E/{k}_{e}.bin' for e in ('fern','horizont','vor')],zahl=f'outh/za{eb}_f.json',**{'lambda':[float(x) for x in la.split(',')]})
  if n=='r2': P['nicht']='^('+'|'.join(sorted(set(json.load(open('t90/plusnamen.json')))))+')$'
  if os.environ.get('LISTE'): P['liste']=os.environ['LISTE']; P['weich']=float(os.environ.get('WEICH','1'))
  if os.environ.get('FEST'): P['fest']=json.loads(os.environ['FEST'])
  json.dump(P,open(f't90/fa/E/{n}.json','w')); o=subprocess.run(['node','tools/mische5.mjs',f't90/fa/E/{n}.json'],env=env,capture_output=True,text=True); print(n,o.stdout.strip() if len(sys.argv)>4 else o.stdout.strip().split('\n')[-1],o.stderr[-600:])

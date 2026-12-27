# fass.py <ebene>: Fassungen mit verschiedenen Gewichten wählen (t90/fa/<buchstabe>/<kit>_{fern,horizont,vor}.bin)
import json,subprocess,os,sys
eb=sys.argv[1]; S='/arbeit/'; os.chdir(S); env=dict(os.environ,MESHOPT=S+'mopt/node_modules/meshoptimizer')
LA={'A':([30,90,250,250],150),'B':([10,30,80,80],50),'C':([3,10,25,25],16),'D':([.6,2,6,6],4)}
KI={'2':[('r2','reifkrone_mobil'),('p2','reifkrone_mobil_plus'),('s2','stage2_neu_mobil'),('w2','w2_mobil')],'4':[('d4','duenenglanz_mobil'),('p4','duenenglanz_mobil_plus'),('s4','stage4_neu_mobil')]}[eb]
subprocess.run(['python3',f't90/plan{eb}.py','1,1,1,1']+(['1'] if eb=='2' else []),check=True)
pr=[]
for b,(l,h) in LA.items():
  os.makedirs(f't90/fa/{b}',exist_ok=True)
  for n,k in KI:
    P=json.load(open(f't90/{n}.json')); P['lambda']=l; P['lambda4']=h; P['liste']='.'; P.pop('netz',None); z=f't90/fa/{b}/{k}'; P['ziel']=z+'_fern.bin'
    if 'vor' in P: P['vor'][1]=z+'_vor.bin'
    if 'horizont' in P: P['horizont'][1]=z+'_horizont.bin'
    if 'horziel' in P: P['horziel']=z+'_horizont.bin'
    json.dump(P,open(f't90/fa/{b}/{n}.json','w')); pr.append(subprocess.Popen(['node','tools/waehl5.mjs',f't90/fa/{b}/{n}.json'],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT))
  for p in pr: o=p.communicate()[0].decode(); print(o.strip().split('\n')[-1][:200])
  pr=[]

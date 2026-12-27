import json,sys
FE=float(sys.argv[2]) if len(sys.argv)>2 else 0.5
W='rw_82/v2/assets/'; Z='t90/v5/'
G='^DG_(Kolossstatue|Ankunftstor|Obelisk|Pylon|Sphinx|Tempelwand|Stufenpyramide|Zelt|Steinbloecke|Grabtor|Widdersphinx|Tempel)'
gem=dict(zahl='outh/za4_f.json',selten=1,je=[[G,0.6],['^DG_(SaeuleBruch|Steinbloecke)$',0.3],['^DG_(Felsnadel|Felssaeule)$',FE]],dazu=[],lueckeDazu=0.045,netz='^DG_(Hoehlenwand|Deckenzapfen|Tropfstein|Sandfall|Palme\\w*|Wurzelhang|Lichtschacht)$',liste='^DG_(Felsnadel|Felssaeule|FelsGross)$')
P={'p4':dict(rechnung=[f'f90/k4p_{k}' for k in range(3)],netze=['f90/n4p'],alt=W+'duenenglanz_mobil_plus_fern.bin',ziel=Z+'duenenglanz_mobil_plus_fern.bin',vor=[W+'duenenglanz_mobil_plus_vor.bin',Z+'duenenglanz_mobil_plus_vor.bin'],**gem),
 'd4':dict(rechnung=[f'f90/k4d_{k}' for k in range(3)],alt=W+'duenenglanz_mobil_fern.bin',ziel=Z+'duenenglanz_mobil_fern.bin',vor=[W+'duenenglanz_mobil_vor.bin',Z+'duenenglanz_mobil_vor.bin'],**gem),
 's4':dict(rechnung=[f'f90/k4s_{k}' for k in range(3)],alt=W+'stage4_neu_mobil_fern.bin',ziel=Z+'stage4_neu_mobil_fern.bin',rueckt=True,**gem)}

L=[float(x) for x in sys.argv[1].split(',')]
for n,p in P.items(): p['hor']=[f'f90/h{n[1]+n[0]}_{k}' for k in ((0,1) if n=='s4' else (0,))]; p['horziel']=p['ziel'].replace('_fern','_horizont'); p['lambda4']=float(sys.argv[3]) if len(sys.argv)>3 else 25; p['lambda']=L; p['dazu']=[[f'f90/f{n[1]+n[0]}_{k}',2] for k in (0,1)] if n!='s4' else []; json.dump(p,open(f't90/{n}.json','w'))

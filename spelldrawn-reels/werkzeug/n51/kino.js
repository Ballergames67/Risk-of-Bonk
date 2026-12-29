// kino.js: Mehrkamera-Szenen. Ein Zauber laeuft einmal, mehrere Kameras filmen mit; Zeitlupe echt ueber den Zeitschritt.
// F.KI(name,{c,yaw,spieler,warm,da,vor(t,i,dt),dauer,tempo:[[t,faktor],..],kl:{a:{von,bis,kam:(u,t)=>({pos,blick,fov,roll,hell})}}})  Zeiten in Spielsekunden
F.Z60='/tmp/reelwerkstatt/n60/';
F.KI=(n,o)=>{F.SZ[n]={kino:1,...o}};
F.tempoBei=(T,t)=>{let f=1;for(const [a,v] of T||[])if(t>=a)f=v;return f};
F.wackel=(t,k=1)=>[k*(.021*Math.sin(t*2.1)+.012*Math.sin(t*5.3+1)),k*(.018*Math.sin(t*2.7+2)+.010*Math.sin(t*6.1)),k*(.016*Math.sin(t*1.9+4))];
if(!F._drk){F._drk=F.drehe;F.drehe=async(name,pr)=>{const o=F.SZ[name];if(!o?.kino)return F._drk(name,pr);const t0=Date.now();await F.bau({...o,a:[0,0,0],la:[0,0,0]});
 const z={},K=Object.entries(o.kl).filter(([k])=>!F.nur||F.nur.includes(k));let t=0,i=0,j=0;const ende=Math.max(...K.map(([,k])=>k.bis));const P=(pr||[]).slice();
 while(t<ende&&i<4000){const f=F.tempoBei(o.tempo,t),dt=33.333*f;const an=K.filter(([k_,k])=>{if(!(t>=k.von&&t<k.bis))return false;const B=!pr&&F.BED?.[name];if(!B)return true;const w=B[k_];return!!w&&t>=w[0]&&t<w[1]});const cam=an.map(([n,k])=>{const u=(t-k.von)/(k.bis-k.von),q=k.kam(u,t);const w=k.w===0?[0,0,0]:F.wackel(t*(k.wt||1)+n.charCodeAt(0),k.w||1);return[n,{hell:o.hell,texte:false,...q,pos:[q.pos[0]+w[0],q.pos[1]+w[1],q.pos[2]+w[2]],blick:[q.blick[0]+w[1]*.8,q.blick[1]+w[2]*.8,q.blick[2]+w[0]*.8]}]});
  if(cam[0])F.kp=cam[0][1];o.vor?.(t,i,dt/1000);if(!cam.length&&!P.length&&f>=1){F.takt(1,33.333)}else F.takt(1,dt);F.sauber(o);
  for(const [n,c] of cam){z[n]=(z[n]||0);if(pr){const k=o.kl[n],u=(t-k.von)/(k.bis-k.von);k._p??={};for(const p of pr)if(u>=p&&!k._p[p]){k._p[p]=1;F.kp=c;await speichere(F.Z60+'t/'+name+n+'_'+Math.round(p*100)+'.jpg',F.bild(c,{q:.82}));j++}}
   else{F.kp=c;await speichere(F.Z60+'film/'+name+n+'_'+String(z[n]).padStart(4,'0')+'.jpg',F.bild(c,{q:.94}))}z[n]++}
  t+=dt/1000;i++}
 for(const k of Object.values(o.kl))delete k._p;F.kp=null;return name+' '+JSON.stringify(z)+(pr?' probe '+j:'')+' in '+Math.round((Date.now()-t0)/1000)+' s'}}
// Zauber eines Magiers: am = [x,h,z] Stabspitze, ziel = [x,h,z]
F.wirk=(m,id,ziel,h=1.55,vor=.5)=>{const p=m.fig.root.position,q=F.PB(...ziel),d=[q[0]-p.x,q[2]-p.z],l=Math.hypot(...d)||1;F.zauber(id,[p.x+d[0]/l*vor,p.y+h,p.z+d[1]/l*vor],q,3)};
return Object.keys(F.SZ).length

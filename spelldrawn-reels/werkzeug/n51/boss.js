// boss.js: Boss mit Schauspiel. Echter Gegner bekommt den Zauber, eine Puppe mit freien Clips steht an seiner Stelle und folgt ihm.
F.boss=(k,x,z,o={})=>{const e=F.fe(k,x,z,{rot:o.rot??0});const p=F.pp(k,x,z,o.rot??0,o.gr||1,o.clip||'Idle');const b={e,p,frei:!!o.frei,aus:false,fest:o.fest??!o.frei,x0:e.x,z0:e.z,
 spiel:(n,ein=1,f=.18)=>p.play(n,ein,f),view:()=>[...g.G.view.enemies.values()].find(v=>v.id===e.id)};F._boss=F._boss||[];F._boss.push(b);return b};
F._folge=()=>{for(const b of F._boss||[]){const v=b.view();b.e.stunT=Math.max(b.e.stunT||0,.4);if(b.fest){b.e.x=b.x0;b.e.z=b.z0}if(v){v.root.visible=false;if(v.bar?.g)v.bar.g.visible=false;if(v.sign)v.sign.visible=false;
  if(!b.frei){b.p.r.position.copy(v.root.position);if(b.dy)b.p.r.position.y+=b.dy}b._r=v.root.rotation.y}}};
if(!F._bs){F._bs=F.sauber;F.sauber=o=>{F._bs(o);F._folge()};const au=F.aufraeumen;F.aufraeumen=(...a)=>{for(const b of F._boss||[])b.p.weg();F._boss=[];return au(...a)};}
// Kamerafahrt: Punkte relativ zum Schauplatz (Hoehe ueber Boden); Kurve + sanftes Tempo
F.fahrt=(P,B,f=60,o={})=>{const s=o.lin?u=>u:o.raus?F.raus:o.rein?F.rein:F.s3;const bei=(L,u)=>{if(!Array.isArray(L[0]))return L;if(L.length===1)return L[0];const n=L.length-1,i=Math.min(n-1,Math.floor(u*n)),v=u*n-i;if(n===1)return F.mix(L[0],L[1],v);
  const a=L[Math.max(0,i-1)],b=L[i],c=L[i+1],d=L[Math.min(n,i+2)];return b.map((_,k)=>.5*((2*b[k])+(-a[k]+c[k])*v+(2*a[k]-5*b[k]+4*c[k]-d[k])*v*v+(-a[k]+3*b[k]-3*c[k]+d[k])*v*v*v))};
 return u=>{const q=s(Math.max(0,Math.min(1,u)));return{pos:F.PB(...bei(P,q)),blick:F.PB(...bei(B,q)),fov:Array.isArray(f)?F.mix(f[0],f[1],q):f,roll:Array.isArray(o.roll)?F.mix(o.roll[0],o.roll[1],q):o.roll||0,hell:o.hell}}};
// Licht, das sich ueber die Zeit aendert: F.licht(farbe,[richtung],t=>staerke)
F.licht=(c,d,f)=>{const l=F.richt(c,0,d);F._li=F._li||[];F._li.push([l,f]);return l};
F.lichtTakt=t=>{for(const [l,f] of F._li||[])l.intensity=f(t)};
if(!F._ls){F._ls=1;const au=F.aufraeumen;F.aufraeumen=(...a)=>{F._li=[];return au(...a)}}
F.stufe=(a,b,t)=>Math.max(0,Math.min(1,(t-a)/(b-a)));
// Ablauf: F.plan(t,[[zeit,fn],…]) ruft jede Stelle genau einmal
F.plan=(o,t,L)=>{o._pl=o._pl||0;while(o._pl<L.length&&t>=L[o._pl][0]){L[o._pl][1]();o._pl++}};
return typeof F.aufraeumen

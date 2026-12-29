// Ebene 3: Groessen, Auftritt, Boss-Sicht
const c=F.c;F.GR('gr3_','corvin',[['fledermaus'],['skorpion'],['kumpel'],['mimic'],['witwe',null,4],['waechter',null,5]]);F.EN('en3_','waechter','Schrei',3.6,{f:0xffa040,hell:.55,d:1.15});
// POV: du bist der Boss, vier Magier kommen herein
F.KI('pov_',{c,spieler:[0,-6],warm:40,hell:.95,tempo:[[0,1],[7.3,.6]],
 da:async()=>{F.o={};F.M=[];const N=[['tiko',-2.6,.0],['vesper',-.9,.7],['aldren',.9,.2],['naia',2.6,.9]];for(const [ch,x,v] of N){const f=await F.mg(ch,0,x,13+v,Math.PI);f._x=x;f._v=v;F.M.push(f)}F.licht(0xffe8c8,[2,6,-6],t=>1.7);F.licht(0xffa040,[-6,4,8],t=>1.6)},
 vor:(t,i,dt)=>{F.lichtTakt(t);F.M.forEach((f,j)=>{const u=F.s3(F.stufe(1.4+.12*j,5.1+.1*j,t)),z=13+f._v-12.6*u;const q=F.PB(f._x*(1-.25*u),0,z);const g_=u>0&&u<1;f.fig.root.position.set(q[0],q[1],q[2]);f.lauf=g_});
  F.plan(F.o,t,[[5.6,()=>F.M[2].fig.attack()],[6.6,()=>F.M.forEach(f=>f.fig.attack())],[6.85,()=>{F.wirk(F.M[0],'feuerball',[0,5.0,-6])}],[6.95,()=>F.wirk(F.M[1],'schattenpfeil',[0,5.2,-6])],[7.05,()=>F.wirk(F.M[3],'eislanze',[0,5.0,-6])],[7.15,()=>F.wirk(F.M[2],'arkanesalve',[0,5.1,-6])],[7.3,()=>F.wirk(F.M[0],'phoenixfunke',[0,5.0,-6])]])},
 kl:{a:{von:.1,bis:7.95,w:1.6,wt:.6,kam:(u,t)=>{const s=F.stufe(1.2,2.0,t),n=F.s3(F.stufe(2.4,5.2,t));return{pos:F.PB(0,4.9,-6+.5*n),blick:F.PB(1.6*Math.sin(t*1.1)*(1-s)+.5*Math.sin(t*.9)*s,5.2-2.0*s-1.9*n,10-9.4*n),fov:74-12*n,roll:.03*Math.sin(t*.8)}}}}});
return 'zz3'

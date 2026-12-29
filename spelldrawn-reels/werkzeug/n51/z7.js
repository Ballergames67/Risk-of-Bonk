// Leviathan x Khaz-Ur, Auge der Goetter x Skarabaeuskoenig (Wueste)
const c=F.c;
{const Z=-5,M=11,T=1.1;const L=()=>g.G.sim.wesen.find(w=>w.s==='leviathan');
F.KI('lv_',{c,spieler:[0,M],warm:40,hell:1.08,tempo:[[0,1],[1.6,.5],[3.0,1],[4.1,.5],[5.4,1],[9.4,.5]],
 da:async()=>{F.o={};F.m=await F.mg('naia',0,0,M);F.b=F.boss('sandgolem',0,Z);F.k=[[-7,1],[7,-1],[-6,-10],[6.5,-11]].map(([x,z])=>F.fe('mumie',x,z,{rot:0,hp:2600}));F.licht(0xffe0b0,[4,5,7],t=>1.2);F.licht(0x40c8ff,[0,3,-6],t=>1.6*F.stufe(1.4,2.4,t))},
 vor:t=>{F.lichtTakt(t);const b=F.b;for(const w of F.k)w.stunT=Math.max(w.stunT||0,.3);F.plan(F.o,t,[[.5,()=>b.spiel('Roar')],[.8,()=>F.m.fig.attack()],[T,()=>F.wirk(F.m,'leviathan',[0,.6,Z])],[2.9,()=>b.spiel('Hit')],[4.1,()=>b.spiel('Hit')],[5.3,()=>b.spiel('Attack')],[7.0,()=>b.spiel('Hit')],[9.75,()=>b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.1,kam:F.fahrt([[2.8,.4,-.2],[2.2,.5,-.9]],[[0,3.6,Z],[0,4.2,Z]],[72,66],{roll:[.05,0]})},
  b:{von:1.0,bis:2.2,kam:F.fahrt([[-1.0,.9,M+3.6],[-.6,1.0,M+2.8]],[[0,1.8,0],[0,2.2,-2]],[72,66],{hell:.72})},
  c:{von:1.6,bis:3.1,kam:F.fahrt([[-3.4,.35,1.4],[-2.6,.4,.6]],[[1.5,3.8,1],[0,3.6,Z]],[80,74],{hell:.6})},
  d:{von:2.9,bis:4.4,kam:F.fahrt([[8.6,1.0,2.6],[8.0,1.4,1.0]],[[0,3.4,Z],[0,3.8,Z]],72,{hell:.45})},
  e:{von:4.0,bis:5.5,kam:F.fahrt([[1.0,.4,Z+8],[.4,.5,Z+6.8]],[[0,3.6,Z],[0,3.8,Z]],[80,74],{hell:.4})},
  f:{von:5.3,bis:7.9,kam:u=>{const a=-1.2+1.6*u;return{pos:F.PB(Math.sin(a)*13,3.4+1.6*u,Z+Math.cos(a)*13),blick:F.PB(0,3.0,Z),fov:72,hell:.55}}},
  h:{von:9.4,bis:11.4,kam:F.fahrt([[-1.1,.7,M+3.8],[-.8,1.0,M+3.0]],[[0,2.8,Z],[0,2.8,Z]],[66,60],{hell:.62})}}})}
{const Z=-5,M=9,T=1.1;F.KI('ha_',{c:[F.c[0],F.c[1]+15.5],spieler:[0,M],warm:40,hell:1.0,tempo:[[0,1],[1.6,.6],[2.6,1],[8.6,.5]],
 da:async()=>{F.o={};F.m=await F.mg('orin',0,0,M);F.b=F.boss('skarabaeus',0,Z);F.licht(0xffe0b0,[4,5,7],t=>1.1);F.licht(0xffd060,[0,9,-14],t=>2.6*F.stufe(1.3,2.2,t))},
 vor:t=>{F.lichtTakt(t);const b=F.b;F.plan(F.o,t,[[.5,()=>b.spiel('Roar')],[.8,()=>F.m.fig.attack()],[T,()=>F.wirk(F.m,'himmelsauge',[0,.6,Z])],[2.3,()=>b.spiel('Hit')],[3.2,()=>b.spiel('Hit')],[4.4,()=>b.spiel('Attack')],[6.0,()=>b.spiel('Hit')],[8.9,()=>b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.1,kam:F.fahrt([[-1.0,.5,Z+6.2],[-.5,.6,Z+5.2]],[[0,2.0,Z],[0,2.4,Z]],[66,58],{hell:1.25})},
  b:{von:1.0,bis:2.4,kam:F.fahrt([[.6,.5,M+3.4],[.4,.7,M+2.6]],[[0,3.4,Z],[0,8.5,Z-10]],[70,78])},
  m:{von:1.4,bis:2.7,kam:F.fahrt([[0,.8,Z-4],[0,1.2,Z-5]],[[0,11.5,Z-13],[0,11.5,Z-13]],[74,52],{roll:[.1,0],hell:.7})},
  o:{von:2.0,bis:3.6,kam:F.fahrt([[-3.4,.7,Z+11],[-2.2,.5,Z+8.6]],[[0,5.8,Z-6],[0,6.4,Z-6]],[66,72],{roll:[.1,0],hell:.75})},
  d:{von:2.4,bis:4.0,kam:F.fahrt([[4.8,.5,Z+6.0],[4.2,.6,Z+5.2]],[[0,3.4,Z-1],[0,3.6,Z-1]],[72,66],{hell:.8})},
  e:{von:4.0,bis:6.4,kam:u=>{const a=.9-1.5*u;return{pos:F.PB(Math.sin(a)*8,.7+.8*u,Z+Math.cos(a)*8),blick:F.PB(0,4.6,Z-2),fov:80,hell:.8}}},
  h:{von:8.6,bis:10.8,kam:F.fahrt([[.9,.5,M-3.6],[.7,.6,M-3.2]],[[0,1.6,M],[0,1.8,M]],[52,46])},
  i:{von:8.6,bis:10.8,kam:F.fahrt([[-1,.8,M+4],[-.7,1.0,M+3]],[[0,4.4,Z],[0,3.6,Z]],[72,66])}}})}
return 'lv ha'

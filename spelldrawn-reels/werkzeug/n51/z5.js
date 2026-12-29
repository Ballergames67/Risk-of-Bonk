// Tor nach Walhall x Hrimgar (Sonnenfinsternis)
const c=F.c,Z=-9,M=10,T=1.2;const W=i=>g.G.sim.wesen.find(w=>w.s==='walhall'&&w.st===1+i);
F.KI('wh_',{c,spieler:[0,M],warm:40,hell:.96,tempo:[[0,1],[1.5,.6],[2.3,.45],[3.4,1],[6.0,.5],[7.2,1]],
 da:async()=>{F.o={};F.m=await F.mg('brann',0,0,M);F.b=F.boss('koloss',0,Z);F.licht(0xbfd8ff,[5,5,6],t=>1.0);F.licht(0xffc860,[0,6,3],t=>3*F.stufe(1.4,2.2,t))},
 vor:t=>{F.lichtTakt(t);const b=F.b;F.plan(F.o,t,[[.05,()=>b.spiel('Roar')],[.9,()=>F.m.fig.attack()],[T,()=>F.wirk(F.m,'walhall',[0,2.0,Z])],[2.0,()=>b.spiel('Idle',0)],[3.5,()=>b.spiel('Hit')],[4.2,()=>b.spiel('Attack')],[5.4,()=>b.spiel('Hit')],[6.2,()=>b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.1,kam:F.fahrt([[-3.4,.45,-2.6],[-2.6,.55,-3.6]],[[0,4.6,Z],[0,5.2,Z]],[74,66],{roll:[-.05,.02]})},
  b:{von:.7,bis:1.7,kam:F.fahrt([[-1.5,.5,6.9],[-1.1,.6,7.3]],[[-.1,1.2,M],[-.1,1.5,M]],[58,52])},
  c:{von:1.35,bis:2.9,kam:F.fahrt([[.5,.4,15.2],[.0,.7,13.4]],[[0,4.4,3],[0,4.9,3]],[74,78])},
  d:{von:2.1,bis:3.2,kam:F.fahrt([[.8,.4,-4.6],[.2,.5,-3.4]],[[0,4.4,3],[0,5.0,3]],[72,82])},
  f:{von:3.0,bis:4.6,kam:F.fahrt([[3.4,6.6,Z-5.5],[2.8,6.0,Z-4.6]],[[0,5.2,3],[0,4.8,1]],[62,66],{roll:[.05,-.03]})},
  e:{von:3.4,bis:5.4,kam:(u,t)=>{const a=-.9+1.5*u;return{pos:F.PB(Math.sin(a)*9.5,1.0+1.8*u,Z+Math.cos(a)*9.5),blick:F.PB(0,3.9,Z),fov:70}}},
  g:{von:5.4,bis:7.0,kam:F.fahrt([[3.6,.35,-3.4],[2.8,.4,-3.0]],[[0,4.4,Z],[0,3.0,Z]],[74,66],{roll:[.08,-.04]})},
  h:{von:6.4,bis:8.8,kam:F.fahrt([[-4.8,.6,-6.6],[-4.0,.8,-5.6]],[[0,4.6,3],[0,5.0,3]],[74,68])}}});
return 'wh'

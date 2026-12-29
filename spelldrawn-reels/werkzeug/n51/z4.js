// Zorn des Urdrachen x Hrodgrim (Polarnacht)
const c=F.c,Z=-6,M=12,T=1.2;const dz=t=>M-3.5-((t-T-.9)*19.17+1.5);
F.KI('dz_',{c,spieler:[0,M],warm:40,hell:1.08,tempo:[[0,1],[1.95,.45],[3.6,1]],
 da:async()=>{F.o={};F.m=await F.mg('kael',0,0,M);F.b=F.boss('frostriese',0,Z);F.licht(0xbfd8ff,[5,5,6],t=>1.2);F.licht(0xff5a1c,[0,9,6],t=>4*F.stufe(1.7,2.4,t)*(1-.6*F.stufe(4,6,t)))},
 vor:t=>{F.lichtTakt(t);F.plan(F.o,t,[[.05,()=>F.b.spiel('Roar')],[.9,()=>F.m.fig.attack()],[T,()=>F.wirk(F.m,'drachenzorn',[0,2.0,Z])],[2.75,()=>F.b.spiel('Hit')],[3.3,()=>F.b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.2,kam:F.fahrt([[2.8,.4,-.6],[2.2,.5,-1.4]],[[0,4.2,Z],[0,4.8,Z]],[74,66],{roll:[.06,0]})},
  c:{von:1.0,bis:2.6,kam:F.fahrt([[.9,.35,7.6],[.5,.45,8.4]],[[0,2.2,M],[0,5.6,M+2]],[60,80])},
  b:{von:2.0,bis:3.1,kam:F.fahrt([[.9,1.1,16.4],[.6,1.3,15.6]],[[0,4.6,Z],[0,3.4,Z]],[80,70])},
  d:{von:2.0,bis:3.2,kam:(u,t)=>{const z=dz(t);return{pos:F.PB(6.6,1.6,Math.max(-7.5,z-3.0+2*u)),blick:F.PB(0,5.6,z-.5),fov:80,roll:-.08}}},
  e:{von:2.1,bis:2.95,kam:F.fahrt([[2.6,6.4,Z-7],[2.2,6.0,Z-6.2]],[[0,5.4,Z+8],[0,5.0,Z+4]],[60,66])},
  f:{von:2.6,bis:3.5,kam:F.fahrt([[-3.4,.35,-.8],[-2.6,.4,-.2]],[[0,3.8,Z],[0,3.0,Z]],[72,66],{roll:[-.08,.04]})},
  g:{von:2.7,bis:4.0,kam:F.fahrt([[-6.4,.45,-2.0],[-5.4,.6,-3.0]],[[.5,5.4,Z+2],[0,3.8,Z]],[82,74],{roll:[.1,-.04]})},
  h:{von:3.9,bis:6.2,kam:F.fahrt([[-5.6,.7,9.4],[-5.0,.9,8.2]],[[-.3,2.8,Z],[-.3,2.4,Z]],[60,54])}}});
return 'dz'

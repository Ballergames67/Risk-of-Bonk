// Weltenbaum x Morl, Singularitaet x Veshra (Mine)
const c=F.c;
{const Z=-1.2,X=3.2,B=-5.5,U=-1.2,M=8,T=1.2;F.KI('wb_',{c,spieler:[2.4,M+1],warm:40,hell:.92,tempo:[[0,1],[1.3,.6],[3.2,1],[13.9,.6]],
 da:async()=>{F.o={};F.m=await F.mg('sylva',0,1.6,M);F.b=F.boss('waechter',X,Z);F.licht(0xffd9a0,[4,5,7],t=>1.2);F.licht(0xa8ffb0,[0,9,-6],t=>1.6*F.stufe(1.6,3,t))},
 vor:t=>{F.lichtTakt(t);const b=F.b;F.plan(F.o,t,[[.05,()=>b.spiel('Schrei')],[.9,()=>F.m.fig.attack()],[T,()=>{const p=F.m.fig.root.position,q=F.PB(U,.3,B);F.zauber('weltenbaum',[p.x,p.y+1.6,p.z-.4],q,3)}],[2.2,()=>b.spiel('Idle',0)],[2.8,()=>b.spiel('Hit')],[3.5,()=>b.spiel('Hit')],[4.4,()=>b.spiel('Attack')],[5.9,()=>b.spiel('Hit')],[14.55,()=>b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.2,kam:F.fahrt([[.8,.35,3.0],[1.3,.45,2.3]],[[X,2.6,Z],[X,3.0,Z]],[70,64])},
  b:{von:1.3,bis:2.5,kam:F.fahrt([[-.1,.2,-1.4],[-.4,.3,-1.9]],[[U,.5,B],[U,2.8,B]],[60,76],{hell:.42})},
  k:{von:1.6,bis:3.6,kam:u=>{const q=F.s3(u);return{pos:F.PB(-4.6+1.6*q,.8+5.2*q,3.0-1.2*q),blick:F.PB(U,1.2+6.6*q,B),fov:74,roll:.12-.2*q,hell:.45+.25*q}}},
  d:{von:2.5,bis:4.2,kam:F.fahrt([[5.6,.4,4.6],[5.1,.5,3.8]],[[1.5,2.8,-3.2],[1.5,3.1,-3.2]],[66,62])},
  e:{von:4.2,bis:6.6,kam:u=>{const a=.3+.55*u;return{pos:F.PB(X+Math.sin(a)*6.6,.6+.8*u,Z+Math.cos(a)*6.6),blick:F.PB(.7,4.2,-3.8),fov:78}}},
  f:{von:13.1,bis:15.9,kam:F.fahrt([[3.0,.8,M+4.4],[2.6,1.2,M+3.2]],[[.6,5.0,-4],[.4,6.2,-4]],[74,80])}}})}
{const Z=-3,M=9,T=1.1;F.KI('sg_',{c,spieler:[0,M+1],warm:40,hell:.8,tempo:[[0,1],[1.4,.5],[2.4,1],[5.5,.4],[6.9,.8]],
 da:async()=>{F.o={};F.m=await F.mg('corvin',0,0,M);F.b=F.boss('witwe',1.8,Z-3.4,{rot:.1});F.k=[['skorpion',-3,-1],['skorpion',3.4,0],['skorpion',-4.5,-5],['skorpion',5.2,-4],['skorpion',-1.5,1.6]].map(([k,x,z])=>{try{return F.fe(k,x,z,{rot:0,hp:900})}catch(e){return null}});F.licht(0xffd9a0,[4,5,7],t=>1.1);F.licht(0xff2a50,[0,5,-3],t=>1.8*F.stufe(1.5,2.2,t))},
 vor:t=>{F.lichtTakt(t);const b=F.b;F.plan(F.o,t,[[.05,()=>b.spiel('Schrei')],[.8,()=>F.m.fig.attack()],[T,()=>F.wirk(F.m,'singularitaet',[0,.4,Z])],[2.2,()=>b.spiel('Hit')],[3.2,()=>b.spiel('Hit')],[4.2,()=>b.spiel('Idle',0)],[6.06,()=>b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.1,kam:F.fahrt([[.2,.4,-1.4],[.6,.5,-2.0]],[[1.8,1.8,Z-3.4],[1.8,2.0,Z-3.4]],[70,62])},
  b:{von:1.0,bis:2.4,kam:F.fahrt([[-.8,.9,M+3.2],[-.5,1.1,M+2.4]],[[0,2.4,Z],[0,2.6,Z]],[72,64])},
  d:{von:1.8,bis:4.4,kam:u=>{const a=-.8+1.7*u;return{pos:F.PB(Math.sin(a)*(8.5-2*u),1.2+1.4*u,Z+Math.cos(a)*(8.5-2*u)),blick:F.PB(0,2.7,Z),fov:66,roll:.25*u}}},
  e:{von:3.4,bis:5.8,kam:F.fahrt([[0,2.0,Z+7.8],[0,2.3,Z+4.9]],[[0,2.6,Z],[0,2.6,Z]],[60,84],{rein:1})},
  f:{von:5.4,bis:6.9,kam:F.fahrt([[-1.0,.7,M+3.6],[-1.0,.7,M+4.0]],[[0,2.6,Z],[0,2.8,Z]],[64,72],{hell:.55})},
  g:{von:5.6,bis:6.8,kam:F.fahrt([[-2.6,.4,Z+7.4],[-2.2,.4,Z+8.2]],[[1.4,2.4,Z-2.4],[1.6,1.9,Z-2.8]],[66,70],{hell:.5})},
  h:{von:6.9,bis:8.6,kam:F.fahrt([[.8,.5,M-3.2],[.7,.6,M-3.0]],[[0,1.6,M],[0,1.7,M]],[50,46])}}})}
return 'wb sg'

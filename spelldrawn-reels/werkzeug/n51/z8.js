// Weltenstille x Vharok, Urknall x Azgoroth (Hoelle)
const c=F.c;
{const Z=-3,M=7,T=1.35;const H=[1.35,6.35];
F.KI('ws_',{c,spieler:[0,M],warm:40,hell:1.55,tempo:[[0,1],[1.1,.5],[1.9,1],[6.1,.4],[7.4,1]],
 da:async()=>{F.o={};F.m=await F.mg('niva',0,0,M);F.b=F.boss('glutritter',0,Z);F.b.frei=1;F.licht(0xffe4cc,[3,4,8.5],t=>2.4);F.licht(0x9fd4ff,[-4,3,-2],t=>2.2);F.licht(0x90d8ff,[-3,7,3],t=>2.4*F.stufe(1.35,1.7,t)*(1-F.stufe(6.35,6.5,t)))},
 vor:(t,i,dt)=>{F.lichtTakt(t);const b=F.b,p=b.p;const still=t>H[0]+.12&&t<H[1];p.c.mixer.timeScale=still?0:1;{const u=F.stufe(-.3,1.45,t);const q=F.PB(0,0,Z-4+11.4*u-5.4*F.stufe(6.42,6.95,t));p.r.position.set(...q)}
  F.plan(F.o,t,[[.05,()=>b.spiel(p.c.actions.Lauf?'Lauf':'Move',0)],[.95,()=>b.spiel('Attack',1,.12)],[1.0,()=>F.m.fig.attack()],[T,()=>F.wirk(F.m,'weltenstille',[0,1.6,Z])],[2.0,()=>{for(let k=0;k<14;k++)F.o.t=0}],[6.4,()=>b.spiel('Hit')],[6.75,()=>b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.3,kam:F.fahrt([[1.3,.35,6.6],[1.0,.45,7.6]],[[0,1.9,Z-4],[0,2.0,3.2]],[50,66])},
  b:{von:.8,bis:1.8,kam:F.fahrt([[-1.0,.5,M-2.4],[-.7,.6,M-2.2]],[[0,1.4,M],[0,1.6,M]],[56,52])},
  o:{von:1.5,bis:5.2,kam:u=>{const a=.25+F.s3(u)*Math.PI*1.25;return{pos:F.PB(Math.sin(a)*5.4,.7+1.0*Math.sin(u*3),4.2+Math.cos(a)*5.4),blick:F.PB(0,1.7,3.6),fov:66}},w:.4},
  n:{von:3.0,bis:4.6,kam:F.fahrt([[1.9,1.5,6.9],[1.3,1.8,6.6]],[[0,2.2,4.2],[0,2.5,4.2]],[46,38]),w:.3},
  s:{von:6.1,bis:7.6,kam:F.fahrt([[-4.2,.5,6.4],[-5.0,.6,7.0]],[[0,1.7,4.8],[0,1.5,.6]],[62,72])},
  h:{von:6.9,bis:9.0,kam:F.fahrt([[.9,.5,M-3.0],[.7,.6,M-2.8]],[[0,1.5,M],[0,1.6,M]],[54,48])}}})}
{const Z=-6,M=12,T=1.1;F.KI('uk_',{c,spieler:[0,M],warm:40,hell:1.05,tempo:[[0,1],[2.5,.6],[2.95,.4],[4.0,1]],
 da:async()=>{F.o={};F.m=await F.mg('aldren',0,0,M);F.b=F.boss('azgor',0,Z);F.licht(0xffd8b0,[4,5,7],t=>1.1);F.licht(0xb090ff,[0,8,-4],t=>3*F.stufe(2.9,3.3,t))},
 vor:t=>{F.lichtTakt(t);const b=F.b;for(const f of g.G.view.runeFX.live)if(f.id==='urknall'&&f.z?.l?.set){const[x,y,z]=[.21,2.1,.13],c=Math.cos,s=Math.sin;f.z.l.set(s(x)*c(y)*c(z)+c(x)*s(y)*s(z),c(x)*s(y)*c(z)-s(x)*c(y)*s(z),c(x)*c(y)*s(z)+s(x)*s(y)*c(z),c(x)*c(y)*c(z)-s(x)*s(y)*s(z))}F.plan(F.o,t,[[.05,()=>b.spiel('Schrei')],[.8,()=>F.m.fig.attack()],[T,()=>F.wirk(F.m,'urknall',[0,.6,Z+2])],[3.0,()=>b.spiel('Hit')],[4.4,()=>b.spiel('Hit')],[5.6,()=>b.spiel('Attack')],[8.4,()=>b.spiel('Death')]])},
 kl:{a:{von:.1,bis:1.1,kam:F.fahrt([[2.8,.4,.8],[2.2,.5,0]],[[0,4.8,Z],[0,5.6,Z]],[78,70],{roll:[.05,0]})},
  b:{von:1.0,bis:2.9,kam:F.fahrt([[-.9,.9,M+3.6],[-.6,1.0,M+2.6]],[[0,3.4,Z],[0,3.4,Z+2]],[70,58],{hell:.62})},
  d:{von:1.8,bis:3.0,kam:F.fahrt([[-5.5,1.0,Z+8],[-4.0,1.6,Z+6]],[[0,3.4,Z+2],[0,3.4,Z+2]],[70,60],{roll:[0,.2],hell:.42})},
  e:{von:2.85,bis:4.1,kam:F.fahrt([[.6,.6,M+1.6],[.6,.8,M+3.4]],[[0,3.4,Z+2],[0,4.4,Z]],[70,84],{hell:.7})},
  f:{von:3.6,bis:6.2,kam:u=>{const a=-.9+1.5*u;return{pos:F.PB(Math.sin(a)*10.5,.6+.9*u,Z+Math.cos(a)*10.5),blick:F.PB(0,6.2,Z),fov:78,hell:.95}}},
  g:{von:5.4,bis:7.0,kam:F.fahrt([[.4,.4,Z+7.4],[.2,.4,Z+6.6]],[[0,7,Z],[0,8,Z]],[84,88],{roll:[-.1,.1]})},
  h:{von:7.6,bis:10,kam:F.fahrt([[-1.1,.4,M+3.6],[-.8,.6,M+2.6]],[[0,6.2,Z],[0,6.8,Z]],[78,72])}}})}
return 'ws uk'

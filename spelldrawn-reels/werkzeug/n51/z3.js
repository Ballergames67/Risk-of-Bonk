// Klingenthron x Eichbart (Gewitter)
const c=F.c,Z=-4.6,M=7.2;
F.KI('kt_',{c,spieler:[0,M],warm:40,hell:1.12,tempo:[[0,1],[1.8,.5],[2.9,1],[7.4,.45],[8.9,.8]],
 da:async()=>{F.o={};F.m=await F.mg('tiko',0,0,M);F.b=F.boss('orc',0,Z);F.licht(0xffe0c0,[4,3,9],t=>1.5);F.licht(0xff3018,[0,7,14],t=>2.6*F.stufe(1.9,2.6,t));F.licht(0xbcd4ff,[-6,9,-8],t=>(t>.55&&t<.62||t>.72&&t<.9||t>4.2&&t<4.3||t>7.6&&t<7.7)?5:.8)},
 vor:t=>{F.lichtTakt(t);F.plan(F.o,t,[[.05,()=>F.b.spiel('Schrei')],[.75,()=>F.m.fig.attack()],[1.0,()=>F.wirk(F.m,'klingenthron',[0,2.4,Z])],[2.3,()=>F.b.spiel('Hit')],[2.9,()=>F.b.spiel('Attack_Konter')],[5.0,()=>F.b.spiel('Taumel')],[7.2,()=>F.b.spiel('Idle',0)],[8.14,()=>{F.b.spiel('Death');F.b.p.c.mixer.timeScale=1.55}]])},
 kl:{a:{von:.15,bis:1.3,kam:F.fahrt([[2.6,.5,1.6],[2.0,.6,.9]],[[0,5.0,Z],[0,5.6,Z]],[74,66],{roll:[.05,.0]})},
  b:{von:1.0,bis:2.8,kam:F.fahrt([[-.9,.35,3.6],[.3,.45,3.0]],[[0,2.0,M],[0,3.6,M+1]],[62,76])},
  c:{von:2.0,bis:3.6,kam:F.fahrt([[1.6,2.1,12.6],[.6,2.6,11.6]],[[0,2.6,0],[0,3.0,Z]],[70,64])},
  d:{von:3.0,bis:5.0,kam:F.fahrt([[-5.2,.6,-1.4],[-4.2,.8,.4]],[[0,3.6,Z],[0,3.8,Z]],70)},
  e:{von:4.2,bis:5.6,kam:F.fahrt([[1.2,4.0,10.4],[.3,4.1,-.6]],[[0,3.6,Z],[0,4.0,Z]],[66,84],{rein:1,roll:[.12,-.1]})},
  f:{von:5.0,bis:6.3,kam:F.fahrt([[5.6,.5,1.6],[4.4,.7,.4]],[[0,4.2,Z],[0,4.4,Z]],66,{roll:[-.12,.05]})},
  h:{von:7.4,bis:8.4,kam:F.fahrt([[-2.8,.3,1.4],[-2.4,.3,1.0]],[[0,8.5,Z],[0,4.6,Z]],[80,72])},
  i:{von:8.0,bis:10.2,kam:F.fahrt([[.7,.6,11.4],[.5,.8,10.6]],[[.1,3.6,Z],[.1,3.0,Z]],[60,56])}}});
return 'kt'

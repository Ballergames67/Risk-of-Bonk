// Ebene 2: Groessen, Auftritt, Eis-ASMR, Lawine
const c=F.c;F.GR('gr2_','kael',[['polarfuchs'],['frostwolf'],['frostritter'],['frostriese'],['koloss',null,6]],{c:[F.c[0]-6.5,F.c[1]-3]});F.EN('en2_','koloss','Roar',7.5,{f:0x7ab8ff});
// Eissarg auf drei Woelfe: ganz nah, ganz langsam
F.KI('eis_',{c,spieler:[0,8],warm:40,hell:.44,frost:1,tempo:[[0,1],[.75,.5],[1.6,1],[3.55,.3],[4.6,1]],
 da:async()=>{F.o={};F.m=await F.mg('niva',0,0,6);F.w=[[-1.9,-.6,.3],[0,-1.6,0],[2.0,-.4,-.35]].map(([x,z,r])=>F.fe('frostwolf',x,z,{rot:r,hp:60}));F.licht(0xcfe6ff,[-4,5,6],t=>.55);F.licht(0x6ab8ff,[3,3,-6],t=>1.3)},
 vor:t=>{F.lichtTakt(t);for(const w of F.w)w.stunT=Math.max(w.stunT||0,.3);F.plan(F.o,t,[[.55,()=>F.m.fig.attack()],[.7,()=>F.wirk(F.m,'eissarg',[0,.8,-1.6])],[.85,()=>F.wirk(F.m,'eissarg',[-1.9,.8,-.6])],[1.0,()=>F.wirk(F.m,'eissarg',[2.0,.8,-.4])]])},
 kl:{a:{von:.1,bis:1.6,kam:F.fahrt([[.9,.5,3.0],[.4,.6,2.2]],[[0,.8,-1.6],[0,.9,-1.6]],[56,50])},b:{von:1.4,bis:3.0,kam:F.fahrt([[-1.0,.9,.9],[1.4,1.0,.8]],[[-.2,.9,-1.6],[.1,.9,-1.6]],[46,46])},c:{von:3.45,bis:4.9,kam:F.fahrt([[.5,.55,2.2],[.2,.7,1.6]],[[0,.9,-1.6],[0,1.0,-1.6]],[54,58],{hell:.42})},d:{von:3.45,bis:4.9,kam:F.fahrt([[4.6,1.8,3.4],[3.8,1.5,3.2]],[[0,.8,-.8],[0,.8,-.8]],[52,48],{hell:.42})}}});
// Lawine: der Freund sagt "watch this"
F.KI('law_',{c:[F.c[0]-6.5,F.c[1]+3],spieler:[0,9],warm:40,hell:1.12,tempo:[[0,1],[2.3,.5],[3.2,1]],
 da:async()=>{F.o={};F.m=await F.mg('brann',0,-.75,7);F.m2=await F.mg('niva',0,.75,7.3);F.w=[[-2.4,-3],[.2,-4.5],[2.6,-3.4],[-1,-7],[2,-8],[-3.4,-8]].map(([x,z])=>F.fe('frostwolf',x,z,{rot:0,hp:400}));F.licht(0xffe6c8,[4,5,7],t=>1.5)},
 vor:t=>{F.lichtTakt(t);if(t<2.2)for(const w of F.w)w.stunT=Math.max(w.stunT||0,.2);F.plan(F.o,t,[[1.3,()=>F.m.fig.attack()],[1.55,()=>{F.wirk(F.m,'lawine',[0,.6,-6])}],[2.0,()=>F.m.fig.attack()],[2.2,()=>F.wirk(F.m,'lawine',[1.5,.6,-6])]])},
 kl:{a:{von:.1,bis:1.6,kam:F.fahrt([[.1,1.0,2.7],[.1,1.05,3.1]],[[0,1.15,7],[0,1.2,7]],[56,54])},b:{von:1.5,bis:3.6,kam:F.fahrt([[.4,1.6,12.5],[.2,1.9,12.0]],[[0,1.2,0],[0,1.0,-3]],[62,66])},c:{von:1.7,bis:3.2,kam:F.fahrt([[.6,.35,-6.6],[.3,.45,-6.2]],[[0,1.4,5],[0,1.6,4]],[70,76])},d:{von:3.2,bis:5.2,kam:F.fahrt([[.5,1.0,3.0],[.3,1.05,3.4]],[[0,1.15,7],[0,1.2,7]],[56,52])}}});
return 'zz2'

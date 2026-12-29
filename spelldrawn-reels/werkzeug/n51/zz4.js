// Ebene 4: Groessen, Auftritt, 100 Skarabaeen gegen einen Wirbelsturm
const c=F.c;F.GR('gr4_','naia',[['skarabaeus_klein'],['wuestenkobra'],['mumie'],['grabwaechter'],['sandgolem',null,5],['skarabaeus',null,6]]);F.EN('en4_','skarabaeus','Roar',5,{f:0xffb040,d:1.7,t:1.0});
F.KI('hun_',{c,spieler:[0,9],warm:40,hell:1.12,tempo:[[0,1],[4.3,.55],[5.2,1]],
 da:async()=>{F.o={};F.m=await F.mg('orin',0,0,6.5);F.w=[];for(let i=0;i<100;i++){const a=i*2.399,r=1.2+.92*Math.sqrt(i)*1.12;const x=Math.sin(a)*r,z=-6+Math.cos(a)*r*.9;F.w.push(F.fe('skarabaeus_klein',x,z,{rot:.3*Math.sin(i),hp:300,radius:.3}))}F.licht(0xffe0b0,[4,5,7],t=>1.4)},
 vor:t=>{F.lichtTakt(t);if(t<1.2)for(const w of F.w)w.stunT=Math.max(w.stunT||0,.2);F.plan(F.o,t,[[2.3,()=>F.m.fig.attack()],[2.55,()=>F.wirk(F.m,'wirbelsturm',[0,.6,-3])],[3.4,()=>F.m.fig.attack()],[3.6,()=>F.wirk(F.m,'wirbelsturm',[1.5,.6,-5])]])},
 kl:{a:{von:.1,bis:1.4,kam:F.fahrt([[1.4,.3,-1.0],[.9,.35,-.2]],[[0,.5,-6],[0,.5,-6]],[62,58])},b:{von:1.2,bis:2.6,kam:F.fahrt([[0,8.5,3.5],[0,6.2,6.5]],[[0,0,-5],[0,.4,-4]],[62,60])},c:{von:2.2,bis:4.4,kam:F.fahrt([[.8,1.1,10.4],[.5,1.4,10.0]],[[0,1.2,-2],[0,2.4,-4]],[62,68])},d:{von:3.6,bis:5.6,kam:F.fahrt([[-7.6,1.9,3.4],[-6.6,2.3,4.0]],[[0,2.4,-4],[0,2.8,-4]],[72,68],{hell:.85})},e:{von:5.4,bis:7.4,kam:F.fahrt([[1.6,1.2,2.6],[1.2,1.25,3.0]],[[0,1.3,6.5],[0,1.3,6.5]],[50,46])}}});
return 'zz4'

// Ebene 1: Thron der tausend Klingen x Eichbart, Blutmond x Grimmhauer
const c=F.c;F.leer1=1;
F.bossHalt=(e,on=true)=>{if(on)e.stunT=Math.max(e.stunT||0,.4)};
F.KI('k1_',{c,spieler:[0,30],warm:30,hell:1.12,tempo:[[0,.5],[1.4,.5]],da:async()=>{F.m=await F.mg('tiko',0,0,7.2);F.b=F.fe('orc',0,-3.4,{rot:0});F.richt(0xffd9b0,1.4,[3,4,7]);F.wz=0},
 vor:t=>{if(t>.35&&!F.wz){F.wz=1;F.m.fig.attack()}if(t>.75&&F.wz===1){F.wz=2;F.wirk(F.m,'klingenthron',[0,2,-3.4])}F.bossHalt(F.b,t<8)},
 kl:{a:{von:0,bis:8.6,kam:u=>({pos:F.PB(2.6-1.2*u,1.0,12.2),blick:F.PB(-.2,3.0,-1),fov:64})},b:{von:0,bis:8.6,kam:u=>({pos:F.PB(-4.6,.5,2.6),blick:F.PB(0,2.8,-3.4),fov:74})},c:{von:0,bis:8.6,kam:u=>({pos:F.PB(1.6,1.2,2.4),blick:F.PB(0,2.6,7.4),fov:76})}}});
F.KI('k2_',{c,spieler:[0,30],warm:30,hell:1.0,tempo:[[0,.5]],da:async()=>{F.m=await F.mg('vesper',0,0,6.4);F.b=F.fe('keiler',0,-2.6,{rot:0});F.wz=0},
 vor:t=>{if(t>.35&&!F.wz){F.wz=1;F.m.fig.attack()}if(t>.75&&F.wz===1){F.wz=2;F.wirk(F.m,'blutmond',[0,1.5,-2.6])}F.bossHalt(F.b,1)},
 kl:{a:{von:0,bis:7,kam:u=>({pos:F.PB(2.2,.6,10.6),blick:F.PB(0,3.8,-2),fov:72})},b:{von:0,bis:7,kam:u=>({pos:F.PB(-3.4,.35,1.4),blick:F.PB(0,1.4,-2.6),fov:70})},c:{von:0,bis:7,kam:u=>({pos:F.PB(0,.5,1.2),blick:F.PB(0,6,-30),fov:78})}}});
return Object.keys(F.SZ).filter(k=>/^k/.test(k))

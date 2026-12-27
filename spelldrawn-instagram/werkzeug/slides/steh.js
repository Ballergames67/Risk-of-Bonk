// Standbilder: F.stell(name) baut die Szene, F.vorw(i) geht bis Bild i, F.foto(k) = Bild, F.maske(k) = [schwarz, weiss] nur mit Boss
F.stell=async n=>{const o=F.SZ[n];F.so=o;F.si=-1;F.sK=await F.bau(o);return n};
F.vorw=i=>{while(F.si<i){F.si++;F.schritt(F.so,F.si,F.sK(0))}return F.si};
F.kam=(a,l,fov,hell)=>({pos:F.PB(...a),blick:F.PB(...l),fov,hell:hell||F.so.hell});
F.maske=k=>{const s=g.scene,z=[],R=F.d.r;for(const o of s.children)if(o!==R&&!o.isLight&&o.visible&&o!==g.rig.dolly){let L=false;o.traverse(q=>{if(q.isLight)L=true});if(!L||o.isGroup||o.isMesh){z.push(o);o.visible=false}}
 const bg=s.background,fg=s.fog,P=g.post.render,out=[];s.fog=null;g.post.render=()=>{g.renderer.setRenderTarget(null);g.renderer.render(s,F.cam)};
 try{for(const c of [0,0xffffff]){s.background=new THREE.Color(c);out.push(F.bild(k,{png:true}))}}finally{g.post.render=P;s.background=bg;s.fog=fg;z.forEach(o=>o.visible=true)}return out};
return 'ok'

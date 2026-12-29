const T=g.THREE||window.THREE||F.THREE;const c=F.c,o=[];const S=g.scene||g.G.scene||F.scene;
if(!T||!S)return 'kein '+!!T+!!S+' '+Object.keys(F).join(',').slice(0,900);
const rc=new T.Raycaster();const BAD=new Set(),M=[];S.traverseVisible(q=>{if(q.isMesh&&!q.isSkinnedMesh&&q.geometry?.attributes?.position)M.push(q)});const D=(x,y,z,dx,dy,dz)=>{rc.set(new T.Vector3(c[0]+x,.6+y,c[1]+z),new T.Vector3(dx,dy,dz));rc.far=80;const h=M.flatMap(m=>{try{return rc.intersectObject(m,false)}catch(e){BAD.add(m.name||m.parent?.name||'?');return[]}}).sort((a,b)=>a.distance-b.distance).filter(q=>q.object.visible&&q.distance>.3)[0];return h?h.distance.toFixed(0):'-'};
for(let z=-16;z<=60;z+=4)o.push(z+': hoch '+[-6,0,6].map(x=>D(x,1.2,z,0,1,0)).join(' ')+' | links/rechts bei 13m '+D(0,13,z,-1,0,0)+' '+D(0,13,z,1,0,0)+' | bei 2m '+D(0,2,z,-1,0,0)+' '+D(0,2,z,1,0,0));
return o.join('\n')+' OHNE '+BAD.size+' '+[...BAD].join(',').slice(0,500)

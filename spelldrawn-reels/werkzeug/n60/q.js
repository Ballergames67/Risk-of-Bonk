const v=[...g.G.view.enemies.values()][0],e=g.G.sim.enemies[0];
return {v:Object.keys(v),e:e&&{key:e.key,x:e.x,y:e.y,z:e.z,rot:e.rot,s:e.scale},root:v&&{s:(v.root||v.g||{}).scale,p:(v.root||v.g||{}).position},bosse:Object.entries(g.G.sim.constructor.ENEMIES||{}).length}

// spec.cjs: liest Kameras und Zeitlupe aus den Szenendateien (n51/z*.js) -> n60/spec.json
const fs=require('fs'),D=__dirname+'/../n51/';const S={};
const F=new Proxy({SZ:{},c:[0,0],SKINS:[],KI:(n,o)=>{S[n]={tempo:o.tempo||[[0,1]],kl:Object.fromEntries(Object.entries(o.kl).map(([k,v])=>[k,[v.von,v.bis]]))}}},{get:(t,k)=>k in t?t[k]:(()=>()=>({}))});
const g=new Proxy(function(){},{get:(t,k)=>k===Symbol.toPrimitive?()=>0:g,apply:()=>g});
for(const f of fs.readdirSync(D).filter(f=>/^(nah|z+\d+).*\.js$/.test(f)&&f!=='z1.js'))try{new Function('F','g','window',fs.readFileSync(D+f,'utf8'))(F,g,{})}catch(e){console.log(f,e.message)}
fs.writeFileSync(__dirname+'/spec.json',JSON.stringify(S));console.log(Object.keys(S).join(' '));

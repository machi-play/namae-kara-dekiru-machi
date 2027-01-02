// node count.js a.html b.html N seed : the gate's towns (same names, months, modes); layout only; tree plots that differ between a and b, and forest towns
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [A,B,NN,SEED]=process.argv.slice(2);
const K=process.env.K||'一壱三朔斗彗月星陽翔結愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直美奈子太郎滝湖鯨凪珠井雪冬虹七雨山川海花';let s=+SEED||7;const R=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};
const towns=[];for(let t=0;t<+NN;t++){const two=R()<.25,n=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)],m=1+Math.floor(R()*12),bd=`2000-${String(m).padStart(2,'0')}-01`,n2=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)];towns.push([n,bd,two,n2])}
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const res={};
for(const F of [A,B]){let h=fs.readFileSync(F,'utf8');const a="renderSaved();setMode('one');";if(h.split(a).length!==2)throw 'anchor';
 h=h.replace(a,a+"window.__lay=(n,b,two,n2)=>{const t=makeTown(two?'two':'one',n,b,two?n2:undefined,two?'2000-07-01':undefined);const L=layout(t);return {forest:t.fx.has('forest'),season:t.season,trees:L.all.filter(c=>c.t==='grass'&&c.o?.k==='t').map(c=>c.i+','+c.j)}};");
 const P=F.replace(/\.html$/,'_cnt.html');fs.writeFileSync(P,h);const p=await b.newPage();
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+P,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__lay,null,{timeout:0,polling:1000});
 res[F]=await p.evaluate(T=>T.map(([n,bd,two,n2])=>window.__lay(n,bd,two,n2)),towns);await p.close()}
let tot=0,nf=0;towns.forEach((t,k)=>{const x=res[A][k],y=res[B][k],sx=new Set(x.trees),sy=new Set(y.trees),add=y.trees.filter(c=>!sx.has(c)),rem=x.trees.filter(c=>!sy.has(c));if(x.forest)nf++;tot+=add.length+rem.length;if(x.forest||add.length||rem.length)console.log(t[0],t[1],t[2]?'two '+t[3]:'',x.forest?'forest':'',x.season,'trees',x.trees.length,'+'+add.length,'-'+rem.length,add.join(' '))});
console.log('towns',towns.length,'forest',nf,'plots changed',tot);await b.close()})();

// node pd_dist.js NAME : full-view screenshots of every variant x season + screen points of each kind of cell -> dist/*.png, dist/pts.json
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';const NAME=process.argv[2]||'花田';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:760}});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
fs.mkdirSync('/home/user/proposals/paddy/dist',{recursive:true});const PF=`/home/user/proposals/paddy/dist/pts_${NAME}.json`,P=fs.existsSync(PF)?JSON.parse(fs.readFileSync(PF)):{};
for(const v of (process.env.VS||'0,1,2,3,4,5').split(',').map(Number))for(const s of (process.env.SS||'春,夏,秋,冬').split(',')){await p.goto(`file:///home/user/proposals/paddy/index.html?v=${v}&cam=all&s=${encodeURIComponent(s)}&n=${encodeURIComponent(NAME)}`);
 await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__pdCells,null,{timeout:90000});await p.waitForTimeout(2500);
 await p.evaluate(()=>{document.getElementById('pdp').open=false;window.__cam()});await p.waitForTimeout(1500);
 const f=`${NAME}_v${v}_${s}`;await p.locator('#fig').screenshot({path:`/home/user/proposals/paddy/dist/${f}.png`});P[f]=await p.evaluate(()=>window.__cellPts());console.log(f)}
fs.writeFileSync(`/home/user/proposals/paddy/dist/pts_${NAME}.json`,JSON.stringify(P));await b.close()})();

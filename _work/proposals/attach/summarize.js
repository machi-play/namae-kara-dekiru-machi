#!/usr/bin/env node
/* Groups detect_floating.js results by where the parts are made and prints them with the code there.
   usage: node summarize.js --html APP.html [--what float|near|zf|pierce|sink|all] [--ctx 140] [--min 1] OUT1.json OUT2.json … */
const fs=require('fs');const A={what:'all',ctx:'140'},F=[];for(let i=2;i<process.argv.length;i++){const a=process.argv[i];if(a.startsWith('--'))A[a.slice(2)]=process.argv[++i];else F.push(a)}
const src=fs.readFileSync(A.html,'utf8').split('\n');
/* the helpers every part goes through say nothing about where it is made: put, box/cyl/cone, and the detector's own mesh class */
const HL=new Set();src.forEach((l,i)=>{if(l.includes('const put=(g,c,o={},cast=true,recv=true)=>')||l.includes('const box=(w,h,d,x,y,z,c,o,ry=0,cast=true,rx=0,rz=0)=>put(')||l.includes('const cyl=(rt,rb,h,s,x,y,z,c,o,cast=true)=>put(')||l.includes('const cone=(r,h,s,x,y,z,c,o,ry=0)=>put(')||l.includes("THREE=await import('three');"))HL.add(i+1)});
const fr=s=>(s||'').split('<').filter(f=>f&&f!=='?'&&!HL.has(+f.split(':')[0]));
const site=(s,n=2)=>fr(s).slice(0,n).join('<');
const code=(f,ctx=+A.ctx)=>{if(!f)return '';const [l,c]=f.split(':').map(Number),L=src[l-1]||'';return L.slice(Math.max(0,c-1-Math.floor(ctx/3)),c-1)+'«'+L.slice(c-1,c-1+ctx)};
const towns=[];F.forEach(f=>JSON.parse(fs.readFileSync(f,'utf8')).towns.forEach(t=>towns.push(t)));
const P=console.log,W=A.what,med=a=>{a=a.slice().sort((x,y)=>x-y);return a[a.length>>1]};
P('towns',towns.length,'errors',towns.filter(t=>t.err).map(t=>t.id).join(', ')||'none');
const group=(rows,key)=>{const M=new Map();rows.forEach(r=>{const k=key(r);let e=M.get(k);if(!e){e={k,L:[],T:new Set()};M.set(k,e)}e.L.push(r);e.T.add(r.town)});return [...M.values()]};
if(W==='float'||W==='all'){const rows=[];towns.forEach(t=>(t.findings||[]).forEach(f=>rows.push(Object.assign({town:t.id},f))));
  const G=group(rows,r=>[r.fx?'FX:'+r.fx:'',r.dyn?'DYN':'',r.proxy?'PROXY':'',site(r.sk[0]),r.ud.split(' | ')[0].slice(0,50)].join(' · '));
  G.sort((a,b)=>b.T.size-a.T.size||b.L.length-a.L.length);P('\n===== FLOATING: '+rows.length+' findings in '+G.length+' groups =====');
  G.filter(g=>g.L.length>=+(A.min||1)).forEach(g=>{const gaps=g.L.filter(r=>r.gap!=null).map(r=>r.gap),r=g.L.reduce((a,b)=>(b.gap||9)<(a.gap||9)?a:b),x=g.L[0];
    P(`\n[${g.L.length} in ${g.T.size} towns] ${g.k}\n   gap ${gaps.length?Math.min(...gaps)+' / '+med(gaps)+' / '+Math.max(...gaps):'none near'}${gaps.length<g.L.length?' ('+(g.L.length-gaps.length)+' with nothing within .25)':''}  size ${x.size.join('x')} isl ${x.isl} tris ${x.tris} cols ${x.cols}\n   e.g. ${x.town} at ${x.bb.slice(0,3).join(',')} gv ${JSON.stringify(x.gv)} lm ${x.lm||'-'} cell ${x.cell.slice(0,70)}\n   to ${x.to?x.to.col+' '+(x.to.gnd?'GROUND ':'')+x.to.ud.slice(0,40)+' @'+site(x.to.sk):'-'}\n   towns ${[...g.T].slice(0,6).join(' ; ')}`);
    fr(x.sk[0]).slice(0,A.frames?+A.frames:3).forEach(f=>P('   '+f+'  '+code(f)));if(x.to&&x.to.sk&&!A.frames)P('   TO '+fr(x.to.sk)[0]+'  '+code(fr(x.to.sk)[0],90))})}
const pairs=(name,field,val,fmt,keyx)=>{const rows=[];towns.forEach(t=>(t[field]||[]).forEach(f=>rows.push(Object.assign({town:t.id},f))));
  const G=group(rows,r=>[r.kind||'',site((r.a||r.obj).sk),(r.obj&&r.obj.ud||'').slice(0,40),'→',site((r.b||r.box||r.on).sk),keyx?keyx(r):''].join(' · '));
  G.sort((a,b)=>b.T.size-a.T.size||b.L.length-a.L.length);P('\n===== '+name+': '+rows.length+' rows in '+G.length+' groups =====');
  G.filter(g=>g.L.length>=+(A.min||1)).forEach(g=>{const v=g.L.map(val),x=g.L.reduce((a,b)=>Math.abs(val(b))>Math.abs(val(a))?b:a),n=g.L.reduce((a,b)=>a+(b.cnt||b.n||1),0);
    P(`\n[${n} in ${g.T.size} towns] ${g.k}\n   ${fmt} ${Math.min(...v)} / ${med(v)} / ${Math.max(...v)}  e.g. ${x.town} at ${(x.at||x.a.bb.slice(0,3)).join(',')} lm ${x.lm||'-'} cell ${(x.cell||'').slice(0,60)}\n   ${JSON.stringify(Object.assign({},x,{a:undefined,b:undefined,obj:undefined,box:undefined,on:undefined,cell:undefined,town:undefined,lm:undefined,at:undefined})).slice(0,200)}\n   cols ${(x.a||x.obj).col} → ${(x.b||x.box||x.on).col}  sizes ${JSON.stringify((x.obj||x.a).size||(x.a&&x.a.bb)||'')} → ${JSON.stringify((x.box||x.b||x.on).size||(x.b&&x.b.bb)||'')}\n   towns ${[...g.T].slice(0,5).join(' ; ')}`);
    fr((x.a||x.obj).sk).slice(0,2).forEach(f=>P('   A '+f+'  '+code(f)));fr((x.b||x.box||x.on).sk).slice(0,2).forEach(f=>P('   B '+f+'  '+code(f)))})};
if(W==='near'||W==='all')pairs('NEAR MISSES (air gap between two facing parts)','near',r=>r.g,'gap',r=>r.ax+(r.same?'':' NOTJOINED'));
if(W==='zf'||W==='all')pairs('FLICKER (coplanar, different look)','zf',r=>r.area,'area',r=>(r.same?'same-facing':'two-sided')+(r.du<.5?' du<.5':r.du<1.5?' du<1.5':' du>=1.5'));
if(W==='pierce'||W==='all')pairs('PIERCING','pierce',r=>r.depth,'depth',r=>r.ax||'');
if(W==='sink'||W==='all')pairs('SUNK / ABOVE THE GROUND','sink',r=>r.sink,'sink',r=>r.sink>0?'sunk':'above');
if(W==='all'){let zs=0,zh=0;towns.forEach(t=>{zs+=t.zSame||0;zh+=t.zHidden||0});P('\nsame-colour coplanar pairs (count only):',zs,' coplanar but buried:',zh)}

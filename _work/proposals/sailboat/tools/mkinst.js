// node mkinst.js src.html dst.html : instr2 + gate hooks (__R3g, __draw) + __boats hook for sea boats (line count kept)
const fs=require('fs');const src=process.argv[2],dst=process.argv[3];
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(src,dst);
let h=fs.readFileSync(dst,'utf8');const n0=h.split('\n').length;
const rep=(a,b,opt)=>{const c=h.split(a).length-1;if(c!==1){if(opt)return;throw new Error('anchor x'+c+': '+a)}h=h.replace(a,()=>b)};
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__draw=t=>draw(t);window.__R3g=R3;");
rep("B=new Map();anim=[];fade=[];","B=new Map();anim=[];fade=[];window.__boats=[];window.__lboats=[];");
// original sea boats
rep("/* bow (+x) into the wind */world.add(g);","/* bow (+x) into the wind */world.add(g);window.__boats.push(g);",1);
// new sea boats
rep("g.userData.nosnow=g.userData.rvStill=1;world.add(g);return {g,","g.userData.nosnow=g.userData.rvStill=1;world.add(g);window.__boats.push(g);return {g,",1);
// lake boats
rep("g.userData.nosnow=1;g.userData.rvStill=1;world.add(g);\n        const hull=","g.userData.nosnow=1;g.userData.rvStill=1;world.add(g);window.__lboats.push(g);\n        const hull=",1);
rep("world.add(g);\n          rowHull(g,col,num,","world.add(g);window.__lboats.push(g);\n          rowHull(g,col,num,",1);rep("world.add(g);rowHull(g,'#e6e1d6'","world.add(g);window.__lboats.push(g);rowHull(g,'#e6e1d6'",1);
if(h.split('\n').length!==n0)throw new Error('line count');fs.writeFileSync(dst,h);console.log('ok',dst);

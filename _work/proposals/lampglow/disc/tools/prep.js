// node prep.js src.html dst.html : instr2 + pose/draw hooks + record every street lamp (post foot, turn, scale, and the model)
const fs=require('fs');require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(process.argv[2],process.argv[3]);
let h=fs.readFileSync(process.argv[3],'utf8');const rep=(a,b)=>{const c=h.split(a).length-1;if(c!==1)throw new Error('anchor x'+c+': '+a.slice(0,60));h=h.replace(a,()=>b)};
rep("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__draw=t=>draw(t);window.__R3g=R3;");
rep("const inst=(k,x,y,z,ry=0,s=1,tint='')=>{if(!MODELS[k])return false;","const inst=(k,x,y,z,ry=0,s=1,tint='')=>{if(!MODELS[k])return false;if(k==='lamp'){window.__LMOD=MODELS.lamp;(window.__LAMPS=window.__LAMPS||[]).push([x,y,z,ry,s])}");
rep("const glow=(x,y,z,s)=>{if(!lit)return;const sp=new THREE.Sprite(glowMat);","const glow=(x,y,z,s)=>{if(!lit)return;const sp=new THREE.Sprite(glowMat);(window.__GL=window.__GL||[]).push(sp);");
rep("if(!RV){const moved=","if(!RV&&!window.__noLift){const moved=");
rep("    {const dy=eyeY(","    if(!window.__noLift){const dy=eyeY(");
rep("</head>","<style>#fig{position:fixed!important;inset:0!important;z-index:9999!important;width:100vw!important;height:100vh!important;max-width:none!important;border-radius:0!important;margin:0!important}#fig>:not(#stage){display:none!important}#stage{position:absolute!important;inset:0!important}</style></head>");
if(h.includes('ms=()=>opMoves()?12:1e9'))rep('ms=()=>opMoves()?12:1e9','ms=()=>window.__REC||!opMoves()?1e9:12');
fs.writeFileSync(process.argv[3],h);console.log('ok');

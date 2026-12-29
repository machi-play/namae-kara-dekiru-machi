/* builds index.html (comparison page) from index_base.html (a copy of /home/user/name-town/index.html) */
const fs=require('fs'),D=__dirname;
let h=fs.readFileSync(D+'/index_base.html','utf8');
const rep=(a,b)=>{const n=h.split(a).length-1;if(n!==1)throw new Error('anchor x'+n+': '+a.slice(0,80));h=h.replace(a,()=>b)};

rep('<title>名前からできるまち</title>','<title>川の照り返し 比較</title><meta name="claude:search" content="A 3D low-poly island town with a river and a red bridge, plus a small cream panel for comparing how strongly the river reflects light. Pick one of five reflection settings, day, sunset or night, summer or winter, and a river close-up or whole-island view; drag to rotate and change height, scroll to zoom.">');
/* camera + controls reachable from the comparison panel */
rep('const controls=new OrbitControls(camera,cvs);','const controls=new OrbitControls(camera,cvs);window.__cam=camera;window.__ctl=controls;');
/* the river's top surface goes through the variant hook (the sea material is untouched) */
rep('const m=flow?new THREE.MeshStandardMaterial({map:tx,transparent:true,opacity:op,roughness:.25,metalness:.05,depthWrite:false})',
    'const m=flow?(window.__RGmat||(x=>x))(new THREE.MeshStandardMaterial({map:tx,transparent:true,opacity:op,roughness:.25,metalness:.05,depthWrite:false}))');

const panel=fs.readFileSync(D+'/panel.js','utf8');
rep("renderSaved();setMode('one');","renderSaved();setMode('one');\n"+panel);
fs.writeFileSync(D+'/index.html',h);
console.log('ok',h.length);

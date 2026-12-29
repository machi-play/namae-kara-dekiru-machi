const fs=require('fs');let h=fs.readFileSync(process.argv[2],'utf8');
const rep=(a,b)=>{const c=h.split(a).length-1;if(c!==1)throw new Error('anchor x'+c+': '+a);h=h.replace(a,()=>b)};
rep("const controls=new OrbitControls(camera,cvs);","const controls=new OrbitControls(camera,cvs);window.__THREE=THREE;window.__cam=camera;window.__scene=scene;window.__renderer=renderer;");
rep("B=new Map();anim=[];fade=[];","B=new Map();anim=[];fade=[];window.__world=world;");
fs.writeFileSync(process.argv[3],h);console.log('ok');

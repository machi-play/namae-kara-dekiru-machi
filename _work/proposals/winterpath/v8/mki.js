// node mki.js app.html inst.html : instr2 (test hooks) + __R3, path meshes marked wp, every wayP part's box recorded in window.__wpB ([X0,X1,Z0,Z1,y0,y1,kind])
const fs=require('fs'),instr=require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js');const [S,D]=process.argv.slice(2);instr(S,D);let h=fs.readFileSync(D,'utf8');
const rep=(a,b)=>{const c=h.split(a).length-1;if(c!==1)throw new Error('anchor x'+c+': '+a.slice(0,60));h=h.replace(a,()=>b)};
rep('window.__mk=','window.__R3=R3;window.__mk=');
rep('          gm=new THREE.BoxGeometry(X1-X0,y1-y0,Z1-Z0)','          _w=(window.__wpB||(window.__wpB=[])).push([X0,X1,Z0,Z1,y0,y1,col,y]),gm=new THREE.BoxGeometry(X1-X0,y1-y0,Z1-Z0)');
rep('m.userData.nosnow=1;world.add(m);\n','m.userData.nosnow=1;m.userData.wp=1;world.add(m);\n');
rep('B.push(b.translate(X,y+h+.004,Z))','B.push(b.translate(X,y+h+.004,Z));b.computeBoundingBox();{const q=b.boundingBox;(window.__wpB||(window.__wpB=[])).push([q.min.x,q.max.x,q.min.z,q.max.z,q.min.y,q.max.y,"bank",y])}');
rep('bk.userData.nosnow=1;world.add(bk)','bk.userData.nosnow=1;bk.userData.wp=1;world.add(bk)');
rep('const u0=uTop-sg*Lr,u1=uTop,hx=x0+a*.48,hz=z0+b*.48','const u0=uTop-sg*Lr,u1=uTop,hx=x0+a*.48,hz=z0+b*.48,_zp=SR.zp&&(window.__zpF||(window.__zpF=[])).push({x:ox+tx*u0,z:oz+tz*u0,dx:-sg*tx,dz:-sg*tz,a,b,tn,H,Lr})');
fs.writeFileSync(D,h);console.log('ok',D);

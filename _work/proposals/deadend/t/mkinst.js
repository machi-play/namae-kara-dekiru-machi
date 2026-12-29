// node mkinst.js src.html dst.html : instr2 + dead-end hook (same line)
const fs=require('fs');require('/home/user/proposals/lmground/work/tools/instr2.js')(process.argv[2],process.argv[3]);
let h=fs.readFileSync(process.argv[3],'utf8');const a="/* dead end at sea, river bank or island edge: kerb, barrier and a sign */";
if(h.split(a).length!==2)throw new Error('anchor');h=h.replace(a,a+"(window.__DE=window.__DE||[]).push({c:c.i+','+c.j,a,b,fx,fz,ty,along,nt:n&&n.t});");fs.writeFileSync(process.argv[3],h);

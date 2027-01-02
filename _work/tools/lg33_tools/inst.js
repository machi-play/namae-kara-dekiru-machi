// node inst.js src dst : penetration/lmground instrumenter + __BX/__DW exposure (line count unchanged)
const fs=require('fs');const instr=require('./instr2.js');
const [src,dst]=process.argv.slice(2);instr(src,dst);let h=fs.readFileSync(dst,'utf8');const n0=h.split('\n').length;
const rep=(a,b)=>{const c=h.split(a).length-1;if(c!==1)throw new Error('anchor x'+c+': '+a.slice(0,60));h=h.replace(a,()=>b)};
rep("yield;const NOTD=.17,","yield;window.__BX={doorOf,STAIRS,LSTAIR,TUN,tunAt,topY,lsAt,stairAt,brH,faceOf,C,N};const NOTD=.17,");
rep("function doorW(x,y,z,face,o={}){","function doorW(x,y,z,face,o={}){(window.__DW=window.__DW||[]).push({x,y,z,face,w:o.w||.16,lm:curRef&&curRef.lm});");
/* the current main builds in slices while its opening moves: a test build (window.__REC) runs to the end at once, so the world is complete when __mk returns */
if(h.includes('ms=()=>opMoves()?12:1e9'))rep('ms=()=>opMoves()?12:1e9','ms=()=>window.__REC||!opMoves()?1e9:12');
if(h.split('\n').length!==n0)throw new Error('lines');fs.writeFileSync(dst,h);console.log('ok');

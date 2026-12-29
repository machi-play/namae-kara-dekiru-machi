// burst_compare frames: every burst style F0..F6 (rise G3), 1st shell ~1 s after it opens, three cameras
const L=require('./lib2.js');const fs=require('fs');
const Fs=(process.argv[2]||'0,1,2,3,4,5,6').split(',').map(Number),G=+(process.argv[3]||3),age=+(process.argv[4]||1.0);
const cams=[['low','低い所から'],['top','上から'],['side','打ち上げ場所の横']];
(async()=>{const b=await L.launch();const p=await L.open(b,`F${Fs[0]}G${G}`,{width:1000,height:700});const meta={cams,rows:[]};
for(const F of Fs){await L.set(p,{F,G,town:'炎川',season:'夏'});const r={F,shots:{}};
 for(const [cam] of cams){await p.evaluate(c=>window.__npSetCam(c),cam);await p.waitForTimeout(300);const T=await p.evaluate(()=>window.__fw2.T);await L.at(p,0,T.r+T.p+age);await p.waitForTimeout(250);
  const f=L.SP+`fw2/cmp_F${F}_${cam}.png`;await L.shot(p,f);r.shots[cam]=f}
 meta.rows.push(r);console.log('F',F,p.errs.slice(0,2));fs.writeFileSync(L.SP+'fw2/compare_meta.json',JSON.stringify(meta))}
await b.close()})();

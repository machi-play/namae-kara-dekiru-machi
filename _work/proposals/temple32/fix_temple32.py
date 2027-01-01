#!/usr/bin/env python3
"""[temple32] お寺と五重塔 on a site three plots wide (along its front) and two deep, instead of 2x2: the hall and the pagoda almost touched.
Layout: the 2x2 site is chosen exactly as before; it is then widened by one column of open, level plots (no new random draw) when one of its two
long sides then fronts a level street (right on it, or one level lawn plot back: the forecourt). Otherwise the temple stays 2x2, as it was.
A town with the wide temple first lays the same town with the square temple as far as the plots' own draws, and gives every plot the stream position
it had there: plots the temple does not touch come out as before. Towns without a temple take none of these paths.
Drawing: a site's size is read with lmSz (plots along i and j; square for every other landmark). The wide temple faces one of its long sides;
its precinct is 2.76 x 1.76: gate and hall on the axis as before, pagoda (with its floodlights, pine and rocks) .32 further left, belfry and monk
.36 further right, longer gate walls, the trees and side hedges out at the new edges.
usage: fix_temple32.py --src IN (--check | -o OUT)   (never writes inside /home/user/name-town/)"""
import argparse, os, sys

EDITS = [
    # ---- layout ----
    ("function layout(T){const PV=1;\n  const R=rng(T.seed^0x9e3779b9),N=",
     "/* [temple32] a landmark's site in plots along i and along j: S x S, but the wide temple's (Si x Sj, three along its front) */\n"
     "const lmSz=r=>[r.Si||r.S||2,r.Sj||r.S||2];\n"
     "function layout(T,sq32){const PV=1;\n"
     "  /* [temple32] the town's random stream, counted (nR): a town with the wide temple gives each plot the place in the stream it had with the square temple (seek); sq32: lay that town, as far as those places */\n"
     "  let R0=rng(T.seed^0x9e3779b9),nR=0,W32=0;const R=()=>{nR++;return R0()},seek=n=>{if(n<nR){R0=rng(T.seed^0x9e3779b9);nR=0}while(nR<n)R()},N="),
    ("  const sides=(i0,j0,S,d)=>{const L=Array.from({length:S},(_,k)=>k);return [[0,1,L.map(k=>[i0+k,j0+S-1+d])],[1,0,L.map(k=>[i0+S-1+d,j0+k])],[-1,0,L.map(k=>[i0-d,j0+k])],[0,-1,L.map(k=>[i0+k,j0-d])]]};\n",
     "  /* [temple32] Z: a wide site's size [Si,Sj]; it has its two long sides only */\n"
     "  const sides=(i0,j0,S,d,Z)=>{const [Si,Sj]=Z||[S,S],Li=Array.from({length:Si},(_,k)=>k),Lj=Array.from({length:Sj},(_,k)=>k);return [[0,1,Li.map(k=>[i0+k,j0+Sj-1+d])],[1,0,Lj.map(k=>[i0+Si-1+d,j0+k])],[-1,0,Lj.map(k=>[i0-d,j0+k])],[0,-1,Li.map(k=>[i0+k,j0-d])]].filter(([dx])=>!Z||(Si>Sj)===!dx)};\n"
     "  /* [temple32] the temple's 2x2 site (i,j, level ez) widened to three plots along its front: one more column of open plots at its level on either side, none by the sea, such that a long side\n"
     "     fronts a level street: right on it, or (alt) one plot back with nothing but level open lawn between on every long side that has a street there (the forecourt). null: it stays 2x2 */\n"
     "  const wide32=(i,j,ez)=>{const rd=(a,b)=>C[a]?.[b]?.t==='road',lvl=(a,b)=>C[a][b].e===ez;let alt=null;\n"
     "    for(const [i1,j1,Si,Sj] of [[i-1,j,3,2],[i,j,3,2],[i,j-1,2,3],[i,j,2,3]]){let fit=true;\n"
     "      for(let a=-1;a<=Si;a++)for(let b=-1;b<=Sj;b++){const q=C[i1+a]?.[j1+b];if(a>=0&&a<Si&&b>=0&&b<Sj?!(free(q)&&q.e===ez):q?.t==='sea')fit=false}\n"
     "      if(!fit)continue;const s1=sides(i1,j1,2,1,[Si,Sj]),s2=sides(i1,j1,2,2,[Si,Sj]);\n"
     "      if(s1.some(([,,cs])=>cs.some(([a,b])=>rd(a,b)))){if(s1.some(([,,cs])=>cs.some(([a,b])=>rd(a,b)&&lvl(a,b))))return [i1,j1,Si,Sj];continue}\n"
     "      const far=s2.map(([,,cs],n)=>[cs,s1[n][2]]).filter(([cs])=>cs.some(([a,b])=>rd(a,b)));\n"
     "      if(!alt&&far.length&&far.every(([cs,gap])=>cs.every(([a,b])=>!rd(a,b)||lvl(a,b))&&gap.every(([a,b])=>{const q=C[a]?.[b];return !!q&&(q.t==='grass'||q.t==='sand')&&q.e===ez&&!q.o})))alt=[i1,j1,Si,Sj]}\n"
     "    return alt};\n"),
    ("    const {i,j}=best,ez=Math.max(...SQ.map(([a,b])=>C[i+a][j+b].e));\n"
     "    SQ.forEach(([a,b])=>{const c=C[i+a][j+b];c.g0=c.t;c.t='plaza';c.e=ez;c.clear=true});\n"
     "    for(let a=-1;a<=S;a++)for(let b=-1;b<=S;b++){const c=C[i+a]?.[j+b];if(c&&c.t!=='road'&&c.t!=='bridge')c.clear=true}\n"
     "    const ref={lm:k,gi:i+1,gj:j+1,n:0,S,i0:i,j0:j};SQ.forEach(([a,b])=>C[i+a][j+b].o={k:'lm',ref});\n",
     "    const ez=Math.max(...SQ.map(([a,b])=>C[best.i+a][best.j+b].e)),/* [temple32] the site's plots (RQ) from its corner i,j: Si x Sj for the wide temple (Z) */Z=k==='temple'&&!sq32?wide32(best.i,best.j,ez):null,\n"
     "      [i,j,Si,Sj]=Z||[best.i,best.j,S,S],RQ=Z?Array.from({length:Si*Sj},(_,q)=>[q%Si,Math.floor(q/Si)]):SQ;if(Z)W32=1;\n"
     "    RQ.forEach(([a,b])=>{const c=C[i+a][j+b];c.g0=c.t;c.t='plaza';c.e=ez;c.clear=true});\n"
     "    for(let a=-1;a<=Si;a++)for(let b=-1;b<=Sj;b++){const c=C[i+a]?.[j+b];if(c&&c.t!=='road'&&c.t!=='bridge')c.clear=true}\n"
     "    const ref={lm:k,gi:i+1,gj:j+1,n:0,S,i0:i,j0:j,...(Z&&{Si,Sj})};RQ.forEach(([a,b])=>C[i+a][j+b].o={k:'lm',ref});\n"),
    ("    {const sd=sides(i,j,S,1),isRd=q=>q&&q.t==='road';", "    {const sd=sides(i,j,S,1,Z&&[Si,Sj]),isRd=q=>q&&q.t==='road';"),
    ("  const lv=T.fx.has('lights');\n  all.forEach(c=>{\n    if(c.t==='road'&&(c.i+c.j)%3===0&&c.dir!=='x'&&!c.o&&!c.rail){c.o={k:'lamp'};return}",
     "  const lv=T.fx.has('lights');\n"
     "  /* [temple32] D32: where the stream stood at each plot (and after the last) in this town with the square temple; N32: those places, noted when laying that town */\n"
     "  const D32=W32?layout({...T},1):null,N32=[];\n"
     "  all.forEach((c,ci)=>{if(sq32)N32.push(nR);else if(D32)seek(D32[ci]);\n    if(c.t==='road'&&(c.i+c.j)%3===0&&c.dir!=='x'&&!c.o&&!c.rail){c.o={k:'lamp'};return}"),
    ("pick(R,['#ff6b9a','#ffd43b','#ffffff','#ff922b','#cc5de8'])]);c.flw=f}\n  });\n",
     "pick(R,['#ff6b9a','#ffd43b','#ffffff','#ff922b','#cc5de8'])]);c.flw=f}\n  });if(sq32){N32.push(nR);return N32}if(D32)seek(D32[all.length]);\n"),
    # ---- the way in, its kerb cuts, the flights' plots ----
    ("const S=R.S||2,fo=faceOf(R.gi,R.gj,false,S),sp=LMG[R.lm==='zoo'&&T.fx.has('small')?'farm':R.lm]||{},f=fo.r,cf=Math.round(Math.cos(f)),sf=Math.round(Math.sin(f)),cx=WX(R.gi-1)+S/2,cz=WX(R.gj-1)+S/2,",
     "const S=R.S||2,[Si,Sj]=lmSz(R),FW=Math.max(Si,Sj)/* [temple32] the plots along its front (the wide temple's depth is S) */,fo=faceOf(R.gi,R.gj,false,S),sp=LMG[R.lm==='zoo'&&T.fx.has('small')?'farm':R.lm]||{},f=fo.r,cf=Math.round(Math.cos(f)),sf=Math.round(Math.sin(f)),cx=WX(R.gi-1)+Si/2,cz=WX(R.gj-1)+Sj/2,"),
    (".forEach(sp3=>{for(let k=0;k<S;k++){const [X,Z]=W(-S/2+k+.5,vr+.5),q=", ".forEach(sp3=>{for(let k=0;k<FW;k++){const [X,Z]=W(-FW/2+k+.5,vr+.5),q="),
    ("STAIRS.set('r'+R.gi+','+R.gj,1);const S=R.S||2,fo=faceOf(R.gi,R.gj,false,S),a=Math.round(Math.sin(fo.r)),b=Math.round(Math.cos(fo.r)),k=Math.max(0,(fo.d||1)-1),i0=R.gi-1,j0=R.gj-1,L=Array.from({length:S},(_,q)=>q),e1=S-1;\n"
     "      const base=a===1?L.map(q=>[i0+e1,j0+q]):a===-1?L.map(q=>[i0,j0+q]):b===1?L.map(q=>[i0+q,j0+e1]):L.map(q=>[i0+q,j0]);\n"
     "      base.forEach(([i,j])=>{const q=C[i+a*k]?.[j+b*k];if(q)STAIRS.set(q,{a,b,c:[WX(i0)+S/2,WX(j0)+S/2]})})});",
     "STAIRS.set('r'+R.gi+','+R.gj,1);const S=R.S||2,[Si,Sj]=lmSz(R)/* [temple32] */,fo=faceOf(R.gi,R.gj,false,S),a=Math.round(Math.sin(fo.r)),b=Math.round(Math.cos(fo.r)),k=Math.max(0,(fo.d||1)-1),i0=R.gi-1,j0=R.gj-1,L=Array.from({length:a?Sj:Si},(_,q)=>q);\n"
     "      const base=a===1?L.map(q=>[i0+Si-1,j0+q]):a===-1?L.map(q=>[i0,j0+q]):b===1?L.map(q=>[i0+q,j0+Sj-1]):L.map(q=>[i0+q,j0]);\n"
     "      base.forEach(([i,j])=>{const q=C[i+a*k]?.[j+b*k];if(q)STAIRS.set(q,{a,b,c:[WX(i0)+Si/2,WX(j0)+Sj/2]})})});"),
    ("else if(o.k==='lm'&&++o.ref.n===(o.ref.S||2)**2){const n0=world.children.length,S=o.ref.S||2;curRef=o.ref;landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,",
     "else if(o.k==='lm'&&++o.ref.n===lmSz(o.ref)[0]*lmSz(o.ref)[1]){const n0=world.children.length,S=o.ref.S||2,[Si,Sj]=lmSz(o.ref)/* [temple32] */;curRef=o.ref;landmark(o.ref.lm,WX(o.ref.gi-1)+Si/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+Sj/2,"),
    ("const i0=gi-1,j0=gj-1,L=Array.from({length:S},(_,k)=>k),lv=topY(C[gi][gj]),isR=c=>c&&c.t==='road'&&(loose||Math.abs(topY(c)-lv)<.05);let any=null;/* face a street at the site's own level first */\n"
     "      for(let d=1;d<=3;d++)for(const [r,cs] of [[0,L.map(k=>[i0+k,j0+S-1+d])],[Math.PI/2,L.map(k=>[i0+S-1+d,j0+k])],[-Math.PI/2,L.map(k=>[i0-d,j0+k])],[Math.PI,L.map(k=>[i0+k,j0-d])]]){",
     "const i0=gi-1,j0=gj-1,[Si,Sj]=lmSz(C[i0]?.[j0]?.o?.ref||{S})/* [temple32] a wide site faces one of its two long sides */,Li=Array.from({length:Si},(_,k)=>k),Lj=Array.from({length:Sj},(_,k)=>k),lv=topY(C[gi][gj]),isR=c=>c&&c.t==='road'&&(loose||Math.abs(topY(c)-lv)<.05);let any=null;/* face a street at the site's own level first */\n"
     "      for(let d=1;d<=3;d++)for(const [r,cs] of [[0,Li.map(k=>[i0+k,j0+Sj-1+d])],[Math.PI/2,Lj.map(k=>[i0+Si-1+d,j0+k])],[-Math.PI/2,Lj.map(k=>[i0-d,j0+k])],[Math.PI,Li.map(k=>[i0+k,j0-d])]].filter(([r])=>Si===Sj||(Si>Sj)===(r===0||r===Math.PI))){"),
    ("      return any||(loose?{r:0,d:0}:faceOf(gi,gj,true,S))}", "      return any||(loose?{r:Si<Sj?Math.PI/2:0,d:0}:faceOf(gi,gj,true,S))}"),
    # ---- pins, cards, taps, the tour ----
    ("const r=c.o.ref,S=r.S||2,N=town.lay.N,cx=r.gi-1-N/2+S/2,cz=r.gj-1-N/2+S/2,s=AMAIN[", "const r=c.o.ref,[Si,Sj]=lmSz(r)/* [temple32] */,N=town.lay.N,cx=r.gi-1-N/2+Si/2,cz=r.gj-1-N/2+Sj/2,s=AMAIN["),
    ("const r=q.o.ref,S=r.S||2;return ii>=r.gi-1&&ii<r.gi-1+S&&jj>=r.gj-1&&jj<r.gj-1+S})())};", "const r=q.o.ref,[Si,Sj]=lmSz(r)/* [temple32] */;return ii>=r.gi-1&&ii<r.gi-1+Si&&jj>=r.gj-1&&jj<r.gj-1+Sj})())};"),
    ("const r=lc.o.ref,S=r.S||2,n=TT.lay.N,x0=r.gi-1-n/2,z0=r.gj-1-n/2,m=S*.22;\n          return new THREE.Box3().setFromPoints([[x0+m,lc.e*.3,z0+m],[x0+S-m,lmPin(lc)().y,z0+S-m]]",
     "const r=lc.o.ref,S=r.S||2,[Si,Sj]=lmSz(r)/* [temple32] */,n=TT.lay.N,x0=r.gi-1-n/2,z0=r.gj-1-n/2,m=S*.22;\n          return new THREE.Box3().setFromPoints([[x0+m,lc.e*.3,z0+m],[x0+Si-m,lmPin(lc)().y,z0+Sj-m]]"),
    ("const lmPts=c=>{const r=c.o.ref,S=r.S||2,x0=", "const lmPts=c=>{const r=c.o.ref,S=r.S||2,[Si,Sj]=lmSz(r)/* [temple32] */,x0="),
    ("if(!(l.x>x0&&l.x<x0+S&&l.z>z0&&l.z<z0+S&&y>c.e*.3+.06))return;", "if(!(l.x>x0&&l.x<x0+Si&&l.z>z0&&l.z<z0+Sj&&y>c.e*.3+.06))return;"),
    (".map(c=>{const r=c.o.ref,S=r.S||2,x=r.gi-1-n/2+S/2,z=r.gj-1-n/2+S/2,pt=lmPin(c),q=pt();", ".map(c=>{const r=c.o.ref,[Si,Sj]=lmSz(r)/* [temple32] */,x=r.gi-1-n/2+Si/2,z=r.gj-1-n/2+Sj/2,pt=lmPin(c),q=pt();"),
    # ---- the temple itself ----
    ("const wd='#c8402a',wd2='#6b3f26',tile='#474c57',stone='#d3cec4',stone2='#bdb7ab',gold='#e0b43a',wall='#f5f1e8',TOP=.03;\n",
     "const wd='#c8402a',wd2='#6b3f26',tile='#474c57',stone='#d3cec4',stone2='#bdb7ab',gold='#e0b43a',wall='#f5f1e8',TOP=.03,\n"
     "          /* [temple32] on its wide site (three plots along the front): HX the site's and PX the paving's half width; the pagoda's corner moves XL, the belfry's XR, what stands at the sides EX */\n"
     "          W3=lmSz(curRef)[0]!==lmSz(curRef)[1],HX=W3?1.5:1,PX=HX-.12,XL=W3?-.32:0,XR=W3?.36:0,EX=HX-1;\n"),
    ("          const P=.88,cf=Math.round(Math.cos(face)),sf=Math.round(Math.sin(face)),rv=(u,v)=>{const q=C[Math.floor(x+u*cf+v*sf+N/2)]?.[Math.floor(z-u*sf+v*cf+N/2)];return !!q&&q.t==='river'},lm=(u,v)=>rv(u,v)?.98:1;\n"
     "          [-1,1].forEach(s=>{[-1,1].forEach(h=>{const a=h<0?-lm(-1.02,s*.5):0,b=h<0?0:lm(1.02,s*.5),e=lm(h*.5,s*1.02);lawnSlab(x,y,z,face,a,b,s<0?-e:P,s<0?-P:e,TOP);\n"
     "            const f=lm(s*1.02,h*.5);lawnSlab(x,y,z,face,s<0?-f:P,s<0?-P:f,h<0?-P:0,h<0?0:P,TOP)})})}\n",
     "          const P=.88,cf=Math.round(Math.cos(face)),sf=Math.round(Math.sin(face)),rv=(u,v)=>{const q=C[Math.floor(x+u*cf+v*sf+N/2)]?.[Math.floor(z-u*sf+v*cf+N/2)];return !!q&&q.t==='river'},lm=(u,v)=>rv(u,v)?.98:1,lx=v=>HX-1+lm(HX+.02,v);\n"
     "          [-1,1].forEach(s=>{for(let u=-HX;u<HX;u++){/* [temple32] plot by plot along the front and the back */const e=lm(u+.5,s*1.02);lawnSlab(x,y,z,face,u>-HX?u:-(HX-1+lm(-HX-.02,s*.5)),u+1<HX?u+1:lx(s*.5),s<0?-e:P,s<0?-P:e,TOP)}\n"
     "            [-1,1].forEach(h=>{const f=HX-1+lm(s*(HX+.02),h*.5);lawnSlab(x,y,z,face,s<0?-f:PX,s<0?-PX:f,h<0?-P:0,h<0?0:P,TOP)})})}\n"),
    ("{const c=document.createElement('canvas');c.width=512;c.height=512;const t=c.getContext('2d');t.fillStyle='#e6e2d9';t.fillRect(0,0,512,512);t.fillStyle='#efece5';t.fillRect(212,150,88,362);t.strokeStyle='#cfc9bd';t.lineWidth=2;for(let q=0;q<=24;q++){t.beginPath();t.moveTo(0,q*21.3);t.lineTo(512,q*21.3);t.stroke()}for(let r=0;r<24;r++)for(let q=0;q<=12;q++){const x=q*42.6+(r%2)*21.3;",
     "{const c=document.createElement('canvas'),CW=Math.round(512*PX/.88)/* [temple32] the same stones on the wider paving */;c.width=CW;c.height=512;const t=c.getContext('2d');t.fillStyle='#e6e2d9';t.fillRect(0,0,CW,512);t.fillStyle='#efece5';t.fillRect(CW/2-44,150,88,362);t.strokeStyle='#cfc9bd';t.lineWidth=2;for(let q=0;q<=24;q++){t.beginPath();t.moveTo(0,q*21.3);t.lineTo(CW,q*21.3);t.stroke()}for(let r=0;r<24;r++)for(let q=0;q<=CW/42.6;q++){const x=q*42.6+(r%2)*21.3;"),
    ("const pl=new THREE.Mesh(new THREE.PlaneGeometry(1.76,1.76).rotateX(-Math.PI/2),", "const pl=new THREE.Mesh(new THREE.PlaneGeometry(2*PX,1.76).rotateX(-Math.PI/2),"),
    ("U.setXY(i,(P.getX(i)+.88)/1.76,(.88-P.getZ(i))/1.76);", "U.setXY(i,(P.getX(i)+PX)/(2*PX),(.88-P.getZ(i))/1.76);"),
    ("pc(-.88,-WK,-.88,.88);pc(WK,.88,-.88,.88);", "pc(-PX,-WK,-.88,.88);pc(WK,PX,-.88,.88);"),
    ("B(.36,.19,.05,wall,s*.48,T6,gz);B(.36,.012,.058,stone2,s*.484,T6,gz);B(.4,.03,.1,tile,s*.48,T6+.19,gz);B(.4,.02,.05,shade(tile,.15),s*.48,T6+.22,gz)})}",
     "const WL=W3?.78:.36,WC=.3+WL/2;/* [temple32] longer walls on the wide site */B(WL,.19,.05,wall,s*WC,T6,gz);B(WL,.012,.058,stone2,s*(WC+.004),T6,gz);B(WL+.04,.03,.1,tile,s*WC,T6+.19,gz);B(WL+.04,.02,.05,shade(tile,.15),s*WC,T6+.22,gz)})}"),
    ("const px=-.66,pz=-.38,st=[];B(.42,.06,.42,stone,px,T6,pz);", "const px=-.66+XL,pz=-.38,st=[];B(.42,.06,.42,stone,px,T6,pz);"),
    ("{const bx=.6,bz=.12;B(.32,.06,.32,stone,bx,T6,bz);", "{const bx=.6+XR,bz=.12;B(.32,.06,.32,stone,bx,T6,bz);"),
    ("pine(-.7,.4,1.15,1);[[-.52,.5,.05],[-.6,.55,.035],[-.82,.62,.04]].forEach(([x,z,r])=>add(new THREE.DodecahedronGeometry(r,0).scale(1.3,.7,1),'#a9a39a',x,T6+r*.3,z,",
     "pine(-.7+XL,.4,1.15,1);[[-.52,.5,.05],[-.6,.55,.035],[-.82,.62,.04]].forEach(([x,z,r])=>add(new THREE.DodecahedronGeometry(r,0).scale(1.3,.7,1),'#a9a39a',x+XL,T6+r*.3,z,"),
    ("const tm=treeM(cher,Math.abs(Math.round(x*97+z*31)),h);if(tm){tm.position.set(x,T6,z);", "const tm=treeM(cher,Math.abs(Math.round(x*97+z*31)),h);if(tm){tm.position.set(x+EX,T6,z);"),
    ("const tm=treeM('#5aa35a',Math.abs(Math.round(x*53+z*71)),h);if(tm){tm.position.set(x,T6,z);", "const tm=treeM('#5aa35a',Math.abs(Math.round(x*53+z*71)),h);if(tm){tm.position.set(x+Math.sign(x)*EX,T6,z);"),
    ("[[-.6,.82,.34,0],[.42,.82,.2,0],[-.84,.1,.4,1],[.84,.4,.3,1],[.375,-.07,.1,0],[-.375,-.07,.1,0]].forEach(([x,z,L,r])=>{const hm=hedgeM(L,.08,.08,false,'round');",
     "[...(W3?[[-.78,.82,.56,0],[.62,.82,.36,0]]/* [temple32] along the longer walls */:[[-.6,.82,.34,0],[.42,.82,.2,0]]),[-.84-EX,.1,.4,1],[.84+EX,.4,.3,1],[.375,-.07,.1,0],[-.375,-.07,.1,0]].forEach(([x,z,L,r])=>{const hm=hedgeM(L,.08,.08,false,'round');"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

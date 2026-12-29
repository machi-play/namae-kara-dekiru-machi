#!/usr/bin/env python3
"""winterpath (later_list 44): in winter every landmark footpath (the stone paths and approaches from a landmark's way in to the street, the hospital's and the hall's
footpaths beside their driveways, and zoo2's footpath from a road-less zoo) is drawn as damp paving with the snow cleared off it, kept out of the app's snow cover
(which would whiten it flat). One helper (wayW) draws them all; zoo2's own copy of that winter drawing becomes a call to it. Each slab keeps its own height (h).

  --variant 1  掃いた小道: as the heart plaza's way in: swept down the middle (55 %), trodden patches, banks along both sides (the first proposal)
  --variant 2  中央を広く: the same, the swept band widened to 75 %, far fewer trodden patches (a park path after one pass of a walk-behind snow blower)
  --variant 3  参道の雪かき: the walking line (80 %) shovelled clean down to dark wet stone, crisp low banks pushed to both edges, no trodden snow (a shrine approach after shovelling)
  --variant 4  全幅を除雪: the whole width cleared, a thin dusting left only in the joints and a thin rim at the edges (a temple's stone paving after the morning clearing)
  --variant 5  名所ごとの舗装: each footpath in a paving that fits its landmark, in every season (PAVE below); in winter cleared as in 3
  --variant 6  同じ、寺は玉砂利と飛び石: as 5, but the temple's path is raked white gravel with stepping stones down it instead of the granite slabs
  --variant 7  5の舗装を町の低ポリの作りで: the same paving by landmark, built as slightly raised bevelled stones on a bed of the joints' colour with an edging along both sides
               (timber on a park's 真砂土), in the app's own pastel stone; in winter the walking line cleared, snow left in the joints and soft rounded banks over the edging
  --variant 8  7 starting at each landmark's foot: the bed abuts the bottom step (2.5 mm off, clear of its faces' planes) and the edging, stones and snow banks stop 6 mm short of it, so no part of a path
               runs into a flight of steps, a cheek wall, a landing or a plinth (334, the stadium; lgFoot); includes zoostairs
  --variant 9  8 with the paving from the real entrance (351): at the onsen the setts start at the inn's curtained door (the inn's own plain path, white under snow, goes) and the open-air
               bath moves 14 cm aside so its rocks stay clear of the path; the castle's lawn is let into the ground (level with it, its colour and snow) and the path runs flat to the gate's portal, the gate's passage keeps a snow-free threshold; visitors stand on the stones
  --variant 10 9 with a readable way in to the onsen (378): the inn's middle bay is a recessed doorway (6 cm deep) with two lattice sliding doors (格子の引き戸), a noren with ♨ in three
               panels on a rod over the opening (in place of the flat ♨ board), a low stone step out to the setts (the path ends at it) and a red paper lantern hanging each side (a 銭湯 / 共同浴場)
  --variant 11 10 with a small gabled porch roof (切妻の庇) over the door on two cantilevered timber brackets, under the inn's eaves, snowed on in winter (a 旅館 entrance, 道後温泉本館)
  --variant zoostairs  only the zoo path's notch flight: shortened .28 -> .18 with its head and top entrance where they were, so its foot has a 14 cm floor before the notch's end wall (336)
  --part lg|lg,zoo  (default lg,zoo: main has zoo2; lg alone for an app without zoo2)

usage:  python3 fix_winterpath.py [--check] --variant N [--part lg[,zoo]] --src IN [-o OUT]
Every anchor must occur exactly once in IN or nothing is written; OUT may not be the main app. With 1-4 summer, spring and autumn are unchanged (the same plain slabs as before);
with 5 and 6 the paving changes in every season (main draws every footpath as one plain slab in its stone colour, white under snow in winter).
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# sh: swept band (share of the path's width); bl: blur of its edge (px); tr: trodden patches (share of the first proposal's count, 0 none) and sp: their spread;
# wet: how much darker the wet stone is (1 = as the first proposal); ro: roughness of the stone; ed: the banks' shaded edge (alpha, extra width px); jd: snow left in the joints
VARIANTS = {
    1: dict(sh=.55, bl=6, tr=1, sp=1.25, wet=1, ro=.92, ed=(.3, 16), jd=0,
            note='swept down the middle, snow banked along both sides with trodden patches'),
    2: dict(sh=.75, bl=5, tr=.4, sp=.9, wet=1, ro=.92, ed=(.3, 14), jd=0,
            note='swept wide down the middle (three quarters of the way), a few trodden patches, snow banked along both edges'),
    3: dict(sh=.78, bl=2, tr=0, sp=0, wet=.7, ro=.55, ed=(.45, 8), jd=0,
            note='the walking line shovelled clean to dark wet stone, low snow banks pushed to both edges'),
    4: dict(sh=1.0, bl=3, tr=0, sp=0, wet=.92, ro=.8, ed=(.25, 6), jd=1,
            note='the whole width cleared, a thin dusting of snow only in the joints and a thin rim at the edges'),
}

# 5, 6: the paving by landmark (the landmarks with no footpath of their own here: torii, mill, wheel, stage and heart stand in the plain ground or lay their own,
# station, hospital, school and zoo have their own forecourt, walk or driveway; zoo2's footpath, for a zoo with no street near, is drawn here as 'zoo')
#   nobe   延段: granite slabs of mixed sizes between long edging stones (temple; ref. the 延段 of Kyoto temple gardens, 大徳寺)
#   jari   玉砂利 + 飛び石: raked white gravel with stepping stones down it (temple in 6; ref. the gravel approaches of 明治神宮 and 伊勢神宮)
#   kiri   切石敷き: large dressed granite slabs, two across (castle; ref. the 大手道 of 安土城 and the stone-paved gateways of 大阪城)
#   yu     湯の町の石畳: rounded setts, darker and glossy as if wet (onsen; ref. 銀山温泉, 草津・湯畑)
#   renga  赤レンガ: red brick in running bond with a lengthwise edging course (clock, fountain, library, arcade; ref. 北海道庁赤れんが庁舎前, 横浜赤レンガ倉庫の歩道)
#   tsuchi 真砂土: decomposed-granite path with fine grit (park, lookout, zoo; ref. Japanese park paths, as the app's own lookout)
#   ilb    インターロッキング: plain concrete pavers in the path's own pale stone (everything else: hall, stadium, tower, newtown, light ...; ref. a city-hall forecourt)
PAVE = {5: dict(temple='nobe', castle='kiri', onsen='yu', clock='renga', fountain='renga', library='renga', arcade='renga', park='tsuchi', lookout='tsuchi', zoo='tsuchi')}
PAVE[6] = dict(PAVE[5], temple='jari')


def pave_js(v, name='wayW', pv='PV'):
    return ("    /* [44] a landmark footpath's paving (from its way in to the street; zoo2's from its gate), in every season in a paving that fits the landmark (" + pv + "; the rest concrete pavers):\n"
            "       " + ("raked white gravel with stepping stones" if PAVE[v]['temple'] == 'jari' else "延段 granite slabs") + " at a temple, large dressed stones at a castle, glossy rounded setts at an onsen, red brick at the Western-style ones,\n"
            "       decomposed granite in a park or zoo; in winter darkened by the wet, the walking line (78 %) shovelled clean and low snow banks pushed to both edges, kept out of the app's snow cover.\n"
            "       One plan texture over the whole way (RS its slabs [sx,sz,X,y,Z,h], axis-aligned, 3 mm under to h above y, so a slab's underside lies in no other's plane; CL its centre line, w its width, c its stone, lm the landmark);\n"
            "       the courses run along the way (A across it, B along it, in texture px) */\n"
            "    const " + pv + "=" + '{' + ','.join("%s:'%s'" % kv for kv in PAVE[v].items()) + '},\n'
            "      " + name + "=(RS,CL,w,c,seed,lm)=>{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,\n"
            "        cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(seed),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*.78*PX,k=" + pv + "[lm]||'ilb',\n"
            "        al=Math.abs(CL[CL.length-1][1]-CL[0][1])>=Math.abs(CL[CL.length-1][0]-CL[0][0]),A=al?cv.width:cv.height,B=al?cv.height:cv.width,\n"
            "        base=k==='renga'?'#a8644b':k==='tsuchi'?'#ddcba7':k==='jari'?'#d9d6cf':c,tn=(col,d,hu=0)=>'#'+new THREE.Color(col).offsetHSL(hu,0,d).getHexString(),vary=(d,hu=0)=>()=>tn(base,(q()-.5)*d,(q()-.5)*hu),\n"
            "        R=(u,v,a,b,col,rd)=>{x.fillStyle=col;x.beginPath();x.roundRect(u,v,a,b,rd||0);x.fill()},\n"
            "        /* courses along the way, each L() long, cut across at cut(width, course); every piece inset by the joint j */\n"
            "        rows=(u0,u1,L,cut,col,j=1.5,rd)=>{for(let v=0,r=0;v<B;r++){const l=L();let p=u0;[...cut(u1-u0,r),u1-u0].forEach(e=>{e+=u0;if(e-p>2*j)R(p+j,v+j,e-p-2*j,l-2*j,col(),rd);p=e});v+=l}},\n"
            "        bond=(s,r)=>W=>{const a=[];for(let t=(r%2)*s/2;t<W-2;t+=s)if(t>2)a.push(t);return a},split=W=>{const n=1+Math.floor(q()*3.5);return [...Array(n-1)].map((_,i)=>W*(i+1+(q()-.5)*.5)/n)};\n"
            "      if(!al)x.setTransform(0,1,1,0,0,0);\n"
            "      if(k==='tsuchi'||k==='jari'){R(0,0,A,B,base);/* grit or gravel */for(let i=0;i<A*B/(k==='jari'?9:14);i++){x.fillStyle=(k==='jari'?['#c2beb5','#eeebe5','#aca89f']:['#cbb58e','#ece0c6','#b9a37c'])[Math.floor(q()*3)];x.fillRect(q()*A,q()*B,1+q()*1.5,1+q()*1.5)}\n"
            "        /* stepping stones down the middle, a little to either side by turns */if(k==='jari')for(let v=.1*PX,i=0;v<B-.06*PX;v+=.2*PX,i++){const r=.09*PX*(.9+.15*q()),u=A/2+(i%2?1:-1)*.03*PX;x.beginPath();\n"
            "          for(let t=0;t<9;t++){const g=t/9*6.2832+(q()-.5)*.3,e=r*(.84+.2*q());x[t?'lineTo':'moveTo'](u+Math.cos(g)*e,v+Math.sin(g)*e*.82)}x.closePath();x.shadowColor='rgba(70,60,50,.55)';x.shadowBlur=4;x.fillStyle=tn(c,-.09+(q()-.5)*.05);x.fill();x.shadowColor='transparent'}}\n"
            "      else{R(0,0,A,B,k==='renga'?'#d4c8b8':tn(base,k==='yu'?-.2:k==='ilb'?-.06:k==='nobe'?-.17:-.11))/* the joints */;const P=PX;\n"
            "        if(k==='ilb')rows(0,A,()=>.04*P,(W,r)=>bond(.08*P,r)(W),vary(.03));\n"
            "        if(k==='renga'){const e=.034*P,col=vary(.08,.02);[[0,e],[A-e,A]].forEach(([a,b])=>rows(a,b,()=>.07*P,()=>[],col,1.2));rows(e,A-e,()=>.034*P,(W,r)=>bond(.07*P,r)(W),col,1.2)}\n"
            "        if(k==='kiri')rows(0,A,()=>(.12+.08*q())*P,W=>[W*(.3+.4*q())],vary(.06),2);\n"
            "        if(k==='nobe'){const e=.045*P,col=vary(.14,.02);[[0,e],[A-e,A]].forEach(([a,b])=>rows(a,b,()=>(.16+.14*q())*P,()=>[],col,1.5));rows(e,A-e,()=>(.04+.1*q())*P,split,col,1.5)}\n"
            "        if(k==='yu')rows(0,A,()=>(.045+.03*q())*P,W=>{const a=[];for(let t=(.03+.05*q())*P;t<W-.04*P;t+=(.06+.05*q())*P)a.push(t);return a},()=>tn(base,-.05+(q()-.5)*.08),2,5)}\n"
            "      x.setTransform(1,0,0,1,0,0);const DM=new THREE.Color('#c2b19d').multiplyScalar(.7),sdC=new THREE.Color(base);\n"
            "      if(winter){/* damp */x.globalCompositeOperation='multiply';x.fillStyle='#'+DM.getHexString();x.fillRect(0,0,cv.width,cv.height);x.globalCompositeOperation='source-over';sdC.multiply(DM);\n"
            "        const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);\n"
            "        for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}\n"
            "        const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';\n"
            "        /* the walking line shovelled clean */s.globalCompositeOperation='destination-out';s.filter='blur(2px)';s.lineWidth=SH;way();s.stroke();\n"
            "        /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,.45)';s.lineWidth=SH+8;way();s.stroke();s.filter='none';x.drawImage(sn,0,0)}\n"
            "      const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:winter?.55:k==='yu'?.45:.88}),sd=new THREE.MeshStandardMaterial({color:sdC,roughness:.9});\n"
            "      RS.forEach(([sx,sz,X,y,Z,h=.012])=>{const g=new THREE.BoxGeometry(sx,h+.003,sz);g.translate(X,y+(h-.003)/2,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);\n"
            "        const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})};\n")


# 7: the paving of 5, built in the town's own low-poly style: [stone, bed (the joints), edging, joint, edging width] by paving kind; the course pattern is in the JS
PK7 = dict(nobe=('#d2ccc1', '#aea89c', '#c2bcb0', .01, .03), kiri=('#ece5d9', '#c9bfad', '#ddd4c4', .009, .032), yu=('#bfb8ab', '#9e988c', '#aaa396', .009, .028),
           renga=('#cf8a69', '#eadfd2', '#b8735a', .006, .026), tsuchi=('#dbc69e', '#dbc69e', '#a58262', 0, .022))


def pave7_js(name='wayP', pv='PV7', v8=False):
    pk = ','.join("%s:['%s','%s','%s',%g,%g]" % ((k,) + v) for k, v in PK7.items())
    return ("    /* [44] a landmark footpath (from its way in to the street; zoo2's from its gate) built in the town's own low-poly style, in a paving that fits the landmark (" + pv + "; the rest concrete slabs\n"
            "       in the path's own stone c, as the houses' approaches): a bed in the joints' colour (the old slab: 3 mm under the ground to h above it), on it slightly raised, bevelled stones in a few sizes with\n"
            "       narrow joints (延段 granite at a temple, large dressed stones at a castle, setts at an onsen, red brick at the Western-style ones; none on a park's 真砂土), an edging along both sides\n"
            "       (kerb stones, a brick course, timber in a park) a little into the ground. In winter the walking line is cleared: the stones a little darker with a faint sheen, snow left in the joints, soft rounded\n"
            "       banks over the edging. W maps the path's own (u across, v along) to the plan; u0..u1 by v0..v1 the bed, e0..e1 where the edging and the stones run; y the ground; kept out of the app's snow cover */\n"
            "    const " + pv + "=" + '{' + ','.join("%s:'%s'" % kv for kv in PAVE[5].items()) + '},PK7={' + pk + '},\n'
            "      " + name + "=(W,u0,u1,v0,v1,e0,e1,y,h,c,lm,seed" + (",k0=e0,k1=e1" if v8 else "") + ")=>{const k=" + pv + "[lm]||'ilb',[cS,cB,cE,g,ew]=PK7[k]||[c,'#bdb8ad','#e7e3db',.008,.024],q=rng(seed),G=[],tc=new THREE.Color(),alZ=Math.abs(W(0,1)[1]-W(0,0)[1])>.5,\n"
            "        tone=(col,d)=>'#'+new THREE.Color(col).offsetHSL(0,0,d).getHexString(),\n"
            "        /* a block over a0..a1 by b0..b1 from y0 to y1, its top drawn in by bv on every side (a bevel) */\n"
            "        st=(a0,a1,b0,b1,y0,y1,col,bv)=>{const p=W(a0,b0),r=W(a1,b1),X0=Math.min(p[0],r[0]),X1=Math.max(p[0],r[0]),Z0=Math.min(p[1],r[1]),Z1=Math.max(p[1],r[1]),xm=(X0+X1)/2,zm=(Z0+Z1)/2,\n"
            "          gm=new THREE.BoxGeometry(X1-X0,y1-y0,Z1-Z0).translate(xm,(y0+y1)/2,zm),P=gm.attributes.position;if(bv){for(let i=0;i<P.count;i++)if(P.getY(i)>(y0+y1)/2){P.setX(i,P.getX(i)+(P.getX(i)<xm?bv:-bv));P.setZ(i,P.getZ(i)+(P.getZ(i)<zm?bv:-bv))}gm.computeVertexNormals()}\n"
            "          tc.set(col);gm.setAttribute('color',new THREE.Float32BufferAttribute(Array.from({length:P.count},()=>[tc.r,tc.g,tc.b]).flat(),3));G.push(gm)},\n"
            "        /* the courses: each row's length and where it is cut across (w: the stones' span) */\n"
            "        row={nobe:[()=>.07+.07*q(),w=>{const n=1+Math.floor(q()*3);return [...Array(n-1)].map((_,i)=>w*(i+1+(q()-.5)*.5)/n)}],kiri:[()=>.15+.06*q(),w=>[w*(.35+.3*q())]],\n"
            "          yu:[()=>.065+.02*q(),w=>{const a=[];for(let t=.065+.02*q();t<w-.05;t+=.07+.02*q())a.push(t);return a}],renga:[()=>.046,(w,r)=>{const a=[];for(let t=(r%2)*.046;t<w-.02;t+=.092)if(t>.02)a.push(t);return a}],\n"
            "          ilb:[()=>.11,(w,r)=>{const a=[];for(let t=(r%2)*.085;t<w-.03;t+=.17)if(t>.03)a.push(t);return a}]}[k],\n"
            "        /* edging pieces' lengths */el={nobe:()=>.16+.08*q(),kiri:()=>.2,yu:()=>.09+.03*q(),renga:()=>.092,ilb:()=>.3,tsuchi:()=>.3}[k];\n"
            "      /* the bed: in winter the joints keep a little snow (the cleared 真砂土 only darker) */st(u0,u1,v0,v1,y-.003,y+h,winter?(k==='tsuchi'?tone(cB,-.05):'#e4e9ef'):cB,0);\n"
            "      const ed=e1-e0>.05;if(ed)[[u0-.004,u0+ew],[u1-ew,u1+.004]].forEach(([a,b])=>{for(let v=e0;v<e1-.01;){const l=Math.min(el(),e1-v);st(a,b,v,v+l-(k==='tsuchi'?.004:g),y-.006,y+h+.013,winter?'#'+new THREE.Color(cE).lerp(new THREE.Color('#f2f5f9'),.45).getHexString():cE,.003);v+=l}});\n"
            "      if(row){const a0=u0+ew+g/2,w=u1-ew-g/2-a0;for(let v=e0+.008,r=0;;r++){const l=Math.min(row[0](),e1-.002-v);if(l<.025)break;let p=0;[...row[1](w,r),w].forEach(e=>{if(e-p-g>.015){const s=Math.min(e-p-g,l-g);\n"
            "          st(a0+p+g/2,a0+e-g/2,v+g/2,v+l-g/2,y+h-.003,y+h+.004,'#'+new THREE.Color(tone(cS,(q()-.5)*.06)).multiplyScalar(winter?.8:1).getHexString(),Math.min(.004,s/5))}p=e});v+=l}}\n"
            "      const m=new THREE.Mesh(BGU.mergeGeometries(G,false),new THREE.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:winter?.5:.9}));m.receiveShadow=m.castShadow=true;m.userData.nosnow=1;world.add(m);\n"
            "      /* winter: soft rounded snow banks along both edges, over the edging" + (" (from k0 to k1: they stop short of anything beside the path's end)" if v8 else "") + " */\n"
            "      if(winter&&ed" + ("&&k1-k0>.08" if v8 else "") + "){const B=[];[u0+ew/2,u1-ew/2].forEach(uc=>{const L=" + ("k1-k0" if v8 else "e1-e0") + ",b=new THREE.CapsuleGeometry(.04,Math.max(.001,L-.08),4,8);if(alZ)b.rotateX(Math.PI/2);else b.rotateZ(Math.PI/2);b.scale(1,.5,1);\n"
            "          const [X,Z]=W(uc,(" + ("k0+k1" if v8 else "e0+e1") + ")/2);B.push(b.translate(X,y+h+.004,Z))});const bk=new THREE.Mesh(BGU.mergeGeometries(B,false),new THREE.MeshStandardMaterial({color:'#f2f5f9',roughness:1}));bk.receiveShadow=true;bk.userData.nosnow=1;world.add(bk)}};\n")


def wayw_js(v, name='wayW'):
    P = VARIANTS[v]
    wet = '' if P['wet'] == 1 else '.multiplyScalar(%s)' % P['wet']
    joint = "tone(-.04);x.fillRect(0,0,cv.width,cv.height);x.fillStyle='rgba(232,237,244,.5)'" if P['jd'] else 'tone(-.04)'
    dust = ("\n      /* a thin dusting left on the stones near the joints */for(let i=0;i<cv.width*cv.height/240;i++){const r=1+q()*1.5;x.fillStyle='rgba(236,240,246,.25)';x.beginPath();x.ellipse(Math.round(q()*cv.width/fs)*fs+(q()-.5)*4,q()*cv.height,r,r*.7,0,0,6.2832);x.fill()}"
            if P['jd'] else '')
    tread = ("\n      /* trodden snow left in patches */s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let k=1;k<CL.length;k++){const [a0,b0]=U(CL[k-1]),[a1,b1]=U(CL[k]),L=Math.hypot(a1-a0,b1-b0);\n"
             "        for(let i=0;i<L/%s;i++){const t=q(),o=(q()-.5)*%s*SH,r=3+q()*12;s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.3+q()*.4})`;s.beginPath();s.ellipse(a0+(a1-a0)*t-(b1-b0)/L*o,b0+(b1-b0)*t+(a1-a0)/L*o,r,r*.6,q()*3,0,6.2832);s.fill()}}"
             % (('12' if P['tr'] == 1 else '%g' % (12 / P['tr'])), '%g' % P['sp'])) if P['tr'] else ''
    what = P['note']
    return ("    /* [44] a footpath's paving in winter: damp flagstones in the path's own stone (c, darkened by the wet), " + what + ";\n"
            "       one plan texture over the whole way (RS its slabs [sx,sz,X,y,Z,h], axis-aligned, 3 mm under to h above y; CL its centre line; w its width), kept out of the app's snow cover (it would whiten them flat) */\n"
            "    const " + name + "=(RS,CL,w,c,seed)=>{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,\n"
            "        cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(seed),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*%g*PX,\n" % P['sh'] +
            "        dm=new THREE.Color(c).multiply(new THREE.Color('#c2b19d'))" + wet + ",tone=k=>'#'+dm.clone().offsetHSL(0,0,k).getHexString();\n"
            "      /* damp paving: flagstones in three tones of the stone, the joints " + ("white with the snow left in them" if P['jd'] else "darker") + " */\n"
            "      x.fillStyle=" + joint + ";x.fillRect(0,0,cv.width,cv.height);const fs=PX*.09;for(let v=0,r=0;v<cv.height;v+=fs,r++)for(let u=-(r%2)*fs/2;u<cv.width;u+=fs){const t=q();x.fillStyle=tone(t<.33?.02:t<.66?0:.035);x.fillRect(u+1.5,v+1.5,fs-3,fs-3)}" + dust + "\n"
            "      const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);\n"
            "      for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}\n"
            "      const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';\n"
            "      /* " + ("cleared across the whole width" if P['sh'] >= 1 else "swept down the middle") + " */s.globalCompositeOperation='destination-out';s.filter='blur(%dpx)';s.lineWidth=SH;way();s.stroke();" % P['bl'] + tread + "\n"
            "      /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,%g)';s.lineWidth=SH+%d;way();s.stroke();s.filter='none';x.drawImage(sn,0,0);\n" % P['ed'] +
            "      const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:%g}),sd=new THREE.MeshStandardMaterial({color:tone(0),roughness:.9});\n" % P['ro'] +
            "      RS.forEach(([sx,sz,X,y,Z,h=.012])=>{const g=new THREE.BoxGeometry(sx,h+.003,sz);g.translate(X,y+(h-.003)/2,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);\n"
            "        const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})};\n")


LG0 = '    const lgDraw=R=>{const a=APR.find(a=>a.R===R);if(!a||a.sp.own||a.sea!==undefined||!a.fo.d)return;const {S,W,vr,flat,sp,sp2,y}=a,'
FPDEF = ('\n        /* a footpath from v0 to v1 across u0..u1: a slab of paving stones h high in c, in winter its cleared way (wayW) */\n'
         '        FP=(u0,u1,v0,v1,h,c)=>{if(!winter){B2(u0,u1,v0,v1,h,c);return}if(u1-u0<.002||v1-v0<.002)return;const e0=W(u0,v0),e1=W(u1,v1);\n'
         '          wayW([[Math.abs(e1[0]-e0[0]),Math.abs(e1[1]-e0[1]),(e0[0]+e1[0])/2,y,(e0[1]+e1[1])/2,h]],[W((u0+u1)/2,v0),W((u0+u1)/2,v1)],u1-u0,c,hash(R.lm+R.gi*31+R.gj+u0))},')
WK = ("(sp.wk||[]).forEach(([w0,w1,h=.012,v0=S/2-.06,c='#dedad2',e])=>{if(!e)B2(w0,w1,v0,vEnd,h,c)});return}",
      "(sp.wk||[]).forEach(([w0,w1,h=.012,v0=S/2-.06,c='#dedad2',e])=>{if(!e)FP(w0,w1,v0,vEnd,h,c)});return}")
SP2 = ("B2(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,sp.h||.012,sp.c||'#dedad2');return}",
       "FP(sp2[0],sp2[1],sp.v0!==undefined?sp.v0:R.lm==='wheel'?Math.abs(a.cf)*.45+Math.abs(a.sf)*.8-.02:S/2-.06,vEnd,sp.h||.012,sp.c||'#dedad2');return}")
ZOO_OLD = ("      else{const xs=RS.flatMap(r=>[r[2]-r[0]/2,r[2]+r[0]/2]),zs=RS.flatMap(r=>[r[4]-r[1]/2,r[4]+r[1]/2]),X0=Math.min(...xs),Z0=Math.min(...zs),SX=Math.max(...xs)-X0,SZ=Math.max(...zs)-Z0,PX=160,\n          cv=document.createElement('canvas');cv.width=Math.ceil(SX*PX);cv.height=Math.ceil(SZ*PX);const x=cv.getContext('2d'),q=rng(0x2f0),U=([px,pz])=>[(px-X0)*PX,(pz-Z0)*PX],SH=w*.55*PX;\n        /* damp paving: flagstones in three warm greys, darkened by the wet */\n        x.fillStyle='#a89b8b';x.fillRect(0,0,cv.width,cv.height);const fs=PX*.09;for(let v=0,r=0;v<cv.height;v+=fs,r++)for(let u=-(r%2)*fs/2;u<cv.width;u+=fs){const t=q();x.fillStyle=t<.33?'#b9ad9d':t<.66?'#b3a696':'#bfb3a3';x.fillRect(u+1.5,v+1.5,fs-3,fs-3)}\n        const sn=document.createElement('canvas');sn.width=cv.width;sn.height=cv.height;const s=sn.getContext('2d');s.fillStyle=SNW;s.fillRect(0,0,sn.width,sn.height);\n        for(let i=0;i<sn.width*sn.height/600;i++){const r=6+q()*20;s.fillStyle=q()<.5?'rgba(150,166,188,.08)':'rgba(250,252,255,.16)';s.beginPath();s.ellipse(q()*sn.width,q()*sn.height,r,r*.6,q()*3,0,6.2832);s.fill()}\n        const way=()=>{s.beginPath();CL.forEach((p,i)=>{const [u,v]=U(p);i?s.lineTo(u,v):s.moveTo(u,v)})};s.lineCap=s.lineJoin='round';\n        /* swept down the middle */s.globalCompositeOperation='destination-out';s.filter='blur(6px)';s.lineWidth=SH;way();s.stroke();\n        /* trodden snow left in patches */s.globalCompositeOperation='source-over';s.filter='blur(3px)';for(let k=1;k<CL.length;k++){const [a0,b0]=U(CL[k-1]),[a1,b1]=U(CL[k]),L=Math.hypot(a1-a0,b1-b0);\n          for(let i=0;i<L/12;i++){const t=q(),o=(q()-.5)*1.25*SH,r=3+q()*12;s.fillStyle=`rgba(${q()<.5?'214,222,232':'196,206,219'},${.3+q()*.4})`;s.beginPath();s.ellipse(a0+(a1-a0)*t-(b1-b0)/L*o,b0+(b1-b0)*t+(a1-a0)/L*o,r,r*.6,q()*3,0,6.2832);s.fill()}}\n        /* the banks' shaded edges */s.globalCompositeOperation='source-atop';s.filter='blur(4px)';s.strokeStyle='rgba(112,130,155,.3)';s.lineWidth=SH+16;way();s.stroke();s.filter='none';x.drawImage(sn,0,0);\n        const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const top=new THREE.MeshStandardMaterial({map:tx,roughness:.92}),sd=new THREE.MeshStandardMaterial({color:'#b3a898',roughness:.9});\n        RS.forEach(([sx,sz,X,y,Z])=>{const g=new THREE.BoxGeometry(sx,.015,sz);g.translate(X,y+.0045,Z);const p=g.attributes.position,uv=g.attributes.uv;for(let i=8;i<12;i++)uv.setXY(i,(p.getX(i)-X0)/SX,1-(p.getZ(i)-Z0)/SZ);\n          const m=new THREE.Mesh(g,[sd,sd,top,sd,sd,sd]);m.receiveShadow=true;m.userData.nosnow=1;world.add(m)})}}")
ZOO_NEW = "      else wayW(RS,CL,w,'#dedad2',0x2f0)}"
# 5, 6: no plain slab is left to draw (B2 goes), the path in its paving in every season
B2L = ("\n        B2=(u0,u1,v0,v1,h,col,dy=0,sk=dy?0:.003/* a slab is sunk a little into the ground, so its underside lies in no other's plane; kerbs deeper still, their ends tucked 3 mm into the landmark's ground"
       " and the pavement so no grass shows between */)=>{if(u1-u0<.002||v1-v0<.002)return;const [X,Z]=W((u0+u1)/2,(v0+v1)/2);box(u1-u0,h+sk,v1-v0,X,y+dy-sk,Z,col,{},a.f,false)},")
FPDEF5 = ('\n        /* a footpath from v0 to v1 across u0..u1: paving h high in stone c, in the landmark\'s own paving (wayW) */\n'
          '        FP=(u0,u1,v0,v1,h,c)=>{if(u1-u0<.002||v1-v0<.002)return;const e0=W(u0,v0),e1=W(u1,v1);\n'
          '          wayW([[Math.abs(e1[0]-e0[0]),Math.abs(e1[1]-e0[1]),(e0[0]+e1[0])/2,y,(e0[1]+e1[1])/2,h]],[W((u0+u1)/2,v0),W((u0+u1)/2,v1)],u1-u0,c,hash(R.lm+R.gi*31+R.gj+u0),R.lm)},')
ZOO_IF = "      if(!winter)RS.forEach(([sx,sz,X,y,Z])=>box(sx,.015,sz,X,y-.003,Z,'#dedad2',{},0,false));\n"
ZOO_NEW5 = "      wayW(RS,CL,w,'#dedad2',0x2f0,'zoo')}"
FPDEF7 = ('\n        /* a footpath from v0 to v1 across u0..u1, h high, in its stone c: built in the landmark\'s own paving (wayP), the edging and stones stopping 4 mm short of the street\'s pavement */\n'
          '        FP=(u0,u1,v0,v1,h,c)=>{if(u1-u0<.002||v1-v0<.002)return;wayP(W,u0,u1,v0,v1,v0-.004,Math.min(v1,vr)-.004,y,h,c,R.lm,hash(R.lm+R.gi*31+R.gj+u0))},')
# zoo2 in 7: each run of the path (RS: [sx,sz,X,y,Z]) a bed of 真砂土 with its edging, both stopping a path's width short of the run's ends (where the next run or the gate meets it)
ZOO_NEW7 = ("      RS.forEach(([sx,sz,X,y,Z],k)=>{const lx=sx>sz,La=(lx?sx:sz)/2,wa=(lx?sz:sx)/2;wayP((u,v)=>lx?[X+v,Z+u]:[X+u,Z+v],-wa,wa,-La,La,-La+w,La-w,y,.012,'#dedad2','zoo',0x2f0+k)})}")
# 7 draws no centre line (CL): its making goes
ZOO_NEW8 = ("      RS.forEach(([sx,sz,X,y,Z],k)=>{const lx=sx>sz,La=(lx?sx:sz)/2,wa=(lx?sz:sx)/2,Wr=(u,v)=>lx?[X+v,Z+u]:[X+u,Z+v],E=zooEnds(Wr,wa,La,y),[a,b]=E(0),[ea,eb]=E(.005),[ka,kb]=E(.035),\n"
            "          b0=Math.max(-La,a+.0025),b1=Math.min(La,b-.0025),e0=Math.max(-La+w,ea+.006),e1=Math.min(La-w,eb-.006);if(b1-b0>=.002)wayP(Wr,-wa,wa,b0,b1,e0,e1,y,.012,'#dedad2','zoo',0x2f0+k,Math.max(e0,ka+.006),Math.min(e1,kb-.006))})}")
ZOO_CN8 = "At a turn the two runs meet edge to edge, so no two tops overlap. Its paving (wayP): the park paths' decomposed granite with a timber edging, each run stopping short of a flight's foot or a wall's coping in its way (zooEnds) */"
ZOO_CL = [("const w=.36,RS=[],CL=[];", "const w=.36,RS=[];"), ("        if(gate)CL.push([x0+e[0]*s0,z0+e[1]*s0]);CL.push([x0,z0]);if(end!=null)CL.push([x0+x[0]*s1,z0+x[1]*s1])});", "        });")]
ZOO_CN7 = "At a turn the two runs meet edge to edge, so no two tops overlap. Its paving (wayP): the park paths' decomposed granite with a timber edging */"
ZOO_CN5 = "At a turn the two runs meet edge to edge, so no two tops overlap. Its paving (wayW): the park paths' decomposed granite */"
# the zoo comment in main describes the drawing that moves into wayW
ZOO_C = ("At a turn the two runs meet edge to edge, so no two tops overlap. In winter, as the heart plaza's way in: damp paving swept down the middle, snow banked along\n"
         "       both sides with trodden patches (one plan texture over the whole way), kept out of the app's snow cover */")
ZOO_CN = "At a turn the two runs meet edge to edge, so no two tops overlap. In winter its cleared way (wayW) */"


# v8 = v7, the path starting at the landmark's foot: lgFoot lists the landmark's low parts (steps, cheek walls, landings, plinths) in the path's (u,v);
# each path's bed starts 2.5 mm past the last of them in its way, the edging, stones and snow banks 6 mm further, so none of them touches a step.
FOOT_JS = ("    /* [44] the low parts in the way of a footpath (v8): lowAt lists every triangle standing 2 mm to 6 cm over the ground y inside bb (world's frame) as its box [x0,x1,z0,z1]: what was put in the\n"
           "       batches (walls, flights of steps, their cheeks and landings, kerbs) and the meshes of the world's groups (all: every one; else those of the landmark just drawn, back to the last one before it). uvOf turns such a box into\n"
           "       a path's own frame (W: (u across, v along) to the plan, a quarter turn or none). lgFoot: past the last of a landmark's steps, cheek walls, landings and plinth within 40 cm of where its footpath\n"
           "       was meant to start, in the path's width widened by m: the bed abuts the bottom step, the edging and stones and (3 cm wider) the snow banks stop short of it and of anything beside them */\n"
           "    const lowAt=(bb,y,all)=>{const T=[],a=new THREE.Vector3(),M=new THREE.Matrix4(),I=new THREE.Matrix4(),Wi=(world.updateWorldMatrix(true,false),world.matrixWorld.clone().invert()),y0=y+.002,y1=y+.06,ob=new THREE.Box3(),\n"
           "        tri=(g,m)=>{const p=g.attributes.position,ix=g.index,n=ix?ix.count:p.count;for(let i=0;i+2<n;i+=3){let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9,h0=1e9,h1=-1e9;\n"
           "          for(let k=0;k<3;k++){a.fromBufferAttribute(p,ix?ix.getX(i+k):i+k);if(m)a.applyMatrix4(m);x0=Math.min(x0,a.x);x1=Math.max(x1,a.x);z0=Math.min(z0,a.z);z1=Math.max(z1,a.z);h0=Math.min(h0,a.y);h1=Math.max(h1,a.y)}\n"
           "          if(h1>y0&&h0<y1&&x1>bb.min.x&&x0<bb.max.x&&z1>bb.min.z&&z0<bb.max.z)T.push([x0,x1,z0,z1])}};\n"
           "      for(const b of B.values())b.g.forEach(g=>{if(!g.boundingBox)g.computeBoundingBox();if(g.boundingBox.intersectsBox(bb))tri(g)});\n"
           "      for(let i=world.children.length-1;i>=0;i--){const o=world.children[i];if(!o.isGroup)continue;if(!all&&o.userData.rvLm)break;o.updateWorldMatrix(false,true);if(!ob.setFromObject(o).intersectsBox(bb))continue;\n"
           "        o.traverse(m=>{if(!m.isMesh)return;M.multiplyMatrices(Wi,m.matrixWorld);if(m.isInstancedMesh)for(let j=0;j<m.count;j++){m.getMatrixAt(j,I);tri(m.geometry,I.premultiply(M))}else tri(m.geometry,M)})}\n"
           "      return T},\n"
           "      uvOf=(W,t)=>{const [cx,cz]=W(0,0),[ux,uz]=W(1,0),[vx,vz]=W(0,1),U=[],V=[];[[t[0],t[2]],[t[1],t[3]]].forEach(([x,z])=>{U.push((x-cx)*(ux-cx)+(z-cz)*(uz-cz));V.push((x-cx)*(vx-cx)+(z-cz)*(vz-cz))});\n"
           "        return [Math.min(...U),Math.max(...U),Math.min(...V),Math.max(...V)]},\n"
           "      boxUV=(W,u0,u1,v0,v1,y)=>{const P=[W(u0,v0),W(u1,v1)];return new THREE.Box3(new THREE.Vector3(Math.min(P[0][0],P[1][0]),y,Math.min(P[0][1],P[1][1])),new THREE.Vector3(Math.max(P[0][0],P[1][0]),y+.1,Math.max(P[0][1],P[1][1])))},\n"
           "      lgFoot=(W,S,ve,y)=>{const T=lowAt(boxUV(W,-S/2,S/2,-S/2,ve,y),y,false).map(t=>uvOf(W,t));return (u0,u1,v0,m)=>T.reduce((f,t)=>t[1]>u0-m&&t[0]<u1+m&&t[3]>v0-.4&&t[2]<v0+.4?Math.max(f,t[3]):f,-1e9)};\n")
FOOT_ZOO = ("    /* a zoo2 run (v8): its two ends stop at whatever stands in its way within 40 cm of them (the foot of a broad flight, the coping of a notch's wall): its bed 2.5 mm off, edging and banks 6 mm off */\n"
           "    const zooEnds=(W,wa,La,y)=>{const T=lowAt(boxUV(W,-wa-.04,wa+.04,-La-.1,La+.1,y),y,true).map(t=>uvOf(W,t));return m=>{let a=-1e9,b=1e9;T.forEach(([u0,u1,v0,v1])=>{if(u1<=-wa-m||u0>=wa+m||v1<=-La||v0>=La)return;\n"
           "        if(v0+v1>0){if(v0>La-.4)b=Math.min(b,v0)}else if(v1<-La+.4)a=Math.max(a,v1)});return [a,b]}};\n")
FPDEF8 = ('\n        /* a footpath from v0 to v1 across u0..u1, h high, in its stone c, in the landmark\'s own paving (wayP): it starts at the landmark\'s foot (the bed 2.5 mm past its bottom step, the edging, stones\n'
          '           and banks 6 mm past it) and the edging and stones stop 4 mm short of the street\'s pavement */\n'
          '        FT=[],FP=(u0,u1,v0,v1,h,c)=>{const ft=FT[0]||(FT[0]=lgFoot(W,S,vEnd,y)),b0=Math.max(v0,ft(u0,u1,v0,0)+.0025),e0=Math.max(v0-.004,ft(u0,u1,v0,.005)+.006),k0=Math.max(e0,ft(u0,u1,v0,.035)+.006);if(u1-u0<.002||v1-b0<.002)return;\n'
          '          wayP(W,u0,u1,b0,v1,e0,Math.min(v1,vr)-.004,y,h,c,R.lm,hash(R.lm+R.gi*31+R.gj+u0),k0)},')


# zoostairs: the zoo path's flight down a notch (SR.zp) stood with its bottom step 4 cm from the notch's end wall, so there was no floor at its foot (336). Its head and top entrance stay where they were
# (the top step at the path's edge); it is shortened from .28 to .18 (as steep as the app's own shortest flights, those climbing back past a door), so its foot lands at -.36 and a 14 cm floor (about the
# flight's width) lies before the end wall at the lower level, open along its side to the lower area as the rest of the notch's floor.
ZS_OLD = "Lr=SR.mid?(far?.47-(dm+DW):SR.zp?.28:.3):.38,/* [stairpath] under a footpath the top step ends at the path's edge */"
ZS_NEW = "Lr=SR.mid?(far?.47-(dm+DW):SR.zp?.18:.3):.38,/* [stairpath] under a footpath the top step ends at the path's edge; the flight is short (as one climbing back past a door), so its foot has a floor before the notch's end */"

# v9 = v8 with the paving from the real entrance (351): where a landmark laid its own plain path from its door to the plot's edge (white under snow in winter, so the paving seemed to stop
# short of the entrance), that path goes and the footpath (wayP: stones, edging, banks) is laid from the entrance (LMG v0; lgFoot still stops it at whatever stands there).
#   onsen: from the curtained door (the bath's rocks reached 9 cm into the path's width, so the open-air bath with its screen and steam moves 14 cm aside, bx .45 -> .59); the two people on the path stand on the setts (the one at the side moved 4 cm in, off the snow bank)
#   castle: its lawn (a slab 3 cm over the ground, at whose edge the path stopped) is let into the ground as the onsen's (LFL: the whole castle 3 cm down, the ground under it 3 cm short, the lawn over the whole
#   plot, so its top is the ground's, in the ground's own colour and snow), and the path runs flat from the street to the gate's stone portal (front .755); the 4 cm passage under the arch to the door keeps a threshold
#   of the old pale paving, out of the snow cover; the visitors stand on the stones
#   lowAt passes over people (a person stands on a path, it does not end it)
V9 = [("B(.3,.034,1.15,'#c9c1b0',0,0,.38,{},false);/* the stone path runs from the street right up to the curtained door */",
       "/* the stone path from the street right up to the curtained door is the landmark's footpath (lgDraw, LMG.onsen.v0) */"),
      ("onsen:{w:.3,c:'#c9c1b0',h:.004,v0:.955/* the inn's own stone path, at its own width, on to the street (no driveway), level with the inn's path */}",
       "onsen:{w:.3,c:'#c9c1b0',h:.004,v0:-.195/* the inn's stone path, at its own width, from its curtained door on to the street (no driveway) */}"),
      ("{const bx=.45,bz=.28;", "{const bx=.59,bz=.28;/* the rocks' ring kept 2 cm clear of the path's snow banks */"),
      ("person(.05,.7,'#2b4a7a');person(-.1,.4,'#e86f9a',.9)}", "person(.05,.7,'#2b4a7a').position.y=.0105;person(-.06,.4,'#e86f9a',.9).position.y=.0105/* on the setts, clear of the snow banks */}"),
      ("castle:{w:.36,c:'#d2cabb'}", "castle:{w:.36,c:'#d2cabb',v0:.755/* from the gate's portal */}"),
      ("LFL={hall:.02,hospital:.02,onsen:.03},", "LFL={hall:.02,hospital:.02,onsen:.03,castle:.03},"),
      ("lawnSlab(x,y,z,face,-.96,.96,-.96,.96,.03);\n        const GZ=G0.z", "lawnSlab(x,y,z,face,-1,1,-1,1,.03);/* the whole plot, as the ground under it stops 3 cm short */\n        const GZ=G0.z"),
      ("B(.24,.012,.955-GZ-.004,Pv.pave,0,GY,(GZ+.004+.955)/2,{},false);/* the pale path from the street to the gate (top .042) */",
       "B(.148,.012,PZ0-.0005-GZ-.004,Pv.pave,0,GY,(GZ+.004+PZ0-.0005)/2,{},false).userData.nosnow=1;/* the threshold under the arch, from the door to the portal's front (the footpath goes on from there; top .042) */"),
      ("p.position.y=GY+.012-.028", "p.position.y=GY+.0165-.028/* on the footpath's stones */")]
LOWP = ("if(!m.isMesh)return;M.multiplyMatrices", "if(!m.isMesh||m.parent.userData.person/* people stand on a path, they do not end it */)return;M.multiplyMatrices")


# 10, 11: the onsen's entrance. The ground floor's box becomes a back block, two front pieces and a lintel round a doorway .2 wide, .22 high and .06 deep (no face of one lies in another's plane:
# they only abut). In it a floor and, out to the setts, a step .3 wide (the path's width) 2 cm high, clear of the bay posts; two lattice doors on their tracks; a noren (♨, three panels) hanging from
# a rod between the bay posts; a red paper lantern hanging from the eaves' underside each side. 11 adds a gabled porch roof over the door, held by two brackets from the bay posts.
ENT_BOX = ("B(1.3,.28,.5,'#f1ead9',0,.03,-.45);",
           "B(1.3,.28,.44,'#f1ead9',0,.03,-.48);[-1,1].forEach(e=>B(.55,.28,.06,'#f1ead9',e*.375,.03,-.23));B(.2,.06,.06,'#f1ead9',0,.25,-.23);/* round the doorway in the middle bay */")
ENT_OLD = "/* noren curtain with the hot-spring mark */sign('♨','#2b4a7a','#ffffff',.16,.14,0,.17,-.19);"
PORCH = ("{/* the porch: a gabled roof (ridge .30, under the eaves' .31; eaves .262 at x .155) from z -.18 to -.05, its two sides stopping 3 mm short of the ridge under a ridge beam\n"
         "           (so no two faces share a plane), and a timber bracket under each side from the bay post */\n"
         "          const t=.01,y0=.262,y1=.3,X=.155,th=Math.atan2(y1-y0,X),L=Math.hypot(X,y1-y0)-.006,D=.13,zc=-.115;\n"
         "          [-1,1].forEach(e=>{add(new THREE.BoxGeometry(L,t,D),rf,e*(X/2+.003*Math.cos(th)-Math.sin(th)*t/2),(y0+y1)/2-.003*Math.sin(th)-Math.cos(th)*t/2,zc).rotation.z=-e*th;B(.012,.012,.145,wd,e*.12,y1-(y1-y0)*.12/X-t/Math.cos(th)-.012,-.1275)});\n"
         "          B(.024,.019,D+.008,rf,0,.287,zc)}")


def ent_js(porch):
    """the doorway's fittings; porch: False, True, or a JS condition for the porch roof"""
    pc = '' if not porch else PORCH if porch is True else 'if(' + porch + ')' + PORCH
    return ("/* the way in: a recessed doorway in the middle bay with lattice sliding doors, a noren with the hot-spring mark, a low stone step out to the setts, a paper lantern each side */\n"
            "        {B(.198,.02,.079,'#8a857c',0,.03,-.2195);B(.3,.02,.04,'#8a857c',0,.03,-.16);/* the floor in the doorway and the step in front of it, 3 mm clear of the bay posts */\n"
            "          const cv=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t},\n"
            "            dt=cv(64,128,x=>{x.fillStyle='#efe4c8';x.fillRect(0,0,64,128);x.fillStyle='#7a4a2e';[[0,0,64,6],[0,122,64,6],[0,0,6,128],[58,0,6,128],[0,40,64,3],[0,84,64,3],[0,96,64,32]].forEach(r=>x.fillRect(...r));for(let i=1;i<6;i++)x.fillRect(i*64/6-1.5,0,3,96)}),\n"
            "            nt=cv(128,64,x=>{x.fillStyle='#2b4a7a';x.fillRect(0,0,128,64);x.clearRect(42,16,2,48);x.clearRect(85,16,2,48);x.fillStyle='#ffffff';x.font='bold 34px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('♨',64,38)}),\n"
            "            M=(t,o)=>new THREE.MeshStandardMaterial(Object.assign({map:t,roughness:.8},o,lit?{emissive:'#ffffff',emissiveMap:t,emissiveIntensity:.5}:{}));\n"
            "          /* the doors on their two tracks, the one behind the other, their faces 2.5 mm off the jambs' */[[-1,-.254],[1,-.2465]].forEach(([e,z])=>add(new THREE.BoxGeometry(.104,.2,.007),M(dt,{}),e*.049,.15,z,{},false));\n"
            "          /* the noren on its rod between the bay posts */rod(-.12,.255,-.19,.12,.255,-.19,.004,wd);add(new THREE.PlaneGeometry(.21,.085),M(nt,{alphaTest:.5,side:THREE.DoubleSide}),0,.2075,-.19,{},false);\n"
            "          /* paper lanterns from the eaves, each hook ending inside its top cap */[-1,1].forEach(e=>{rod(e*.19,.31,-.175,e*.19,.275,-.175,.0015,'#2b2e33');add(SPH(.02,10,8).scale(1,1.3,1),lit?winLit:'#d9483b',e*.19,.25,-.175,lit?emis:{});\n"
            "            [.219,.272].forEach(y=>CY(.012,.012,.006,8,'#2b2e33',e*.19,y,-.175));if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(e*.19,.25,-.175);sp.scale.setScalar(.25);g.add(sp)}});\n"
            "          " + pc + "}")


def edits(v, parts):
    E = []
    if v == 'zoostairs':
        return [(ZS_OLD, ZS_NEW)]
    if v >= 8:
        E += [(ZS_OLD, ZS_NEW)]
    if v >= 9 and 'lg' in parts:
        E += V9
    if v >= 10 and 'lg' in parts:
        E += [ENT_BOX, (ENT_OLD, ent_js(v == 11))]
    if v >= 7:
        v8 = v >= 8
        if 'lg' in parts:
            foot = FOOT_JS.replace(*LOWP) if v >= 9 else FOOT_JS
            E += [(LG0, pave7_js(v8=v8) + (foot + (FOOT_ZOO if 'zoo' in parts else '') if v8 else '') + LG0 + (FPDEF8 if v8 else FPDEF7)), (B2L, ''), WK, SP2]
        if 'zoo' in parts:
            E += [(ZOO_C, ZOO_CN8 if v8 else ZOO_CN7), (ZOO_IF + ZOO_OLD, ZOO_NEW8 if v8 else ZOO_NEW7)] + ZOO_CL
        return E
    if v >= 5:
        if 'lg' in parts:
            E += [(LG0, pave_js(v) + LG0 + FPDEF5), (B2L, ''), WK, SP2]
        if 'zoo' in parts:
            E += [(ZOO_C, ZOO_CN5), (ZOO_IF + ZOO_OLD, ZOO_NEW5)]
        return E
    if 'lg' in parts:
        E += [(LG0, wayw_js(v) + LG0 + FPDEF), WK, SP2]
    if 'zoo' in parts:
        E += [(ZOO_C, ZOO_CN), (ZOO_OLD, ZOO_NEW)]
    return E


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', required=True, type=lambda x: x if x == 'zoostairs' else int(x), choices=sorted(VARIANTS) + sorted(PAVE) + [7, 8, 9, 10, 11, 'zoostairs'])
    ap.add_argument('--part', default='lg,zoo')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    a = ap.parse_args()
    parts = a.part.split(',')
    if any(p not in ('lg', 'zoo') for p in parts) or ('zoo' in parts and 'lg' not in parts):
        print('parts: lg or lg,zoo'); return 2
    s = open(a.src, encoding='utf-8').read()
    R = edits(a.variant, parts)
    for o, n in R:
        c = s.count(o)
        print('%d  %s' % (c, o[:70].replace(chr(10), ' ')))
        if c != 1:
            print('anchor not exact-once; nothing written'); return 1
    if a.check:
        print('ok: all anchors exact-once in', a.src, '(variant %s, parts %s)' % (a.variant, a.part)); return 0
    if not a.o:
        print('-o OUT is required'); return 2
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        print('refusing to write the main app'); return 2
    for o, n in R:
        s = s.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, '(variant %s, parts %s)' % (a.variant, a.part)); return 0


if __name__ == '__main__':
    sys.exit(main())

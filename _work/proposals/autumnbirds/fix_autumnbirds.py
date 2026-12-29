#!/usr/bin/env python3
"""[autumnbirds] 秋の鳥がよく分からない (user remark 12/11).

Cause: in an inland autumn town from October on (and in an autumn named by a character) the 空をわたる鳥 are the winter sparrows: a mid-brown
(#7a5638) body on the swallow's long swept wings. Against the straw-coloured autumn grass and the orange evening light the brown hardly shows, the
shape is neither a sparrow nor a swallow (at the usual distance it reads as a brown hawk or a pterosaur), and the birds circle low among the
buildings, so they are mostly seen against the ground. September keeps its swallows, the sea keeps its gulls, and winter keeps its sparrows.

  python3 fix_autumnbirds.py --src index.html -o OUT [--variant N]   write the patched app to OUT (--src and -o both required; refuses to write the main app)
  python3 fix_autumnbirds.py --check --src index.html [--variant N]   only verify that every anchor is found exactly once; writes nothing

Variants (autumn inland, October-November or an autumn named by a character; everything else unchanged):
  1 (default) 雁行: seven マガン in an uneven V cross the whole sky high over the island, one straight pass after another on a new heading,
    slow deep beats; grey-brown with a long dark neck, a white blaze and a pink-orange bill
  2 ムクドリの群れ: eleven starlings in a loose, breathing flock wheeling round over the town, flap-flap-glide; dark grey-brown,
    blackish head with white cheeks, orange bill, small star-shaped wings
  3 夕焼けのカラス: in the evening four ハシブトガラス (glossy black, fingered wing tips, fan tail) cross the sky going home in a loose straggle;
    in the morning and the day the 雁行 of variant 1
"""
import argparse, hashlib, os, sys

D = os.path.dirname(os.path.abspath(__file__)) + '/'
MAIN = os.path.realpath('/home/user/name-town/index.html')
CARDS = [[0, '現在', '10〜11月の内陸の秋は茶色のスズメ（ツバメ形の長い翼）が低く回る。枯れ草色の地面と夕方の光に溶ける', ''],
         [1, '雁行（マガン）', '灰褐色のマガン7羽が「く」の字に並び、島の上空をゆっくり羽ばたきながら一直線に横切る。毎回ちがう向き', 'マガンの雁行（秋の渡り、宮城・伊豆沼の飛来）'],
         [2, 'ムクドリの群れ', '黒っぽいムクドリ11羽がひとかたまりで町の上を回る。白いほお・オレンジのくちばし・三角の翼、はばたいて滑空', 'ムクドリの群飛（秋の刈田とねぐら入り前の群れ）'],
         [3, '夕焼けのカラス', '夕方は黒いハシブトガラス4羽が指のような翼先で空を横切って帰る。朝・昼は1の雁行', '童謡「夕焼け小焼け」のねぐらへ帰るカラス']]

DOC = {1: 'seven マガン crossing in a V (雁行)', 2: 'a wheeling flock of ムクドリ', 3: 'the 雁行 of マガン by day, ハシブトガラス going home in the evening'}


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file for the test page, chosen when a town is built by window.__ABV (0 = the app as it is)."""
    js = JS_EMBED
    if page:
        js = js.replace('__AV__', 'window.__ABV|0').replace('__KIND_DOC__', 'the variant chosen on the test page')
        cond = "&&(window.__ABV|0)>0"
    else:
        js = js.replace('__AV__', str(variant)).replace('__KIND_DOC__', DOC[variant])
        cond = ''
    return [
        ("""      const swal=T.mon?T.mon>=4&&T.mon<=9:T.season==='春'||T.season==='夏';""",
         """      const swal=T.mon?T.mon>=4&&T.mon<=9:T.season==='春'||T.season==='夏';
      /* [autumnbirds] an inland autumn without swallows has its own autumn birds (below) instead of the sparrows */const aut=T.season==='秋'&&!swal&&!L.all.some(c=>c.t==='sea')""" + cond + ';'),
        ("nS=seaC.length?0:5;", "nS=seaC.length||aut?0:5;"),
        ("""      if(reduce.matches)anim.push(()=>{});/* the birds keep flying""", js + """      if(reduce.matches)anim.push(()=>{});/* the birds keep flying"""),
    ]


JS_EMBED = r'''      /* [autumnbirds] autumn inland (October–November, or an autumn named by a character), in place of the brown sparrows: __KIND_DOC__
         Each kind has its own silhouette (long neck and long wings / small star-shaped wings / black fingered wings), dark enough to stand out against the
         straw-coloured autumn grass and the evening light. A formation that crosses flies above everything on the island (the tallest building or wheel,
         the mountain) and fades in and out beyond the island's edge, so it never passes through anything or pops in */
      if(aut){const AV=__AV__,dusk=T.time==='夕方',kind=AV===2?'muku':AV===3&&dusk?'karasu':'gan',fadeK=kind!=='muku',AM=[],
          am=(c,o={})=>{const m=new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.7,metalness:0,transparent:fadeK},o));AM.push(m);return m},
          ss=(a,b,x)=>{const u=Math.min(1,Math.max(0,(x-a)/(b-a)));return u*u*(3-2*u)},
          pt=(g,m,x,y,z,sx=1,sy=1,sz=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);return o},D2={side:THREE.DoubleSide};
        /* materials, one set per town (shared by the flock, so a formation fades as one) */
        const C=kind==='gan'?{body:'#5a4f45',bel:'#8a7d6c',neck:'#4a4038',face:'#f3efe6',bill:'#e79a6a',w1:'#615549',w2:'#4c433b',w3:'#2b2824',tail:'#3e3630'}
          :kind==='muku'?{body:'#4a423b',bel:'#6a6058',neck:'#2b2724',face:'#ece8e0',bill:'#f0a326',w1:'#3f3832',w2:'#3a332e',w3:'#26221f',tail:'#2b2724'}
          :{body:'#1d1c22',bel:'#1d1c22',neck:'#1d1c22',face:'#1d1c22',bill:'#141418',w1:'#202027',w2:'#1b1b21',w3:'#151519',tail:'#1b1b21'};
        const gl=kind==='karasu'?{roughness:.42,metalness:.12}:{},mB=am(C.body,gl),mE=am(C.bel,gl),mN=am(C.neck,gl),mF=am(C.face),mK=am(C.bill),mEy=am('#0e0d12',{roughness:.2}),
          m1=am(C.w1,Object.assign({},D2,gl)),m2=am(C.w2,Object.assign({},D2,gl)),m3=am(C.w3,Object.assign({},D2,gl)),mT=am(C.tail,Object.assign({},D2,gl));
        /* wings: an inner panel from the shoulder, an outer panel from the elbow, then the tips; the pieces only meet along their edges */
        const W=kind==='gan'?{i:[.06,0,0, -.06,0,0, -.045,0,.22, .06,0,0, -.045,0,.22, .045,0,.22],o:[.045,0,0, -.045,0,0, -.075,0,.12, .045,0,0, -.075,0,.12, .005,0,.13],
              t:[.005,0,.13, -.075,0,.12, -.1,0,.23],e:.22,tl:[-.11,0,.03, -.11,0,-.03, -.17,0,-.035, -.11,0,.03, -.17,0,-.035, -.17,0,.035],sc:1.12}
          :kind==='muku'?{i:[.045,0,0, -.04,0,0, -.03,0,.09, .045,0,0, -.03,0,.09, .025,0,.09],o:[.025,0,0, -.03,0,0, -.05,0,.055],t:[.025,0,0, -.05,0,.055, -.065,0,.1],e:.085,
              tl:[-.075,0,.022, -.075,0,-.022, -.12,0,-.026, -.075,0,.022, -.12,0,-.026, -.12,0,.026],sc:1.35}
          :{i:[.06,0,0, -.065,0,0, -.06,0,.18, .06,0,0, -.06,0,.18, .05,0,.18],o:[.05,0,0, -.06,0,0, -.055,0,.09, .05,0,0, -.055,0,.09, .03,0,.1],
              t:[.03,0,.1, .01,0,.1, .03,0,.19,  .01,0,.1, -.01,0,.098, -.005,0,.2,  -.01,0,.098, -.033,0,.095, -.04,0,.195,  -.033,0,.095, -.055,0,.09, -.075,0,.175],e:.18,
              tl:[-.09,0,.026, -.09,0,-.026, -.2,0,-.055, -.09,0,.026, -.2,0,-.055, -.2,0,.055],sc:1.2};
        const gI=tri(W.i),gO=tri(W.o),gT=tri(W.t),gTl=tri(W.tl);
        const mkA=()=>{const b=new THREE.Group(),roll=new THREE.Group();b.add(roll);
          if(kind==='gan'){/* マガン: grey-brown, paler below, a long dark neck held straight out, the white blaze round the pink-orange bill */
            roll.add(pt(SPH(.05,12,10),mB,0,0,0,2.5,.9,.95),pt(SPH(.045,12,10),mE,.01,-.021,0,2.2,.72,.86),pt(SPH(.022,10,8),mN,.14,.008,0,2.6,.82,.82),
              pt(SPH(.026,10,8),mN,.205,.014,0,1.25,1,.95),pt(SPH(.012,8,6),mF,.232,.012,0,.7,1.25,1.3),
              pt(new THREE.ConeGeometry(.011,.04,6).rotateZ(-Math.PI/2),mK,.248,.009,0));
            [-1,1].forEach(sd=>roll.add(pt(SPH(.0055,8,6),mEy,.215,.022,sd*.024)))}
          else if(kind==='muku'){/* ムクドリ: dark grey-brown, a blackish head with white cheeks, an orange bill, a pale rump */
            roll.add(pt(SPH(.04,12,10),mB,0,0,0,2.1,.88,.9),pt(SPH(.036,12,10),mE,.008,-.012,0,1.8,.7,.82),pt(SPH(.028,10,8),mN,.08,.014,0,1.1,1,.95),
              pt(new THREE.ConeGeometry(.009,.035,6).rotateZ(-Math.PI/2),mK,.118,.01,0),pt(SPH(.013,8,6),mF,-.055,.022,0,1.3,.5,1));
            [-1,1].forEach(sd=>{roll.add(pt(SPH(.011,8,6),mF,.078,.006,sd*.022,1.3,.9,.6),pt(SPH(.0048,8,6),mEy,.096,.024,sd*.02))})}
          else{/* ハシブトガラス: glossy black all over, a heavy arched bill, broad wings with spread finger tips, a fan of a tail */
            roll.add(pt(SPH(.045,12,10),mB,0,0,0,2.3,.95,.95),pt(SPH(.034,10,8),mN,.105,.018,0,1.05,1,.95),
              pt(new THREE.ConeGeometry(.016,.055,6).rotateZ(-Math.PI/2),mK,.15,.014,0,1,1.1,.8));
            [-1,1].forEach(sd=>roll.add(pt(SPH(.005,8,6),am('#3a3036'),.118,.03,sd*.026)))}
          roll.add(new THREE.Mesh(gTl,mT));
          const wings=[-1,1].map(sd=>{const sh=new THREE.Group();sh.position.set(0,.01,sd*.028);sh.scale.z=sd;sh.add(new THREE.Mesh(gI,m1));
            const el=new THREE.Group();el.position.z=W.e;el.add(new THREE.Mesh(gO,m2),new THREE.Mesh(gT,m3));sh.add(el);roll.add(sh);return [sh,el,sd]});
          b.traverse(m=>{if(m.isMesh)m.castShadow=!fadeK});b.scale.setScalar(W.sc);b.userData.bird=1;return [b,roll,wings]};
        /* the mountain's height under a point, from above (a cone over its foot is never lower than its concave slopes) */
        const pk=world.userData.peak,mtH=(x,z,m=0)=>mtTop&&pk?mtTop*Math.max(0,1-(Math.hypot(x-pk[0],z-pk[2])-m)/(N*.5)):0;
        if(kind==='muku'){/* a flock of eleven wheeling round over the town in a loose, breathing cloud: flap-flap-glide */
          const R=N*.17,q=rng(hash('muku|'+T.key)),K=11,off=[...Array(K)].map(()=>[(q()-.5)*2.2,(q()-.5)*.6,(q()-.5)*1.5,q()*6.28]);
          let fh=top-.3;for(let s=0;s<72;s++){const a=s/72*6.2832,px=Math.cos(a)*R,pz=Math.sin(a)*R;COL.forEach(c=>{if(px>c[0]-1.6&&px<c[3]+1.6&&pz>c[2]-1.6&&pz<c[5]+1.6)fh=Math.max(fh,c[4]+.75)});
            fh=Math.max(fh,mtH(px,pz,1.6)+.9)}
          for(let k=0;k<K;k++){const [b,roll,wings]=mkA(),o=off[k];world.add(b);
            anim.push(t=>{const a=t*.00028+o[3]*.02,cx=Math.cos(a)*R,cz=Math.sin(a)*R,hx=-Math.sin(a),hz=Math.cos(a),
                sx=o[0]+Math.sin(t*.0007+o[3])*.35,sy=o[1]+Math.sin(t*.0011+o[3]*1.3)*.12,sz=o[2]+Math.cos(t*.0008+o[3])*.3,
                cyc=(t*.00045+o[3]*.13)%1,glide=cyc>.6,f=glide?.15:Math.sin(t*.019+o[3]*2);
              b.position.set(cx+hx*sx-hz*sz,fh+R3.birdUp()+sy+Math.sin(t*.0013)*.15-(glide?0:f*.012),cz+hz*sx+hx*sz);
              b.rotation.y=-Math.atan2(hz,hx)+Math.sin(t*.0009+o[3])*.12;roll.rotation.x=-.22;
              wings.forEach(([sh,el,sd])=>{sh.rotation.x=-sd*f*.42;el.rotation.x=-f*.25})})}}
        else{/* a formation crossing the sky in one straight line, one pass after another, each on a new heading and offset:
             雁: seven in an uneven V (雁行), slow deep beats; カラス: four going home in a loose straggle, steady rowing beats.
             It flies at the height the swallows use, low enough to be seen against the town from the usual camera, and each pass is lifted just over
             whatever stands under its band (buildings, the wheel, the mountain): of five offsets the one with the lowest band is taken */
          const gan=kind==='gan',q=rng(hash('autb|'+T.key)),Lp=N*.62+2.4,spd=gan?.00075:.0008,P=2*Lp/spd+4000,t0=q()*P,h0=q()*6.28,
            F=gan?[[0,0,0],[-.55,0,.8],[-1.1,0,1.6],[-1.65,0,2.4],[-2.2,0,3.2],[-.55,0,-.8],[-1.1,0,-1.6]]
              :[[0,0,0],[-1.1,.18,.55],[-2.05,-.1,-.4],[-3.2,.12,.35]],hw=gan?3.8:1.4,PS=new Map(),TC=COL.filter(c=>c[4]+.45>top-.7);
          /* one pass: heading, offset and height (cached; a pass is the same whenever it comes round) */
          const pass=idx=>{let r=PS.get(idx);if(r)return r;const h=h0+idx*2.4,dx=Math.cos(h),dz=Math.sin(h);let best=null;
            for(let c5=0;c5<5;c5++){const ofs=(c5-2)*N*.09+(((idx*.618+h0)%1)-.5)*N*.08;let fh=top-.7;
              for(let s=-Lp;s<=Lp;s+=.3)for(let w=-hw;w<=hw;w+=.4){const px=dx*s-dz*(ofs+w),pz=dz*s+dx*(ofs+w);
                TC.forEach(c=>{if(px>c[0]-.3&&px<c[3]+.3&&pz>c[2]-.3&&pz<c[5]+.3)fh=Math.max(fh,c[4]+.45)});fh=Math.max(fh,mtH(px,pz)+.7)}
              if(!best||fh<best.fh-.05||(Math.abs(fh-best.fh)<=.05&&Math.abs(ofs)<Math.abs(best.ofs)))best={fh,ofs}}
            r={h,dx,dz,ofs:best.ofs,fh:best.fh};PS.set(idx,r);if(PS.size>8)PS.delete(PS.keys().next().value);return r};
          const fl=new THREE.Group();fl.userData.bird=1;world.add(fl);
          const bs=F.map(([x,y,z],k)=>{const [b,roll,wings]=mkA();b.position.set(x,y,z);fl.add(b);return [b,roll,wings,k]});
          anim.push(t=>{const T2=t+t0,idx=Math.floor(T2/P),u=(T2-idx*P)*spd/(2*Lp),op=ss(0,.14,u)*ss(1,.86,u);
            fl.visible=op>.004;if(!fl.visible)return;AM.forEach(m=>{m.opacity=op});
            const ps=pass(idx),s=-Lp+u*2*Lp;fl.position.set(ps.dx*s-ps.dz*ps.ofs,ps.fh+R3.birdUp(),ps.dz*s+ps.dx*ps.ofs);fl.rotation.y=-ps.h;
            bs.forEach(([b,roll,wings,k])=>{const f=Math.sin(t*(gan?.0062:.0078)+k*(gan?.55:1.9));
              b.position.y=F[k][1]+Math.sin(t*.0012+k*.8)*(gan?.04:.12)-f*.014;if(!gan)b.position.z=F[k][2]+Math.sin(t*.0007+k*2.1)*.18;
              wings.forEach(([sh,el,sd])=>{sh.rotation.x=-sd*f*(gan?.36:.42);el.rotation.x=-f*(gan?.3:.22)})})})}}
'''


def apply(src, variant, page=False):
    h = src
    for old, new in edits(variant, page):
        n = h.count(old)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {old[:90]!r}')
        h = h.replace(old, new)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=[1, 2, 3])
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    out = apply(src, a.variant)
    if a.check:
        print(f'OK variant {a.variant}: {len(edits(a.variant))} anchors, each found once in {a.src} (md5 {hashlib.md5(src.encode()).hexdigest()})')
        return
    if not a.out:
        sys.exit('need -o OUT (or --check)')
    if os.path.realpath(a.out) == MAIN:
        sys.exit('refusing to write the main app; write to a copy')
    open(a.out, 'w', encoding='utf-8').write(out)
    print(f'wrote {a.out} (variant {a.variant})')


if __name__ == '__main__':
    main()

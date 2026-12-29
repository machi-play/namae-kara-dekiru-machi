#!/usr/bin/env python3
"""[stationvend] 駅: drink vending machines (自動販売機) and tactile paving (点字ブロック) at the station (later_list 275:
「駅だけど、自動販売機と点字ブロックを何案か考える」).

  python3 fix_station_vend.py --variant N [--src index.html] -o OUT   write the patched app (OUT must not be the main app)
  python3 fix_station_vend.py --check [--src index.html]              only verify that every anchor occurs exactly once; writes nothing

Today: a flat yellow strip 4 mm high along the platform, and two plain boxes (red, blue) with a pale panel for vending machines; the
canopy post at x .56 stands inside the blue one.

Every variant replaces both:
  - 点字ブロック: raised 30 cm blocks (.0225 square), 3 mm proud of the floor, one merged mesh (one draw call): 内方線付き点状ブロック
    (warning dots with the inner line on the platform side) along the platform 0.8-1.1 m (.058-.0805) back from the edge; the block
    pattern (dots, bars, seams) is a small texture atlas on the tops, so the triangle count stays low (12 triangles a block);
  - 自動販売機: a drink machine 1.85 x 0.95 x 0.7 m (.14 x .072 x .052): a body, a front with a display of drinks in three rows with
    price labels and buttons, a coin and note slot and an IC reader, the take-out flap; at dusk and night only the display glows, softly
    (emissive .32 at dusk, .45 at night; it is a lamp the night pass leaves on). A recycling bin (リサイクルボックス) where there is room.

  --variant 1  ホームに2台: the pair on the platform, either side of the canopy post at x .56 (it now stands in the 4.5 cm gap
               between them), the bin left of them; tactile paving: the platform edge only.  Ref: JR東日本の地方駅ホーム（上屋の柱の脇の自販機）
  --variant 2  駅前に2台: the pair and the bin on the forecourt, right of the entrance, backs to the plot's side, facing the walk;
               tactile paving the whole way: a 線状 route from the street to the front door (点状 at the door), and from the back door
               (点状 on the landing at the door, the stair foot and the ramp's foot) up the ramp, round its top on to the platform,
               to the edge blocks; 点状 at the stair head. The traveller who stood where the route crosses the platform moves 10 cm right.
               Ref: 国交省 バリアフリー整備ガイドライン（旅客施設編）の誘導経路、駅前の自販機コーナー
  --variant 3  ホームの端に1台: one machine at the platform's east end, its back to the end, facing along the platform, the bin
               beside it; tactile paving: the edge, plus 点状 at the stair head and foot and the ramp's top and foot.
               Ref: 無人駅のホーム端の自販機、階段・スロープの前後の警告ブロック
The script never writes the main app; give -o.
"""
import argparse, hashlib, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')
VARIANTS = (1, 2, 3)

A_DESC = "a side platform with a tactile strip, a canopy on posts, benches, vending machines,"
B_DESC = "a side platform with tactile paving (点字ブロック) and a canopy on posts, benches, drink vending machines (自動販売機),"
A_STRIP = "B(1.36,.004,.02,'#ffd43b',0,.141,PZ-.148,{},false);"
A_VCMT = "/* benches, vending machines, the name board and a clock */"
B_VCMT = "/* benches, the name board and a clock (the vending machines and the tactile paving: [stationvend] below) */"
A_VEND = ("          [['#e0453c',.5],['#3d78b0',.58]].forEach(([c,x])=>{B(.07,.17,.05,c,x,.14,PZ+.07);add(new THREE.BoxGeometry(.05,.07,.004),"
          "lit?winLit:'#dfe8ee',x,.24,PZ+.044,lit?lampE:{},false)});\n")
A_TRAV = "[[.12,-.21,'#ff922b'],[.4,-.21,'#4dabf7']]"
A_LAMPS = "        [[-.4,.9],[.62,.63]].forEach(([px,pz])=>lamp(px,pz));"

# ---------------------------------------------------------------- the new block (helpers shared by every variant)
HELPERS = r"""
          /* 点字ブロック: runs of 30 cm blocks (TB), TH proud of the floor; every run is one slab (a top quad a block, plain sides and ends standing on the floor, no bottom), all in one mesh.
             The tops take a 4-tile atlas: 0 点状 (5 x 5 dots), 1 線状 (four bars along the run), 2 内方線付き点状 (the inner line on the run's c1 side), 3 plain (the sides) */
          const TB=.0225,TH=.003,svA=(()=>{const c=document.createElement('canvas');c.width=512;c.height=128;const x=c.getContext('2d');
              const dot=(cx,cy)=>{x.fillStyle='#b88a13';x.beginPath();x.arc(cx+2,cy+2,8,0,7);x.fill();x.fillStyle='#f5cf45';x.beginPath();x.arc(cx,cy,8,0,7);x.fill();x.fillStyle='#fce48a';x.beginPath();x.arc(cx-2.5,cy-2.5,3,0,7);x.fill()},
                bar=(o,y0)=>{x.fillStyle='#b88a13';x.fillRect(o+12,y0+2,106,12);x.fillStyle='#f5cf45';x.fillRect(o+10,y0,106,12);x.fillStyle='#fce48a';x.fillRect(o+12,y0+1,102,3)};
              for(let k=0;k<4;k++){const o=k*128;x.fillStyle='#e8b723';x.fillRect(o,0,128,128);if(k===3)continue;x.fillStyle='#c2931a';[[o,0,128,3],[o,125,128,3],[o,0,3,128],[o+125,0,3,128]].forEach(r=>x.fillRect(...r));
                if(k===0)for(let i=0;i<5;i++)for(let j=0;j<5;j++)dot(o+16+i*24,16+j*24);
                if(k===1)for(let j=0;j<4;j++)bar(o,14+j*28);
                if(k===2){bar(o,10);for(let i=0;i<5;i++)for(let j=0;j<4;j++)dot(o+16+i*24,40+j*24)}}
              const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t})(),svP=[],svU=[];
          /* a run along ax ('x' or 'z') from s0 to s1, across from c0 to c1, of kind k, on the floor yf(s) (straight: flat or one even grade) */
          const svRun=(ax,s0,s1,c0,c1,k,yf=()=>.14)=>{const V=(s,c,y)=>ax==='x'?new THREE.Vector3(s,y,c):new THREE.Vector3(c,y,s),n=Math.max(1,Math.round(Math.abs(s1-s0)/TB)),sd=Math.sign(s1-s0),
              quad=(q,uv,out)=>{const nr=q[1].clone().sub(q[0]).cross(q[2].clone().sub(q[0]));if(nr.dot(out)<0){q=[q[0],q[3],q[2],q[1]];uv=[uv[0],uv[3],uv[2],uv[1]]}
                [0,1,2,0,2,3].forEach(i=>{svP.push(q[i].x,q[i].y,q[i].z);svU.push(...uv[i])})},
              e=.03,tu=(f,g)=>[(k+e+(1-2*e)*f)/4,e+(1-2*e)*g],pl=[[.875,.5],[.875,.5],[.875,.5],[.875,.5]],up=new THREE.Vector3(0,1,0),
              S=ax==='x'?new THREE.Vector3(sd,0,0):new THREE.Vector3(0,0,sd),Cv=ax==='x'?new THREE.Vector3(0,0,Math.sign(c1-c0)):new THREE.Vector3(Math.sign(c1-c0),0,0);
            for(let i=0;i<n;i++){const a=s0+(s1-s0)*i/n,b=s0+(s1-s0)*(i+1)/n;quad([V(a,c0,yf(a)+TH),V(b,c0,yf(b)+TH),V(b,c1,yf(b)+TH),V(a,c1,yf(a)+TH)],[tu(0,0),tu(1,0),tu(1,1),tu(0,1)],up)}
            [[c0,Cv.clone().negate()],[c1,Cv]].forEach(([c,o])=>quad([V(s0,c,yf(s0)),V(s1,c,yf(s1)),V(s1,c,yf(s1)+TH),V(s0,c,yf(s0)+TH)],pl,o));
            [[s0,S.clone().negate()],[s1,S]].forEach(([s,o])=>quad([V(s,c0,yf(s)),V(s,c1,yf(s)),V(s,c1,yf(s)+TH),V(s,c0,yf(s)+TH)],pl,o))};
          const svPave=()=>{const ge=new THREE.BufferGeometry();ge.setAttribute('position',new THREE.Float32BufferAttribute(svP,3));ge.setAttribute('uv',new THREE.Float32BufferAttribute(svU,2));ge.computeVertexNormals();
            add(ge,new THREE.MeshStandardMaterial({map:svA,roughness:.78,metalness:0}),0,0,0,{},false)};
          /* 自動販売機: a drink machine standing on the floor at (px,py,pz), its front turned to ry (0 faces +z); the front is one textured face 2.5 mm proud of the body
             (display of drinks in three rows with price labels and buttons, a coin and note panel with an IC reader, the take-out flap); at dusk and night only the display glows */
          const svDrinks=['#d8322b','#f2f2ee','#2f8a4e','#f0a623','#6b3b26','#e8e1c8','#3e78c2','#c24a7a','#f4d23c','#1f1f22'],
            svVend=(px,py,pz,ry,body,band,sd)=>{const G=new THREE.Group();G.position.set(px,py,pz);G.rotation.y=ry;g.add(G);const w=.072,h=.14,d=.052,fw=w-.006,fh=h-.012;
              const paint=(x,W,H,em)=>{const R=(c,a,b,cw,ch)=>{x.fillStyle=em?'#000':c;x.fillRect(a*W,b*H,cw*W,ch*H)},E=(c,a,b,cw,ch)=>{x.fillStyle=c;x.fillRect(a*W,b*H,cw*W,ch*H)};
                x.fillStyle=em?'#000':body;x.fillRect(0,0,W,H);R(band,0,0,1,.07);R('#ffffff',.06,.025,.5,.018);
                E(em?'#d9dee0':'#dfe5e7',.05,.09,.9,.46);
                for(let r=0;r<3;r++)for(let q=0;q<5;q++){const cx=.1+q*.18,cy=.11+r*.15,c=svDrinks[(sd+r*5+q*3)%svDrinks.length],tall=(q+r+sd)%3!==0;
                  E(em?'#7c8186':c,cx,cy+(tall?0:.03),.12,tall?.09:.06);E(em?'#9ea3a6':'#ffffff',cx+.02,cy+(tall?-.012:.022),.08,.012);
                  E(em?'#5b6064':'#ffffff',cx-.005,cy+.1,.13,.022);E(em?'#a8f0b8':'#3a9c56',cx+.04,cy+.126,.05,.012)}
                R('#3a3f45',.55,.6,.4,.2);R('#d6dade',.6,.63,.06,.012);R('#d6dade',.6,.67,.18,.012);E(em?'#3f5a66':'#c5ccd1',.75,.7,.15,.07);R('#59616a',.79,.715,.07,.04);
                R(band,.05,.6,.45,.2);R('#ffffff',.09,.66,.34,.02);R('#26292d',.1,.84,.8,.11);R('#3b3f45',.12,.86,.76,.014)};
              const tex=em=>{const c=document.createElement('canvas');c.width=160;c.height=300;paint(c.getContext('2d'),160,300,em);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
              const bm=mat(body,{roughness:.45,metalness:.15}),fm=new THREE.MeshStandardMaterial(Object.assign({map:tex(false),roughness:.35,metalness:.05,name:'lamp'},lit?{emissive:'#eef3f2',emissiveMap:tex(true),emissiveIntensity:night?.45:.32}:{}));
              const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d).translate(0,h/2,0),bm),f=new THREE.Mesh(new THREE.BoxGeometry(fw,fh,.003).translate(0,.004+fh/2,d/2+.001),[bm,bm,bm,bm,fm,bm]);
              m.castShadow=true;m.receiveShadow=f.receiveShadow=true;G.add(m,f)},
            /* リサイクルボックス: a low box with a lid and two round openings (cans, bottles) on its front */
            svBin=(px,py,pz,ry,col)=>{const G=new THREE.Group();G.position.set(px,py,pz);G.rotation.y=ry;g.add(G);const w=.032,h=.066,d=.034,bm=mat(col,{roughness:.55});
              const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d).translate(0,h/2,0),bm),l=new THREE.Mesh(new THREE.BoxGeometry(w+.006,.006,d+.006).translate(0,h+.001,0),bm);m.castShadow=l.castShadow=true;G.add(m,l);
              [-1,1].forEach(s=>{const o=new THREE.Mesh(new THREE.CylinderGeometry(.0075,.0075,.003,16).rotateX(Math.PI/2).translate(s*.009,h-.017,d/2+.001),mat('#23262a',{flatShading:false}));G.add(o)})};
"""

# per variant: the tactile runs and the machines (local frame: x along the line, +z toward the street; platform deck top .14, landing .07, forecourt .042)
EDGE = "          svRun('x',-.6525,.6525,-.33,-.3075,2);/* 内方線付き点状 along the platform edge (the edge at -.388) */\n"
WARN = ("          svRun('x',-.2325,-.0305,.06,.0825,0,()=>.07);/* 点状 on the landing outside the back door: the door, the stair foot and the ramp's foot */\n"
        "          svRun('x',-.24,-.06,-.095,-.0725,0);/* 点状 at the stair head */\n")
RAMPTOP = "          svRun('x',.3725,.4175,-.095,-.0725,0);/* 点状 at the ramp's top, where it meets the platform */\n"
ROUTE = ("          /* 線状 route: from the street to the front door (点状 at the door; 19 mm wide here, so it keeps clear of the canopy's light pools either side),\n"
         "             and from the landing up the ramp's grade, round its top (点状 at the turn) and across the platform to the edge blocks */\n"
         "          svRun('z',.5725,.595,-.0095,.0095,0,()=>.042);svRun('z',.5975,.9575,-.0095,.0095,1,()=>.042);\n"
         "          svRun('x',-.03,.37,.06,.0825,1,x=>.07+(x+.03)/.4*.07);svRun('x',.3705,.3925,.06,.0825,0);svRun('z',.0595,-.307,.37,.3925,1);\n")
MACH = {
    1: ("          /* the pair on the platform, either side of the canopy post at .56 (it stands in the gap between them), facing the track; the bin left of them */\n"
        "          svVend(.511,.14,-.0985,Math.PI,'#c8312a','#ffffff',0);svVend(.6365,.14,-.0985,Math.PI,'#f1f2ee','#2f7d55',4);svBin(.452,.14,-.0925,Math.PI,'#6b7680');\n"),
    2: ("          /* the pair and the bin on the forecourt, right of the entrance, backs to the plot's side, facing the walk to the door */\n"
        "          svVend(.4215,.042,.5675,-Math.PI/2,'#c8312a','#ffffff',0);svVend(.4215,.042,.6465,-Math.PI/2,'#f1f2ee','#2f7d55',4);svBin(.4265,.042,.7085,-Math.PI/2,'#6b7680');\n"),
    3: ("          /* one machine at the platform's east end, its back to the end, facing along the platform; the bin beside it */\n"
        "          svVend(.6515,.14,-.11,-Math.PI/2,'#c8312a','#ffffff',0);svBin(.6555,.14,-.1735,-Math.PI/2,'#6b7680');\n"),
}
RUNS = {1: EDGE, 2: EDGE + WARN + ROUTE, 3: EDGE + WARN + RAMPTOP}


def block(v, page):
    if page:
        body = "".join("          if(SV===%d){\n%s%s          }\n" % (k, RUNS[k], MACH[k]) for k in VARIANTS)
        head = "        /* [stationvend] 自動販売機 and 点字ブロック (this page: variant window.__SVV; 0 = the app as it is) */\n        {const SV=window.__SVV|0;if(SV){"
    else:
        body = RUNS[v] + MACH[v]
        head = "        /* [stationvend] 自動販売機 and 点字ブロック (案%d) */\n        {" % v
    tail = "          svPave()}%s\n" % ("}" if page else "")
    return head + HELPERS + body + tail


def edits(v, page=False):
    if page:
        return [(A_STRIP, "if(!(window.__SVV|0))" + A_STRIP),
                (A_VEND, "          if(!(window.__SVV|0))" + A_VEND.lstrip(' ')),
                (A_TRAV, "[[.12,-.21,'#ff922b'],[window.__SVV===2?.5:.4,-.21,'#4dabf7']]"),
                (A_LAMPS, block(0, True) + A_LAMPS)]
    e = [(A_DESC, B_DESC), (A_STRIP, ""), (A_VCMT, B_VCMT), (A_VEND, ""), (A_LAMPS, block(v, False) + A_LAMPS)]
    if v == 2:
        e.append((A_TRAV, "[[.12,-.21,'#ff922b'],[.5,-.21,'#4dabf7']]/* [stationvend] the blue traveller 10 cm right of the tactile route */"))
    return e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=1)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    anchors = {x for k in VARIANTS for x, _ in edits(k)}
    bad = [(x[:80], t.count(x)) for x in sorted(anchors) if t.count(x) != 1]
    if bad:
        for b in bad:
            print('anchor not exactly once:', b)
        sys.exit(1)
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(anchors))
        return
    if not a.out or os.path.realpath(a.out) == MAIN:
        sys.exit('refusing to write the main app (%s): give -o with another path' % MAIN)
    for x, y in edits(a.variant):
        t = t.replace(x, y)
    open(a.out, 'w', encoding='utf-8').write(t)
    print('variant', a.variant, 'wrote', a.out, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()

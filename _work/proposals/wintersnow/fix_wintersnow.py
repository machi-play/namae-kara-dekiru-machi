#!/usr/bin/env python3
"""Winter snow fixes for 名前からできるまち (index.html), each part on its own or together:
  roof   : a house's gable roof keeps its colour under a snow slab with thickness (a rounded nose past the eaves, over the ridge)
  bamboo : snow lumps on the bamboo's leaf tufts, about half the culms bowed under them
  lake   : the frozen lake / pond is snowed over like the ground (bluer along the shore, a few wind-swept bare patches)
  arcade : snow on the shopping arcade's glass vault (over the crown, thicker along the ribs, drifts at the walls)
  lines  : the sports ground's court lines and the paddies' rice rows are under the snow
  seams  : one even snowfield: no per-plot shade in winter and no seam lines between plots
usage: fix_wintersnow.py [--only roof,bamboo,...] [--src IN] [-o OUT] [--check]
Every anchor must occur exactly once. --check verifies every subset of the parts on --src and writes nothing."""
import argparse, itertools, os, sys

MAIN = '/home/user/name-town/index.html'
SNOW = "'#f6f9fc',{flatShading:false,roughness:.95}"

P = {}

P['roof'] = [
    ("  /* soft round canopy: a smooth sphere",
     "  /* winter: the snow on a gable roof, in prism()'s frame (ridge along x at height H, eaves at z=±W/2): on each slope a slab .03 thick lying on the roof, reaching .03 past the eave with a soft rounded nose that droops a little (雪庇)"
     " and .012 past each gable, its upper end cut plumb over the ridge so the two slopes' snow meets there in one crest (the ridge is under snow too); its underside is 1 mm inside the roof, so no face lies on the roof's */\n"
     "  const roofSnow=(L,W,H)=>{const th=Math.atan2(H,W/2),S=Math.hypot(W/2,H),t=.03,ov=.03,r=t/2,dr=.006,bs=.005,Ls=L+.024,sh=new THREE.Shape(),sn=Math.sin(th),cs=Math.cos(th);\n"
     "    sh.moveTo(0,0);sh.lineTo(S,0);sh.lineTo(S+ov-r,-dr);sh.absarc(S+ov-r,r-dr,r,-Math.PI/2,Math.PI/2,false);sh.lineTo(-t*Math.tan(th),t);sh.closePath();\n"
     "    const g=new THREE.ExtrudeGeometry(sh,{depth:Ls,bevelEnabled:true,bevelThickness:.006,bevelSize:bs,bevelSegments:2,curveSegments:3}).translate(0,bs-.001,0);\n"
     "    g.applyMatrix4(new THREE.Matrix4().makeBasis(new THREE.Vector3(0,-sn,cs),new THREE.Vector3(0,cs,sn),new THREE.Vector3(-1,0,0)).setPosition(Ls/2,H,0));return BGU.mergeGeometries([g,g.clone().rotateY(Math.PI)],false)};\n"
     "  /* soft round canopy: a smooth sphere"),
    ("const zt=y0+h,rf=winter?'#eef2f6':o.roof;", "const zt=y0+h,rf=o.roof;"),
    ("put(TR(prism(Lr,Wr,Hr),x0,zt,z0,al?0:Math.PI/2),rf,DS);\n      /* the ridge cap",
     "put(TR(prism(Lr,Wr,Hr),x0,zt,z0,al?0:Math.PI/2),rf,DS);\n      /* winter: the roof keeps its colour (it shows under the snow at the gables and the eaves) under its slab of snow */if(winter)put(TR(roofSnow(Lr,Wr,Hr),x0,zt,z0,al?0:Math.PI/2)," + SNOW + ");\n      else/* the ridge cap"),
]

P['bamboo'] = [
    ("const r0b=RVT;for(let k=0;k<16;k++){RVT=rvNew(RVPL);const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55,lean=(q()-.5)*.12,la=q()*6.283;\n"
     "          const g=new THREE.CylinderGeometry(.011,.014,h,5);g.translate(0,h/2,0);g.rotateZ(lean);g.rotateY(la);g.translate(px,ty,pz);put(g,cul);\n"
     "          for(let n=1;n<5;n++){const y=h*n/5,r=new THREE.CylinderGeometry(.016,.016,.012,5);r.translate(0,y,0);r.rotateZ(lean);r.rotateY(la);r.translate(px,ty,pz);put(r,shade(cul,.18),{},false)}\n"
     "          for(let n=0;n<4;n++){const yy=h*(.55+n*.13);for(let m=0;m<5;m++){/* narrow drooping blades fanning out from a node */const bl=new THREE.ConeGeometry(.012,.17,3);bl.scale(1,1,.35);bl.translate(0,.085,0);bl.rotateZ(1.75+q()*.5);bl.rotateY(q()*6.283);bl.translate(0,yy,0);bl.rotateZ(lean);bl.rotateY(la);bl.translate(px,ty,pz);put(bl,(n+m)%3?lf:shade(lf,.14))}}\n"
     "          }",
     "const r0b=RVT,qs=winter&&rng(o.sd^0x5e0);for(let k=0;k<16;k++){RVT=rvNew(RVPL);const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55,lean=(q()-.5)*.12;let la=q()*6.283,A=0;\n"
     "          /* winter (after the snowy groves of 嵯峨野): about half the culms bow under the snow on their leaves, in an arc x = A (y/h)² toward the middle of the grove, the tip kept inside the plot */\n"
     "          if(qs&&qs()<.45){la=Math.atan2(pz-z0,x0-px)+(qs()-.5)*1.2;A=h*(.4+qs()*.35);const dx=Math.cos(la),dz=-Math.sin(la);while(A>.05&&Math.max(Math.abs(px+dx*A-x0),Math.abs(pz+dz*A-z0))>.44)A*=.85}\n"
     "          /* cp: a part made at the culm's foot put at height y on the culm, turned with it; pl: the culm's lean and turn, then its place */\n"
     "          const cp=(G,y)=>{if(A)G.rotateZ(-Math.atan(2*A*y/h/h));return G.translate(A*(y/h)**2,y,0)},pl=G=>{G.rotateZ(lean);G.rotateY(la);return G.translate(px,ty,pz)};\n"
     "          const g=new THREE.CylinderGeometry(.011,.014,h,5,A?6:1);g.translate(0,h/2,0);if(A){const p=g.attributes.position;for(let i=0;i<p.count;i++)p.setX(i,p.getX(i)+A*(p.getY(i)/h)**2)}put(pl(g),cul);\n"
     "          for(let n=1;n<5;n++)put(pl(cp(new THREE.CylinderGeometry(.016,.016,.012,5),h*n/5)),shade(cul,.18),{},false);\n"
     "          for(let n=0;n<4;n++){const yy=h*(.55+n*.13);for(let m=0;m<5;m++){/* narrow drooping blades fanning out from a node */const bl=new THREE.ConeGeometry(.012,.17,3);bl.scale(1,1,.35);bl.translate(0,.085,0);const tz=1.75+q()*.5,tr=q()*6.283;bl.rotateZ(tz);bl.rotateY(tr);put(pl(cp(bl,yy)),(n+m)%3?lf:shade(lf,.14));\n"
     "            /* winter: snow caught on the upper tufts, a flat lump lying on every other blade 6 cm out from the node (bigger on a bowed culm) */if(qs&&n&&m%2===0)put(pl(cp(new THREE.IcosahedronGeometry(A?.024:.02,0).scale(1.3,.55,1.3).translate(-.06*Math.sin(tz),.06*Math.cos(tz)+.007,0).rotateY(tr),yy))," + SNOW + ")}}\n"
     "          }"),
]

P['lake'] = [
    ("Frozen in winter. A lake", "Frozen and snowed over in winter. A lake"),
    ("return [lc(WS,WD,k),winter?.88+.08*k:.55+.3*k]", "return [lc(WS,WD,k),.55+.3*k]"),
    ("if(B.skirt)put(B.skirt,'#8d603f',{side:THREE.DoubleSide},false);",
     "if(B.skirt)put(B.skirt,'#8d603f',{side:THREE.DoubleSide},false);\n"
     "      if(winter){/* the ice lies under snow like the lawn round it (after 阿寒湖 in winter): white over the whole lake, a little bluer in a band along the shore, and a few patches the wind has swept bare, there the ice's own colour (waterCol) */\n"
     "        const wq=rng(T.seed^0x51ce),ph=[0,1,2,3].map(()=>wq()*6.283),Pw=B.water.attributes.position,Cw=B.water.attributes.color,SN=C3('#f2f6f9'),SE=C3('#dae6ee'),c=new THREE.Color();\n"
     "        for(let k=0;k<Pw.count;k++){const x=Pw.getX(k),z=Pw.getZ(k),d=-polar(x,z)[0],nz=Math.sin(x*4.1+ph[0])*Math.sin(z*3.7+ph[1])+.6*Math.sin((x-z)*6.3+ph[2])*Math.sin((x+z)*2.9+ph[3]);\n"
     "          c.copy(SN).lerp(SE,1-SS(d,.02,.12)).lerp(new THREE.Color(Cw.getX(k),Cw.getY(k),Cw.getZ(k)),.8*SS(nz,.75,1.05)*SS(d,.06,.16));Cw.setXYZ(k,c.r,c.g,c.b)}}"),
    ("const wmM=new THREE.MeshStandardMaterial({vertexColors:true,transparent:true,depthWrite:false,roughness:winter?.35:big?.45:.08,",
     "const wmM=new THREE.MeshStandardMaterial({vertexColors:true,transparent:!winter,depthWrite:winter,roughness:winter?.9:big?.45:.08,"),
]

P['arcade'] = [
    ("/* the two big yellow arches over the ends */",
     "if(winter){/* snow on the glass vault (after the arcades of snow-country shopping streets): on each bay a strip over the crown, its sides as far down as the wind left them (short of the purlins either side), clear glass below; a thicker cushion along each rib reaching further down;"
     " a drift in the valley along each side where the vault meets the shops' walls (its outer edge inside the wall, under the upper windows' sills). One mesh lying on the glass (its underside inside the glass's thickness, clear of both its faces), clear of the end arches */\n"
     "            const sq=rng(T.seed^0x5a4e),G=[],band=(r0,r1,b0,b1,n)=>{const s2=new THREE.Shape();for(let i=0;i<=n;i++){const a=b0+(b1-b0)*i/n;s2[i?'lineTo':'moveTo'](Math.sin(a)*r1,Math.cos(a)*r1)}for(let i=n;i>=0;i--){const a=b0+(b1-b0)*i/n;s2.lineTo(Math.sin(a)*r0,Math.cos(a)*r0)}return s2},\n"
     "              ex=(s2,z0,z1,y)=>G.push(new THREE.ExtrudeGeometry(s2,{depth:z1-z0-.008,bevelEnabled:true,bevelThickness:.004,bevelSize:.004,bevelSegments:2,curveSegments:2}).translate(0,y,z0+.004));\n"
     "            for(let q=0;q<6;q++)ex(band(rr+.0065,rr+.022,-a0*(.12+sq()*.18),a0*(.12+sq()*.18),6),-.9+q*.3,-.6+q*.3,cy);\n"
     "            for(let q=0;q<7;q++)ex(band(rr+.015,rr+.03,-a0*.8,a0*.8,14),-.913+q*.3,-.887+q*.3,cy);\n"
     "            [-1,1].forEach(e=>{const R=rr+.0065,b0=Math.asin(.222/R),s2=new THREE.Shape(),P=[];for(let i=0;i<=4;i++){const a=b0+(a0-b0)*i/4;P.push([Math.sin(a)*R,cy+Math.cos(a)*R])}\n"
     "              P.push([P[4][0],.655],[.262,.665],[.245,.672],[.232,.677]);P.forEach(([x,y],i)=>s2[i?'lineTo':'moveTo'](e*x,y));ex(s2,-.88,.88,0)});\n"
     "            add(BGU.mergeGeometries(G,false),'#f6f9fc',0,0,0,{flatShading:false,roughness:.95})}\n"
     "          /* the two big yellow arches over the ends */"),
]

P['lines'] = [
    ("const LN='#f4f2ea',y1=.012;[[1.612,.012,0,-.8],[1.612,.012,0,.8],[.012,1.588,-.8,0],[.012,1.588,.8,0],[1.588,.012,0,0]].forEach(([w,d,s,t])=>GB(w,.004,d,s,y1,t,LN));",
     "const LN='#f4f2ea',y1=.012;/* the lines lie under the winter's snow */if(!winter)[[1.612,.012,0,-.8],[1.612,.012,0,.8],[.012,1.588,-.8,0],[.012,1.588,.8,0],[1.588,.012,0,0]].forEach(([w,d,s,t])=>GB(w,.004,d,s,y1,t,LN));"),
    ("inside, one slab of water / green / gold / snow with faint raised rows of rice,",
     "inside, one slab of water / green / gold / snow with faint raised rows of rice (in winter under the snow: only the levees show),"),
    (":S==='秋'?'#d4ac43':'#ddd6c8',nR=", ":'#d4ac43',nR="),
    ("/* the rows: low ridges standing .006 proud of the slab */for(let r=0;r<nR;r++)box(",
     "/* the rows: low ridges standing .006 proud of the slab */if(!winter)for(let r=0;r<nR;r++)box("),
]

P['seams'] = [
    ("for(let k=s;k<s+4;k++)if(P.getY(k)>0)P.setY(k,P.getY(k)-.002)});return g};",
     "for(let k=s;k<s+4;k++)if(P.getY(k)>0)P.setY(k,P.getY(k)-(winter?.01:.002))});return g};/* in winter 1 cm: under the snow sheet laid inside the slab (below) */"),
    ("return c.t==='grass'||c.fld||c.t==='field'||(LG(c)&&(c.g0||'grass')==='grass')?mix(cc,",
     "return !winter&&(c.t==='grass'||c.fld||c.t==='field'||LG(c)&&(c.g0||'grass')==='grass')/* in winter the snow lies even over every plot */?mix(cc,"),
    ("col=c.fld&&!nemoB()?(winter?'#93a374':'#86b84a'):capTone(c,cc);put(TR(seamCap(c,gw,h,gd,NT),gx,ty-.08+h/2,gz),col,GO(c));}",
     "col=c.fld&&!nemoB()?(winter?'#93a374':'#86b84a'):capTone(c,cc);put(TR(seamCap(c,gw,h,gd,NT),gx,ty-.08+h/2,gz),col,GO(c));\n"
     "        /* winter: the hairline cracks the rasterizer leaves along the seam between two plots' tops show what lies under them (the earth, dark against the snow); a sheet of the plot's own colour 4 mm under its top (above the side faces there, let down 1 cm in winter),"
     " reaching 2 cm on under the next plot where that one's top is level with it (on the +x and +z sides; every other plot a further 3 mm down, so no two sheets share a plane), fills them with snow */\n"
     "        if(winter&&h===.08){const ex=[[1,0],[0,1]].map(([a,b])=>{const n=C[c.i+a]?.[c.j+b],m=n&&notchOf(n);return n&&!isW(n)&&!n.wet&&!n.bsn&&n.t!=='bridge'&&!MSET.has(n)&&!(n.o?.k==='lm'&&LFL[n.o.ref.lm])&&Math.abs(topY(n)-ty)<.001&&!(NT&&(a?NT[0]===1:NT[1]===1))&&!(m&&(a?m[0]===-1:m[1]===-1))?.02:0});\n"
     "          put(new THREE.PlaneGeometry(gw+ex[0],gd+ex[1]).rotateX(-Math.PI/2).translate(gx+ex[0]/2,ty-.004-((c.i+c.j)&1)*.003,gz+ex[1]/2),col,GO(c))}}"),
]


def apply(h, parts):
    for k in parts:
        for a, b in P[k]:
            n = h.count(a)
            if n != 1:
                raise SystemExit(f'[{k}] anchor x{n}: {a[:80]!r}')
            h = h.replace(a, b)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', default=','.join(P))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    parts = [p for p in a.only.split(',') if p]
    bad = [p for p in parts if p not in P]
    if bad:
        sys.exit('unknown part(s): ' + ','.join(bad) + ' (choose from ' + ','.join(P) + ')')
    src = open(a.src, encoding='utf8').read()
    if a.check:
        n = 0
        for r in range(1, len(P) + 1):
            for sub in itertools.combinations(P, r):
                apply(src, sub)
                n += 1
        print(f'ok: all {n} subsets apply exactly once')
        return
    if not a.out:
        sys.exit('-o OUT is required')
    out = os.path.realpath(a.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf8').write(apply(src, parts))
    print('wrote', out, '+'.join(parts))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Winter snow on the bamboo grove (竹林) of 名前からできるまち (index.html), after the snowy bamboo of 嵯峨野; it takes the place of
fix_wintersnow.py's part 'bamboo' and goes with its other parts (roof, lake, arcade, lines, seams), before or after them.
  a : 片側に雪  - the culms stand straight; on every culm a white stripe up its windward side (the same side across the grove), broken at the
                  nodes, thick low down and patchy higher up; a fine frosting of thin white slivers along the upper edges of the leaves; no bamboo shoots on the snow
  b : 重い葉    - a, and on some culms with room round them the top two leaf tufts droop under a heavier load, a soft ridge of snow along each of their blades
usage: fix_bamboosnow.py [--variant a|b] [--src IN] [-o OUT] [--check]
Every anchor must occur exactly once. --check verifies both variants on --src and writes nothing."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
SNOW = "'#f6f9fc',{flatShading:false,roughness:.95}"  # the town's snow; the culms' stripes cast shadows (as the culm under them does), the leaves' slivers do not

OLD_GROVE = (
    "const r0b=RVT;for(let k=0;k<16;k++){RVT=rvNew(RVPL);const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55,lean=(q()-.5)*.12,la=q()*6.283;\n"
    "          const g=new THREE.CylinderGeometry(.011,.014,h,5);g.translate(0,h/2,0);g.rotateZ(lean);g.rotateY(la);g.translate(px,ty,pz);put(g,cul);\n"
    "          for(let n=1;n<5;n++){const y=h*n/5,r=new THREE.CylinderGeometry(.016,.016,.012,5);r.translate(0,y,0);r.rotateZ(lean);r.rotateY(la);r.translate(px,ty,pz);put(r,shade(cul,.18),{},false)}\n"
    "          for(let n=0;n<4;n++){const yy=h*(.55+n*.13);for(let m=0;m<5;m++){/* narrow drooping blades fanning out from a node */const bl=new THREE.ConeGeometry(.012,.17,3);bl.scale(1,1,.35);bl.translate(0,.085,0);bl.rotateZ(1.75+q()*.5);bl.rotateY(q()*6.283);bl.translate(0,yy,0);bl.rotateZ(lean);bl.rotateY(la);bl.translate(px,ty,pz);put(bl,(n+m)%3?lf:shade(lf,.14))}}\n"
    "          }")
OLD_SHOOT = "if(!onSteps(tx,tz,.025))cone(.025,.06,4,tx,ty,tz,'#7a9a3a')"


def grove(b):
    """the culm loop, with the winter snow; b: variant b (heavy drooping tufts on some culms)"""
    s = ("const r0b=RVT,ws=winter&&rng(o.sd^0x5e1),\n"
         "          /* winter (after 雪の嵯峨野の竹林): the wind drove the snow from one side (WA, the same across the grove), so every culm carries a stripe of it up that side;"
         " ST(rt,rb,L,c,w): that stripe on one length of culm (radius rb at its foot, rt at its top), facing c and w wide round the culm, its edges a little ragged and closing in at its top; FR(a,b,e): a sliver of snow lying along a blade's upper edge from a to b of its length (both faces, e: how far it stands proud of the edge), made at the blade's root pointing up as the blade is */\n"
         "          WA=-.4,ST=(rt,rb,L,c,w)=>{const g=new THREE.CylinderGeometry(rt,rb,L,8,4,false,c-w/2,w),p=g.attributes.position,J=[0,1,2,3,4].map(i=>(i>3?.7:1)*(.8+ws()*.4));for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),r=Math.hypot(x,z);if(r<1e-6)continue;let d=Math.atan2(x,z)-c;d-=Math.round(d/6.283)*6.283;d=c+d*J[Math.round((p.getY(i)/L+.5)*4)];p.setX(i,r*Math.sin(d));p.setZ(i,r*Math.cos(d))}g.computeVertexNormals();return g},FR=(a,b,e)=>{const g=new THREE.ConeGeometry(.012,.17,3),p=g.attributes.position;for(let i=0;i<p.count;i++){const t=(p.getY(i)+.085)/.17,T=a+(b-a)*t,w=.0104*(1-T),r=.012*(1-t);"
         "p.setXYZ(i,t<1?w*(.05+(p.getX(i)/r/.866+1)/2*(1+e)):w*(.9+e/2),.17*T,t<1?.0042*(1-T)*(1.5+e)*p.getZ(i)/r:0)}g.computeVertexNormals();return g}")
    if b:
        s += (",\n"
              "          /* b: the culms whose top tufts hang heavy: about one in three, only where no other culm stands within .09 of it at its top tuft's height (the axes as the loop below draws them, from the same draws) */\n"
              "          HV=new Set();if(ws){const q0=rng(o.sd),A=[];for(let k=0;k<16;k++){const v=[q0(),q0(),q0(),q0(),q0()];A.push([x0-.42+v[0]*.84,z0-.42+v[1]*.84,.85+v[2]*.55,(v[3]-.5)*.12,v[4]*6.283]);for(let i=0;i<40;i++)q0()}\n"
              "            const ax=([x,z,h,l,a],y)=>(y=Math.min(y,h),[x-y*Math.sin(l)*Math.cos(a),z+y*Math.sin(l)*Math.sin(a)]),hq=rng(o.sd^0x5e2);\n"
              "            A.forEach((c,k)=>{const y=c[2]*.94,[x,z]=ax(c,y);if(hq()<.4&&A.every((d,j)=>j===k||d[2]<y-.17||Math.hypot(...ax(d,y).map((v,i)=>v-[x,z][i]))>.09))HV.add(k)})}")
    s += (";for(let k=0;k<16;k++){RVT=rvNew(RVPL);const px=x0-.42+q()*.84,pz=z0-.42+q()*.84,h=.85+q()*.55,lean=(q()-.5)*.12,la=q()*6.283" + (",hv=HV.has(k)" if b else "") + ";\n"
          "          /* pl: a part made at the culm's foot, given the culm's lean and turn, then put in its place */const pl=G=>{G.rotateZ(lean);G.rotateY(la);return G.translate(px,ty,pz)};\n"
          "          put(pl(new THREE.CylinderGeometry(.011,.014,h,5).translate(0,h/2,0)),cul);\n"
          "          for(let n=1;n<5;n++)put(pl(new THREE.CylinderGeometry(.016,.016,.012,5).translate(0,h*n/5,0)),shade(cul,.18),{},false);\n"
          "          /* winter: the stripe on each length between two nodes (the nodes stay green), its sides as far round as the snow stuck: thick and broad at the foot, thinner, narrower, shorter and now and then missing higher up */\n"
          "          if(ws)for(let s=0;s<5;s++){const f=s/4;let y0=s?h*s/5+.011:0,y1=s<4?h*(s+1)/5-.011:h-.003;if(f&&ws()<f*.35)continue;const L=y1-y0;y0+=L*ws()*f*.45;y1-=L*ws()*f*.3;const t=.0042-.0022*f;\n"
          "            put(pl(ST(.014-.003*y1/h+t*.8,.014-.003*y0/h+t,y1-y0,WA-la,2.1-.9*f).translate(0,(y0+y1)/2,0))," + SNOW + ")}\n"
          "          for(let n=0;n<4;n++){const yy=h*(.55+n*.13);for(let m=0;m<5;m++){/* narrow drooping blades fanning out from a node */const tz=1.75+q()*.5" + ("+(hv&&n>1?(n-1)*.2:0)/* b: bowed by their load */" if b else "") + ",tr=q()*6.283,bl=new THREE.ConeGeometry(.012,.17,3);bl.scale(1,1,.35);bl.translate(0,.085,0);\n"
          "            const at=G=>pl(G.rotateZ(tz).rotateY(tr).translate(0,yy,0));put(at(bl),(n+m)%3?lf:shade(lf,.14));\n"
          "            /* winter: a light frosting, more of it on the upper tufts: one or two slivers on a blade, the green showing round them */\n")
    if b:
        s += "            if(hv&&n>1)put(at(FR(.03,.8,.6))," + SNOW + ",false);else "
    else:
        s += "            "
    s += ("if(ws&&ws()<[.3,.6,.8,.9][n]){const a=.08+ws()*.35;put(at(FR(a,Math.min(.95,a+.2+ws()*.3),.15))," + SNOW + ",false);if(ws()<.45)put(at(FR(.6,.6+ws()*.3,.15))," + SNOW + ",false)}}"
          + "}\n          }")
    return s


def parts(v):
    return [(OLD_GROVE, grove(v == 'b')),
            (OLD_SHOOT, "if(!winter&&!onSteps(tx,tz,.025))/* no bamboo shoots on the winter's snow */cone(.025,.06,4,tx,ty,tz,'#7a9a3a')")]


def apply(h, v):
    for a, b in parts(v):
        n = h.count(a)
        if n != 1:
            raise SystemExit(f'[bamboo {v}] anchor x{n}: {a[:80]!r}')
        h = h.replace(a, b)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', choices=['a', 'b'], default='a')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf8').read()
    if a.check:
        for v in 'ab':
            apply(src, v)
        print('ok: both variants apply exactly once')
        return
    if not a.out:
        sys.exit('-o OUT is required')
    out = os.path.realpath(a.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf8').write(apply(src, a.variant))
    print('wrote', out, 'bamboo', a.variant)


if __name__ == '__main__':
    main()

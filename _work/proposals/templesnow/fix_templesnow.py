#!/usr/bin/env python3
"""[templesnow] the temple (お寺と五重塔) in winter, as a temple looks the morning after snow.

  python3 fix_templesnow.py --variant N --src IN -o OUT    write IN with variant N to OUT (never into /home/user/name-town/)
  python3 fix_templesnow.py --check [--src IN]             only verify that every anchor is found exactly once; writes nothing

Now: in winter the temple's tile colour itself is turned near-white, so every roof is one white mass, the eave's edge and the
underside of the eaves included (the roofs are one two-sided sheet), the outline of each roof is lost, and the pale stone
paving, the steps and the lanterns are all snowed over alike.

All variants (winter only; other seasons build exactly as before):
  the tiles keep their dark colour and the temple's roofs (main hall, gate, pagoda, bell pavilion, lantern hats) carry their own
  snow, worked out on the roof from where on it a spot lies: white on the open slope; none on the underside of the eaves; a thin
  dark line left at the eave's edge (the ends of the eave tiles), along the ridge and down each hip; the swept-up corners left
  dark; thinner (the tile shows through, and the tile rows as dark lines) where the slope steepens toward the ridge. The snow is
  laid on every roof's top in full (falling snow reaches each pagoda roof, even under the roof above it). Wall caps, ridge beams
  and podiums keep the town's own snow (tops white, sides dark).
  --variant 1  軒と棟の線     the roofs only
  --variant 2  雪かきした参道  1 + the stone walk from the gate to the hall and the hall's steps swept, low banks along both
                              sides of the walk; the lanterns keep snow only as a round cap on the hat (笠)
  --variant 3  雪国の寺        2 with heavier snow: the slope stays white to the ridge, a rounded overhang of snow (雪庇)
                              along the eaves, higher banks, a thicker cap on the lanterns
Nothing draws from the town's random stream. Works with or without fix_snowedge.py (it touches nothing of the town's snow shader).
"""
import argparse, os, sys

APP = '/home/user/name-town'

A1 = "tile=winter?'#e9edf1':'#474c57'"
A2 = "const jroof=(w,d,h,rl,lift,col,px,py,pz,ry=0,sk)=>{const NU=14,NV=7,P=[],S=[],"
A3 = ("for(let i=0;i<NU;i++)for(let j=0;j<NV;j++){const p00=pt(i/NU,j/NV),p10=pt((i+1)/NU,j/NV),p01=pt(i/NU,(j+1)/NV),p11=pt((i+1)/NU,(j+1)/NV);"
      "P.push(p00,p10,p11,p00,p11,p01)}")
A4 = "const ge=new THREE.BufferGeometry().setFromPoints(P);ge.computeVertexNormals();const m=add(ge,col,px,py,pz,{side:THREE.DoubleSide});m.rotation.y=ry;"
A5 = ("const pl=new THREE.Mesh(new THREE.PlaneGeometry(1.76,1.76).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({map:tx,roughness:.95}));"
      "pl.position.set(0,TOP,0);pl.receiveShadow=true;g.add(pl)}")
A6 = "for(let q=0;q<4;q++)B(.32,.1-q*.025,.035,stone,0,T6,hz+.32+.0175+q*.035);"
A7 = ("B(.07,.025,.07,stone,px,T6,pz);CY(.016,.016,.11,8,stone,px,T6+.025,pz);B(.065,.03,.065,stone,px,T6+.135,pz);"
      "B(.05,.05,.05,lit?winLit:'#e9e3d6',px,T6+.165,pz,lit?lampE:{});jroof(.12,.12,.04,0,.015,stone2,px,T6+.215,pz,0,[5,stone2,-.005]);add(SPH(.012,8,6),stone,px,T6+.26,pz);")
ANCH = (A1, A2, A3, A4, A5, A6, A7)

# per variant: thin = how much snow is left on the steepest part of a slope (1 = all), rib = how dark the tile rows show where it is thin,
# el/hw/rl = half-widths of the dark lines at the eave's edge, down the hips and along the ridge, cn = radius of the snow overhang at the eaves (0: none),
# path = the walk and steps are swept with banks [radius, height scale], cap = the lantern hat's snow cap thickness (0: the hat keeps the roof snow only)
CFG = {1: dict(thin='.6', rib='.45', el='.009', hw='.004', rl='.006', cn=0, path=None, cap=0),
       2: dict(thin='.6', rib='.45', el='.009', hw='.004', rl='.006', cn=0, path=('.02', '.5'), cap=1.0),
       3: dict(thin='.92', rib='0.', el='.003', hw='.0025', rl='.004', cn='.011', path=('.03', '.65'), cap=1.4)}


def edits(v):
    c = CFG[v]
    rib = ("s*=1.-RIB*(1.-f)*smoothstep(.9,1.,abs(cos(3.1416*vSn.w/.03)));" if c['rib'] != '0.' else '')
    # the roofs' own snow material (one per colour); RIB is a uniform-free constant baked per material: the tile rows show only on tile roofs
    mat = ("/* winter: a roof's own snow (the town's snow shader is not used on it): per vertex aSn = distance from the nearest hip line, from the eave, from the ridge (each over the roof's size, so a small roof's lines are as fine), "
           "and the position along the eave; white where the slope faces up, nothing on the underside of the eaves, dark lines at the eave's edge, the ridge and the hips, the swept-up corners dark, thinner where it steepens */"
           "const SNR=new Map(),snowRoof=c=>{let m=SNR.get(c);if(!m){const tl=c===tile;m=new THREE.MeshStandardMaterial({color:c,flatShading:true,roughness:.85,metalness:0,side:THREE.DoubleSide});"
           "m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute vec4 aSn;varying vec4 vSn;varying float vSy;')"
           ".replace('#include <project_vertex>','#include <project_vertex>\\nvSn=aSn;vSy=inverseTransformDirection(transformedNormal,viewMatrix).y;');"
           "sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec4 vSn;varying float vSy;').replace('#include <color_fragment>','#include <color_fragment>\\n"
           "{float n=gl_FrontFacing?vSy:0.,f=smoothstep(.55,.8,n),s=smoothstep(.25,.5,n)*mix(%s,1.,f);'+(tl?'%s':'')+'"
           "s*=smoothstep(%s,%s+.004,vSn.y)*smoothstep(%s,%s+.004,vSn.z)*smoothstep(%s,%s+.003,vSn.x)*(1.-(1.-smoothstep(.015,.05,vSn.y))*(1.-smoothstep(.015,.05,vSn.x)));"
           "diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.95,.966,.985),s);}')};m.customProgramCacheKey=()=>'templeSnow'+tl;SNR.set(c,m)}return m};\n        "
           ) % (c['thin'], rib.replace('RIB', c['rib']), c['el'], c['el'], c['rl'], c['rl'], c['hw'], c['hw'])
    ed = [(A1, "tile='#474c57'"),
          (A2, mat + A2 + "SA=winter?[]:null,sR=Math.min(1,w/.5),"),
          (A3, A3[:-1] + ";if(SA){/* distances on the slope: across it at v the side is lv long (the eave's length at v=0, the ridge's at 1), up it the slope is L long */"
                         "const L=Math.hypot(a.clone().lerp(b,.5).setY(0).distanceTo(c.clone().lerp(dd,.5).setY(0)),h),q=(u,v)=>{const lv=(1-v)*a.distanceTo(b)+v*c.distanceTo(dd);"
                         "return [(.5-Math.abs(u-.5))*lv/sR,v*L/sR,(1-v)*L/sR,(u-.5)*lv]};SA.push(...q(i/NU,j/NV),...q((i+1)/NU,j/NV),...q((i+1)/NU,(j+1)/NV),...q(i/NU,j/NV),...q((i+1)/NU,(j+1)/NV),...q(i/NU,(j+1)/NV))}}")]
    a4 = ("const ge=new THREE.BufferGeometry().setFromPoints(P);ge.computeVertexNormals();if(SA)ge.setAttribute('aSn',new THREE.Float32BufferAttribute(SA,4));"
          "const m=add(ge,SA?snowRoof(col):col,px,py,pz,{side:THREE.DoubleSide});m.rotation.y=ry;")
    if c['cn']:
        # the overhang: a roll of snow along each eave from hip to hip (stopping short of the swept-up corners), its centre a little out from and over the eave's edge, so it
        # rests on the roof and hangs a little over and below the edge; it tapers to nothing at both ends. Built from jroof's own surface at v=0
        a4 += ("/* heavy snow: a rounded overhang (雪庇) along each eave, tapering out short of the corners, resting on the edge and hanging over it */"
               "if(SA&&col===tile){const r=%s*sR,K=28,M=8,V=[],I=[],up=v3(0,1,0);E.forEach(([a,b])=>{const o=a.clone().add(b).setY(0).normalize(),L=a.distanceTo(b),u0=.04*sR/L,"
               "pt=u=>{const e=a.clone().lerp(b,u),t=Math.abs(2*u-1);e.y=lift*Math.pow(t,3)-lift*.25*(1-t*t);return e},n0=V.length/3;"
               "for(let k=0;k<=K;k++){const u=u0+(1-2*u0)*k/K,ce=pt(u).addScaledVector(o,r*.35).addScaledVector(up,r*.15),rr=r*Math.pow(Math.sin(Math.PI*k/K),.35);"
               "for(let j=0;j<M;j++){const f=j/M*Math.PI*2,p=ce.clone().addScaledVector(o,Math.cos(f)*rr).addScaledVector(up,Math.sin(f)*rr);V.push(p.x,p.y,p.z)}}"
               "for(let k=0;k<K;k++)for(let j=0;j<M;j++){const p=n0+k*M+j,q=n0+k*M+(j+1)%%M;I.push(p,q,p+M,q,q+M,p+M)}});"
               "const gc=new THREE.BufferGeometry();gc.setAttribute('position',new THREE.Float32BufferAttribute(V,3));gc.setIndex(I);gc.computeVertexNormals();"
               "const cm=add(gc,'#f2f5f9',px,py,pz,{flatShading:false,roughness:1});cm.rotation.y=ry;cm.userData.nosnow=1}") % c['cn']
    ed.append((A4, a4))
    if c['path']:
        br, bs = c['path']
        ed.append((A5, A5[:-len('g.add(pl)}')] + "/* winter: the stone walk from the gate to the hall's steps is swept (the lighter band of the paving, |x|<.151): the paving is laid in four pieces instead of one, the walk's piece keeping no snow, "
                   "with low rounded banks of the swept snow along both its sides from the steps to the gate's stone */"
                   "if(winter){const pc=(x0,x1,z0,z1,ns)=>{const G=new THREE.PlaneGeometry(x1-x0,z1-z0).rotateX(-Math.PI/2).translate((x0+x1)/2,0,(z0+z1)/2),P=G.attributes.position,U=G.attributes.uv;"
                   "for(let i=0;i<P.count;i++)U.setXY(i,(P.getX(i)+.88)/1.76,(.88-P.getZ(i))/1.76);const q=new THREE.Mesh(G,ns?wm:pl.material);q.position.y=TOP;q.receiveShadow=true;if(ns)q.userData.nosnow=1;g.add(q)},WK=.151;"
                   "/* the swept stone is damp, a shade darker */const wm=new THREE.MeshStandardMaterial({map:tx,color:'#c9c5bd',roughness:.95});pc(-.88,-WK,-.88,.88);pc(WK,.88,-.88,.88);pc(-WK,WK,-.88,-.12);pc(-WK,WK,-.12,.88,1);"
                   "const BK=[];[-1,1].forEach(s=>{const z0=.035+%s,z1=.505-%s,b=new THREE.CapsuleGeometry(%s,z1-z0,4,10).rotateX(Math.PI/2).scale(1,%s,1);BK.push(b.translate(s*(WK+%s*.6),TOP,(z0+z1)/2))});"
                   "const bk=new THREE.Mesh(BGU.mergeGeometries(BK,false),new THREE.MeshStandardMaterial({color:'#f2f5f9',roughness:1}));bk.receiveShadow=true;bk.userData.nosnow=1;g.add(bk)}else g.add(pl)}"
                   % (br, br, br, bs, br)))
        ed.append((A6, "for(let q=0;q<4;q++){const sm=B(.32,.1-q*.025,.035,stone,0,T6,hz+.32+.0175+q*.035);/* swept in winter */if(winter)sm.userData.nosnow=1}"))
    if c['cap']:
        k = c['cap']
        ed.append((A7, "{const lp=[B(.07,.025,.07,stone,px,T6,pz),CY(.016,.016,.11,8,stone,px,T6+.025,pz),B(.065,.03,.065,stone,px,T6+.135,pz),B(.05,.05,.05,lit?winLit:'#e9e3d6',px,T6+.165,pz,lit?lampE:{})];"
                   "jroof(.12,.12,.04,0,.015,stone2,px,T6+.215,pz,0,[5,stone2,-.005]);lp.push(add(SPH(.012,8,6),stone,px,T6+.26,pz));"
                   "/* winter: the snow stays only as a round cap (綿帽子) on the hat, over the finial, its rim sunk a little into the hat; the base, post, firebox and its shelf keep none */"
                   "if(winter){lp.forEach(m=>m.userData.nosnow=1);const R=.058,hf=r=>.04*Math.pow(Math.max(0,1-r/.06),1.7),cp=[new THREE.Vector2(R,hf(R)-.004)];"
                   "for(let i=8;i>=0;i--){const r=R*i/8;cp.push(new THREE.Vector2(r,hf(r)+%s*(.018*Math.sqrt(1-(r/R)**2)+.006)))}"
                   "add(new THREE.LatheGeometry(cp,16),'#f4f7fa',px,T6+.215,pz,{flatShading:false,roughness:1,side:THREE.DoubleSide}).userData.nosnow=1}}" % k))
    return ed


def apply(src, v):
    for a, b in edits(v):
        n = src.count(a)
        if n != 1:
            sys.exit(f"templesnow anchor found {n}x (need exactly 1): {a[:70]}")
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(CFG))
    ap.add_argument('--src', default=os.path.join(APP, 'index.html'))
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ns = [src.count(x) for x in ANCH]
        print('anchors', ns)
        sys.exit(0 if all(n == 1 for n in ns) else 1)
    if not a.variant or not a.o:
        sys.exit('--variant and -o are required (or --check)')
    out = os.path.realpath(a.o)
    if out == os.path.realpath(APP) or out.startswith(os.path.realpath(APP) + os.sep):
        sys.exit('refusing to write into ' + APP)
    open(out, 'w', encoding='utf-8').write(apply(src, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()

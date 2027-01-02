#!/usr/bin/env python3
"""fix_wflawn: the lawn round the 滝 ponds and round the lakes / garden ponds / lotus ponds is the same colour as the lawn next to it.

Causes (main index.html):
 1. 滝: the cut ground of every wet plot (the summit pond's plots, the plunge pool's plot) is one mesh per plot whose vertex colour
    blends the lawn toward a dark damp tone by the damp-band weight wtv=1-ss(WD-D,.008,bw2+.02). On level lawn D=0, so WD-D=.035,
    which is short of the band's far end (.05-.075): wtv stays .31-.69 over the whole plot, and the same weight lowers the roughness
    (a sheen). Every wet plot was a darker, shinier square with straight seams at its edges. Now the band ends inside the bank
    (.004 .. .6*bw2 <= .033 < WD), so level lawn is exactly the plot's lawn colour and roughness; the damp line at the water stays.
 2. 滝: the turf rolled over the terrace edge on a wet plot lacked the lawn's patch shader (GO) that every other turf lip has.
 3. 湖・池・蓮池 (BASIN): the lawn of the whole block was one colour, the first plot's colour darkened 3.5%, instead of each plot's own
    tone; the bank had a plain material (no lawn patches, roughness .95). Now the flat lawn is laid per plot in that plot's colour,
    the bank takes the plot colour at each point and the lawn's patch shader and roughness.
 4. a lawn plot's slab next to a wet plot or a basin plot kept its side face up to the top edge (the 2 mm let-down every other level
    seam gets), so a thin dark line could show along those plot edges.

usage: fix_wflawn.py [--check] [--src index.html] [-o out.html]
"""
import argparse, hashlib, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')

R = [
 # 1. the damp band ends inside the bank, so level lawn keeps the lawn's own colour and roughness
 ("if(D<WD){const bw2=.03+.025*nz;wtv=1-ss(WD-D,.008,bw2+.02);",
  "if(D<WD){const bw2=.03+.025*nz;wtv=1-ss(WD-D,.004,.6*bw2);"),
 # 2. the wet plot's turf lip gets the lawn's patches like every other turf lip
 ("box(u?.05:L2,.106,u?L2:.05,x0+u*.505+(u?0:mid),ty-.11,z0+v*.505+(u?mid:0),mix(capC(q),'#3f6b35',.18),{},0,false)",
  "box(u?.05:L2,.106,u?L2:.05,x0+u*.505+(u?0:mid),ty-.11,z0+v*.505+(u?mid:0),mix(capC(q),'#3f6b35',.18),GO(q),0,false)"),
 # 3. BASIN: each plot's own lawn colour on the flat and the bank
 ("const C3=c=>new THREE.Color(c),lc=(a,b,t)=>a.clone().lerp(b,Math.max(0,Math.min(1,t))),lawn=mix(capC(C[P.i0][P.j0]),'#24361d',.035);\n"
  "      const LW=C3(lawn),LWET=LW.clone().multiplyScalar(winter?.93:night?.8:.72),LDN=LW.clone().multiplyScalar(winter?.9:.7),FLR=C3(winter?'#9fb6bf':'#3d6a5c'),BED=C3(WCO.bed);\n"
  "      const bankCol=(x,z,h)=>{if(h>=wy){const e=h-wy,nz=.5+.5*Math.sin(x*9.1+z*4.3)*Math.sin(z*7.7-x*3.1);return LW.clone().lerp(LWET,1-SS(e,.0015,.006+.004*nz))}\n"
  "        const dd=wy-h;return lc(lc(LDN,FLR,SS(dd,0,.03)),BED,SS(dd,.03,D*.8))};",
  "const C3=c=>new THREE.Color(c),lc=(a,b,t)=>a.clone().lerp(b,Math.max(0,Math.min(1,t))),FLR=C3(winter?'#9fb6bf':'#3d6a5c'),BED=C3(WCO.bed);\n"
  "      /* the lawn is each plot's own (its colour and tone, as on the plots round it); the bank takes the colour of the plot it lies in */\n"
  "      const plotAt=(x,z)=>C[Math.floor(Math.min(X1-1e-4,Math.max(X0,x))+N/2)][Math.floor(Math.min(Z1-1e-4,Math.max(Z0,z))+N/2)],LWC=new Map(),lwOf=(x,z)=>{const p=plotAt(x,z);let e=LWC.get(p);\n"
  "        if(!e){const LW=C3(capTone(p,capC(p)));e={LW,LWET:LW.clone().multiplyScalar(winter?.93:night?.8:.72),LDN:LW.clone().multiplyScalar(winter?.9:.7)};LWC.set(p,e)}return e};\n"
  "      const bankCol=(x,z,h)=>{const {LW,LWET,LDN}=lwOf(x,z);if(h>=wy){const e=h-wy,nz=.5+.5*Math.sin(x*9.1+z*4.3)*Math.sin(z*7.7-x*3.1);return LW.clone().lerp(LWET,1-SS(e,.0015,.006+.004*nz))}\n"
  "        const dd=wy-h;return lc(lc(LDN,FLR,SS(dd,0,.03)),BED,SS(dd,.03,D*.8))};"),
 ("      put(B.flat,lawn,GK,false);if(B.skirt)put(B.skirt,'#8d603f',{side:THREE.DoubleSide},false);\n"
  "      if(B.bank.index.count){const bm=new THREE.Mesh(B.bank,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95,metalness:0}));bm.receiveShadow=true;world.add(bm)}",
  "      /* the flat lawn laid plot by plot (no triangle of the grid crosses a plot's edge) */{const fp=B.flat.attributes.position.array,byP=new Map();for(let k=0;k<fp.length;k+=9){const p=plotAt((fp[k]+fp[k+3]+fp[k+6])/3,(fp[k+2]+fp[k+5]+fp[k+8])/3);let a=byP.get(p);if(!a)byP.set(p,a=[]);for(let m=0;m<9;m++)a.push(fp[k+m])}\n"
  "        byP.forEach((a,p)=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(a,3));g.computeVertexNormals();put(g,capTone(p,capC(p)),GK,false)})}\n"
  "      if(B.skirt)put(B.skirt,'#8d603f',{side:THREE.DoubleSide},false);\n"
  "      if(B.bank.index.count){const bkM=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,metalness:0});gnd(bkM,GK.gnd);const bm=new THREE.Mesh(B.bank,bkM);bm.receiveShadow=true;world.add(bm)}"),
 # 4. the 2 mm let-down of a slab's side face also next to a wet plot or a basin plot level with it
 ("if(!n||isW(n)||n.wet||n.bsn||MSET.has(n)||n.t==='bridge'||",
  "if(!n||isW(n)||MSET.has(n)||n.t==='bridge'||"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true', help='only verify that every anchor occurs exactly once')
    ap.add_argument('--src', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index_orig.html'))
    ap.add_argument('-o', '--out', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index_fix.html'))
    a = ap.parse_args()
    h = open(a.src, encoding='utf-8').read()
    bad = 0
    for k, (old, new) in enumerate(R, 1):
        n = h.count(old)
        if n != 1:
            print(f'anchor {k}: found {n} times (need 1): {old[:80]!r}')
            bad += 1
        elif new in h and new != old and h.count(new) and old not in new:
            pass
    if bad:
        sys.exit(1)
    print(f'ok: {len(R)} anchors, each exactly once; src md5 {hashlib.md5(h.encode()).hexdigest()}')
    if a.check:
        return
    if os.path.realpath(a.out) == MAIN:
        sys.exit('refusing to write the main app')
    for old, new in R:
        h = h.replace(old, new, 1)
    open(a.out, 'w', encoding='utf-8').write(h)
    print('wrote', a.out)


if __name__ == '__main__':
    main()

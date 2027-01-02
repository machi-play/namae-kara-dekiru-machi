#!/usr/bin/env python3
"""[pinesnow] お寺の松 in winter: the temple's cloud-pruned black pine turned its pads a flat pale grey-white all over (top, sides and underside), so in snow
it read as a stack of white discs with no pine left in it. Each variant keeps the pads pine green in winter and puts the snow on them instead.

  python3 fix_pinesnow.py --variant N --src IN.html -o OUT.html   write the patched app to OUT (refuses to write into the main app's folder)
  python3 fix_pinesnow.py --check --src IN.html                   only verify that every anchor occurs exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  綿帽子: a thick rounded snow cushion on each pad, bulging a little past the pad's side, the green underside showing (庭木の綿帽子)
  --variant 2  薄雪: a thin patchy dusting on the pads' upper faces only, the green showing through (初雪の朝の松)
  --variant 3  雪の塊: a few soft lumps of snow sitting on each pad, dark green between them (円山応挙「雪松図屏風」)
  --variant 4  雪吊り + 綿帽子: variant 1 with a pole up through the crown and straw ropes fanning from its top to the pads' rims (兼六園 唐崎松)

Applies to the app as it is and to fix_templeflicker.py's output (which rewrites the pine's branches). Only winter changes: in the other seasons
the pine is built exactly as before. Every replacement is exact-once. Nothing draws from the town's random stream.
"""
import argparse, hashlib, os, sys

MAIN = '/home/user/name-town/index.html'
CMT = "/* Japanese black pines: a leaning trunk carrying flat cloud-pruned pads */"
NC = "nc=winter?'#dfe8e2':'#2f5f3a'"
LOOP = "[[.12,.24,.13,0],[.2,.34,.11,1],[.06,.4,.09,-1],[.16,.47,.07,0]].forEach("
PAD = "add(SPH(r*s,10,6).scale(1,.38,1),nc,x,y*s+.01,z,{flatShading:true})})};"

# the cushion of variants 1 and 4: an ellipsoid 1.04 times as wide as the pad and .3 of its radius high, its centre .21 R above the pad's, so it comes out of
# the pad about .1 R above the pad's middle and bulges a little past the pad's side above that; the pad's lower part stays green
CAP = "const SNC='#f4f7fa',cap=([x,y,z,R])=>add(SPH(R,10,6).scale(1.04,.3,1.04),SNC,x,y+.21*R,z,{flatShading:true});"

SNOW = {
  1: ("/* in winter a thick rounded cap of snow (綿帽子) on each pad, the pad's green underside showing */\n        " + CAP +
      "const pineSnow=PD=>PD.forEach(cap);"),
  2: ("/* in winter a thin dusting (薄雪) on the pads' upper faces only, in patches, the green showing through: the pad is coloured by height and a fixed\n"
      "           per-vertex pattern (a vertex-coloured pad is left out of the town's snow cover, which would whiten its whole top) */\n"
      "        const pineSnow=PD=>{const G=new THREE.Color('#2f5f3a'),W=new THREE.Color('#eef3f6');PD.forEach(([x,y,z,R,m],i)=>{const p=m.geometry.attributes.position,c=new Float32Array(p.count*3);\n"
      "          for(let k=0;k<p.count;k++){const h=p.getY(k)/(.38*R),X=p.getX(k)/R,Z=p.getZ(k)/R,n=.5+.3*Math.sin(X*9.3+Z*4.1+i*2.1)+.2*Math.sin(Z*11.7-X*6.3+i*5.3),t=Math.min(1,Math.max(0,(h-.3)*2.2))*Math.min(1,Math.max(.12,(n-.3)*2.4));\n"
      "            c[k*3]=G.r+(W.r-G.r)*t;c[k*3+1]=G.g+(W.g-G.g)*t;c[k*3+2]=G.b+(W.b-G.b)*t}\n"
      "          m.geometry.setAttribute('color',new THREE.BufferAttribute(c,3));m.material=mat('#ffffff',{vertexColors:true,flatShading:true})})};"),
  3: ("/* in winter soft lumps of snow sitting on each pad (after 円山応挙「雪松図屏風」), dark green between them: one in the middle, two or three round it,\n"
      "           each sunk into the pad's top and tilted with it; the pad itself is left out of the town's snow cover */\n"
      "        const pineSnow=PD=>PD.forEach(([x,y,z,R,m],i)=>{m.userData.nosnow=1;const n=R>.1?3:2,L=[[0,0,.3]];for(let k=0;k<n;k++){const a=i*1.3+k*Math.PI*2/n;L.push([Math.cos(a)*.45,Math.sin(a)*.45,.22])}\n"
      "          L.forEach(([u,v,c])=>{const rr=Math.hypot(u,v),sy=.38*Math.sqrt(1-rr*rr),cl=add(SPH(c*R,10,6).scale(1.25,.5,1.05),'#f4f7fa',x+u*R,y+(sy+.03)*R,z+v*R,{flatShading:true});\n"
      "            cl.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),new THREE.Vector3(u,sy/.1444,v).normalize())})});"),
  4: ("/* in winter 雪吊り (兼六園の唐崎松): a pole from inside the paved ground slab up through the top pad's middle, a straw knot at its head, and twelve straw ropes fanning\n"
      "           from it to the pads' rims, each tied into the pad's thick cap of snow (綿帽子) */\n        " + CAP +
      "const pineSnow=(PD,s)=>{PD.forEach(cap);const [X,,Z]=PD[PD.length-1],Y=.78*s;rod(X,.05,Z,X,Y,Z,.0055*s,'#8a6a44');add(new THREE.ConeGeometry(.012*s,.03*s,8),'#b89a5e',X,Y+.01*s,Z);\n"
      "          for(let k=0;k<12;k++){const a=k/12*Math.PI*2+.13,dx=Math.cos(a),dz=Math.sin(a);let e=null,o=-1;PD.forEach(([x,y,z,R])=>{const ex=x+dx*.95*R,ez=z+dz*.95*R,w=(ex-X)*dx+(ez-Z)*dz;if(w>o){o=w;e=[ex,y+.21*R,ez]}});\n"
      "            rod(X,Y,Z,e[0],e[1],e[2],.0014*s,'#d9c89a')}};"),
}


def edits(variant):
    if variant == 0:
        return []
    call = "pineSnow(PD,s)" if variant == 4 else "pineSnow(PD)"
    return [
        (CMT, CMT[:-3] + "; in winter the pads stay pine green and the snow lies on them */\n        " + SNOW[variant]),
        (NC, "nc='#2f5f3a'"),
        (LOOP, "const PD=[];" + LOOP),
        (PAD, "PD.push([x,y*s+.01,z,r*s,add(SPH(r*s,10,6).scale(1,.38,1),nc,x,y*s+.01,z,{flatShading:true})])});if(winter)" + call + "};"),
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2, 3, 4])
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    bad = [(o[:80], t.count(o)) for o in (CMT, NC, LOOP, PAD) if t.count(o) != 1]
    if bad:
        for o, n in bad:
            print('anchor x%d: %s' % (n, o))
        sys.exit(1)
    if a.check:
        print('check ok: 4 anchors, each exactly once (variants 1-4)')
        return
    if a.variant is None or not a.o:
        ap.error('--variant and -o are required unless --check')
    if os.path.realpath(a.o) == os.path.realpath(MAIN) or os.path.realpath(os.path.dirname(os.path.abspath(a.o))) == os.path.realpath(os.path.dirname(MAIN)):
        sys.exit('refusing to write into the main app folder: ' + a.o)
    for o, n in edits(a.variant):
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(t)
    print('variant %d written to %s' % (a.variant, a.o))


if __name__ == '__main__':
    main()

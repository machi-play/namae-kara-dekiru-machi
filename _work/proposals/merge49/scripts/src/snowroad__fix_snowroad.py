#!/usr/bin/env python3
"""snowroad: in winter the streets look ploughed (除雪済み) instead of spotless. Other seasons are unchanged.

Now (v0): in winter the carriageway is one flat pale grey ('#cdd3d8', kept out of the app's snow cover as a cleared road) with crisp
white markings, and nothing at the kerbs.

  variant 1  路肩の雪の山: low, soft, lumpy banks of ploughed snow at the foot of both kerbs of every straight street cell
             (after a Sapporo street in winter: the snow the plough pushed to the kerb). They lie in the strip between the cars' wheels
             (lane centres .2 from the middle, a car .18 wide) and the kerb's face (.37): never in a lane, never on the pavement.
             Gaps: short of a crossroads (its zebra and stop line) and of a level crossing, at a driveway's dropped kerb, a landmark's
             way in, a house's door path, a car park, bike park or bus stop facing the street; none at a dead end (cars turn round there)
             or beside the station; they stop short of a bridge, a tunnel mouth and the island's edge. One batch of half-spheres with
             jittered outlines, sunk 2 mm into the asphalt and into the kerb (no face lies on another).
  variant 2  1 + わだち (after a residential street in snow country): on the carriageway two faint darker packed tracks per lane and a
             thin slushy grey-white along both edges; a shader tint of the road's own top (no geometry, so no z-fighting).
  variant 3  薄く残る雪 (after a Tokyo street the morning after snow): no banks; the carriageway keeps a thin patchy dusting of
             packed snow, worn through to wet asphalt in the wheel tracks, more of it at the edges; the markings show between patches.

  --variant N  1 (default), 2 or 3
  --check      only verify that every anchor of every variant occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required unless --check; never into /home/user/name-town)

usage: python3 fix_snowroad.py --src SRC -o DST [--variant N]   |   python3 fix_snowroad.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import os
import sys

MAIN_DIR = '/home/user/name-town'

# ---- the road's top: a material option rdw (winter road) gives it the shader below
OLD_MAT = ("const mat=(c,o={})=>{const k=c+JSON.stringify(o);let m=MC.get(k);if(!m){const {gnd:gk,...oo}=o||{};"
           "m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);MC.set(k,m)}return m};")
NEW_MAT = ("const mat=(c,o={})=>{const k=c+JSON.stringify(o);let m=MC.get(k);if(!m){const {gnd:gk,rdw,...oo}=o||{};"
           "m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);if(rdw)rdSnow(m);MC.set(k,m)}return m};")

OLD_CAP = "col=c.fld&&!nemoB()?(winter?'#93a374':'#86b84a'):capTone(c,cc);put(TR(seamCap(c,gw,h,gd,NT),gx,ty-.08+h/2,gz),col,GO(c));"
NEW_CAP = "col=c.fld&&!nemoB()?(winter?'#93a374':'#86b84a'):capTone(c,cc);put(TR(seamCap(c,gw,h,gd,NT),gx,ty-.08+h/2,gz),col,winter&&c.t==='road'?{rdw:1}:GO(c));"

OLD_GND = "  const gnd=(m,k)=>{"

# the tint, per variant, on the top of a street cell. In scope: col (the road's colour), g (town coordinates, the cell's corner at whole numbers), a (distance from the
# middle across the street, 0-.5; in a junction the smaller of the two, so the edges and the middle carry on from the streets into it) and rdT(lo,hi), the two wheel tracks
# of each lane (the wheels .055 either side of the lane centre at .2: tracks at .145 and .255 from the middle; in a junction both ways), wavering a little along the street
TINT = {
    2: ("/* わだち: the tracks packed, darker and a little wet, broken up along the street */float tr=rdT(.007,.02)*(.45+.55*rdV(vec2((g.x+g.y)*5.,a*9.))),"
        "/* slush: a thin ragged grey-white band between the outer track and the bank at the kerb */sl=smoothstep(.265,.3,a+.02*(rdV(vec2((g.x+g.y)*8.,3.))-.5))*(.55+.45*rdV(g*14.));"
        "col=mix(col,vec3(.36,.35,.33),.42*tr);col=mix(col,vec3(.8,.82,.84),.75*sl);col*=1.+(rdV(g*23.)-.5)*.05;"),
    3: ("/* a thin dusting of packed snow in small patches, worn through to wet asphalt in the wheel tracks; more of it at the kerbs and in the middle, where wheels seldom go */"
        "float tr=rdT(.008,.022)*(.6+.4*rdV(g*9.)),n=rdV(g*7.3)*.55+rdV(g*19.)*.45,sn=smoothstep(.4,.48,n+.22*smoothstep(.28,.36,a)+.1*(1.-smoothstep(0.,.06,a))-.85*tr+.02);"
        "col=mix(vec3(.15,.155,.165),vec3(.9,.915,.935),sn)*(1.+(rdV(g*29.)-.5)*.05);"),
}


def rd_snow(v):
    return ("  /* [snowroad] the winter street's top (material option rdw): a tint in the town's own coordinates. A small map of the town's cells (RDU.uRd, one texel a cell: 0 no street,"
            " .33 a junction or level crossing, .67 a street along x, 1 a street along z) says which way the traffic runs, so the tint follows the lanes */\n"
            "  const RDU={uRd:{value:null},uRdN:{value:1}};\n"
            "  const rdSnow=m=>{m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,RDU);\n"
            "      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vRP;varying float vRU;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvRP=transformed;vRU=normal.y;');\n"
            "      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vRP;varying float vRU;uniform sampler2D uRd;uniform float uRdN;\\n"
            "float rdH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}\\nfloat rdV(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(rdH(i),rdH(i+vec2(1,0)),f.x),mix(rdH(i+vec2(0,1)),rdH(i+vec2(1,1)),f.x),f.y);}\\n"
            "float rdK(float a,float al,float lo,float hi){float w=.006*sin(al*2.3)+.004*(rdV(vec2(al*3.,a*7.))-.5);return max(1.-smoothstep(lo,hi,abs(a-.145-w)),1.-smoothstep(lo,hi,abs(a-.255-w)));}')\n"
            "        .replace('#include <color_fragment>','#include <color_fragment>\\n{vec2 g=vRP.xz+uRdN*.5;float d=texture2D(uRd,(floor(g)+.5)/uRdN).r;if(vRU>.5&&d>.1){vec2 f=abs(fract(g)-.5);bool J=d<.5,Z=d>.84;"
            "float a=J?min(f.x,f.y):Z?f.x:f.y;vec3 col=diffuseColor.rgb;\\n#define rdT(lo,hi) (J?max(rdK(f.x,g.y,lo,hi),rdK(f.y,g.x,lo,hi)):Z?rdK(f.x,g.y,lo,hi):rdK(f.y,g.x,lo,hi))\\n"
            + TINT[v] +
            "diffuseColor.rgb=col;}}')};\n"
            "    m.customProgramCacheKey=()=>'rdw'};\n")


def new_gnd(v):
    return rd_snow(v) + OLD_GND


# ---- before the cells are drawn: the street map for the shader (2, 3) and the banks' helper (1, 2)
OLD_LOOP = "    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);"
MAP = ("    /* [snowroad] which way each street cell runs, for the winter street's tint (rdSnow) */"
       "if(winter){const D=new Uint8Array(N*N*4);L.all.forEach(c=>{if(c.t==='road')D[(c.j*N+c.i)*4]=c.rail||c.dir==='x'?85:c.dir==='i'?170:255});"
       "const t=new THREE.DataTexture(D,N,N);t.needsUpdate=true;if(RDU.uRd.value)RDU.uRd.value.dispose();RDU.uRd.value=t;RDU.uRdN.value=N}\n")
BANK = ("    /* [snowroad] 路肩の雪の山 (after a Sapporo street in winter: the snow the plough pushed to the kerb): low, lumpy banks along the foot of both kerbs of a straight street cell,\n"
        "       in the strip between the cars' wheels (lane centres .2 from the middle, a car .18 wide) and the kerb's face (.37), never on the pavement. Gaps where people or cars cross:\n"
        "       short of a crossroads (its zebra and stop line, .34 from it) and of a level crossing, a driveway's dropped kerb (KC), a landmark's way in (lgBlock), a house's door path,\n"
        "       a car park, bike park or bus stop facing the street; none at a dead end (the cars turn round there) or beside the station; short of a bridge, a tunnel mouth and the island's edge.\n"
        "       Half-spheres with jittered outlines in one batch, sunk 2 mm into the asphalt (and into the kerb), so no face lies on another */\n"
        "    const BKD=winter?L.all.flatMap(h=>h.door?.path?.length?[h.door.path[h.door.path.length-1]]:[]):[],\n"
        "      snowBank=(c,al,s,x0,ty,z0)=>{const m=C[c.i+(al?0:s)]?.[c.j+(al?s:0)],A=al?[1,0]:[0,1],q=rng(c.i*977+c.j*131+s*7+5),G=[];let lo=-.5,hi=.5;\n"
        "        if(m?.o?.k==='lm'&&m.o.ref.lm==='station'||m?.use&&['pk','bus','bike'].includes(m.use.k)&&m.i+m.use.f[0]===c.i&&m.j+m.use.f[1]===c.j)return;\n"
        "        for(const e of [-1,1]){const n=C[c.i+A[0]*e]?.[c.j+A[1]*e];let r;if(!n)r=.47;else if(n.t==='bridge')r=.46;else if(n.t==='road')r=n.rail||n.dir!==c.dir?.16:.5;else if(tunAt(c,A[0]*e,A[1]*e))r=.3/* the portal's wing walls reach .14 into the cell */;else return;if(e<0)lo=-r;else hi=r}\n"
        "        (KC.get(c)||[]).forEach(k=>{if(k.s===s)G.push([k.a0-.05,k.a1+.05])});\n"
        "        BKD.forEach(([x,z])=>{const u=al?x-x0:z-z0,v=(al?z-z0:x-x0)*s;if(Math.abs(u)<.65&&v>.1&&v<1.2)G.push([u-.13,u+.13])});\n"
        "        G.sort((p,r)=>p[0]-r[0]);const F=[];let p=lo;G.forEach(([a,b])=>{if(a>p)F.push([p,Math.min(a,hi)]);p=Math.max(p,b)});if(p<hi)F.push([p,hi]);\n"
        "        const P=(u,v)=>al?[x0+u,z0+s*v]:[x0+s*v,z0+u];\n"
        "        /* a bank runs on into the next street cell's (open ends, oa / ob); where it stops it tapers off */\n"
        "        F.forEach(([a,b])=>{if(b-a<.1)return;const oa=a<=-.5,ob=b>=.5;for(let u=a+(oa?0:.035);u<b-(ob?0:.03);){const rl=.045+q()*.05,uc=u+rl*.7,t=Math.min(1,oa?1:(uc-a)/.12,ob?1:(b-uc)/.12),r2=Math.min(rl,oa?1:uc-a-.005,ob?1:b-uc-.005);u+=rl*(.5+q()*.35);\n"
        "          const rw=.024+q()*.008,v=.372-rw-q()*.004,h=(.032+q()*.04)*(.4+.6*t),sd=q()*100;if(r2<.02||[uc-r2-.03,uc,uc+r2+.03].some(w=>lgBlock(...P(w,v))))continue;\n"
        "          const g=new THREE.SphereGeometry(1,7,3,0,Math.PI*2,0,Math.PI/2),pa=g.attributes.position;\n"
        "          for(let i=0;i<pa.count;i++){const x=pa.getX(i),y=pa.getY(i),z=pa.getZ(i),k=1+.24*(Math.abs(Math.sin(x*12.9+y*78.2+z*37.7+sd)*43758.5)%1-.5);pa.setXYZ(i,x*k,y*k,z*k)}\n"
        "          g.computeVertexNormals();g.scale(al?r2:rw,h,al?rw:r2);g.rotateY((q()-.5)*.12);const [x,z]=P(uc,v);g.translate(x,ty-.002,z);put(g,'#d9dfe5')}})};\n")

OLD_PAVE = "if(!c.rail)[-1,1].forEach(s=>lgPave(c,al,s,x0,ty,z0));"
NEW_PAVE = OLD_PAVE + "if(winter&&!c.rail)[-1,1].forEach(s=>snowBank(c,al,s,x0,ty,z0));"


def variant(v):
    R = []
    if v in (2, 3):
        R += [(OLD_MAT, NEW_MAT), (OLD_CAP, NEW_CAP), (OLD_GND, new_gnd(v))]
    pre = (MAP if v in (2, 3) else '') + (BANK if v in (1, 2) else '')
    R.append((OLD_LOOP, pre + OLD_LOOP))
    if v in (1, 2):
        R.append((OLD_PAVE, NEW_PAVE))
    return R


VARIANTS = (1, 2, 3)


def main(a):
    src = dst = None
    var = 1
    check = False
    i = 0
    while i < len(a):
        if a[i] == '--variant':
            var = int(a[i + 1]); i += 2
        elif a[i] == '--check':
            check = True; i += 1
        elif a[i] == '--src':
            src = a[i + 1]; i += 2
        elif a[i] == '-o':
            dst = a[i + 1]; i += 2
        else:
            sys.exit(__doc__)
    if not src or (not check and not dst):
        sys.exit(__doc__)
    if var not in VARIANTS:
        sys.exit('variant must be 1, 2 or 3')
    t = open(src, encoding='utf8').read()
    bad = []
    for v in (VARIANTS if check else (var,)):
        for o, _ in variant(v):
            n = t.count(o)
            if n != 1:
                bad.append('variant %d: anchor x%d: %s' % (v, n, o[:90]))
    if bad:
        sys.exit('\n'.join(bad))
    if check:
        print('ok: every anchor of variants 1-3 occurs exactly once')
        return
    d = os.path.realpath(dst)
    if d == MAIN_DIR or d.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write under ' + MAIN_DIR)
    for o, n in variant(var):
        t = t.replace(o, n)
    open(dst, 'w', encoding='utf8').write(t)
    print('variant %d written to %s' % (var, dst))


if __name__ == '__main__':
    main(sys.argv[1:])

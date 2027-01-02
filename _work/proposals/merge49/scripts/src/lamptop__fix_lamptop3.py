#!/usr/bin/env python3
"""fix_lamptop3.py - street lamps and car lamps at dusk and night: directional light (向きのある光, decided 12/21 as 案3).

A lamp throws its light one way, so none of it is a round ball of light.
  Street lamp: a lit plate just under the lens of the lamp head (the model's emissive part), a small glare at the lens that shows from
  below and beside and has nothing above the lens's plane (so the head's top and sides stay dark: later_list 449), and light on the ground.
  Car: a small glare on each head lamp lens, there only while the lamp faces the eye; a small red glow on each tail lamp, seen from
  behind only; and the light the head lamps throw on the road ahead of the car (no round glows outside the body).
  Every kind is one shader material shared by all lamps, weaker at dusk than at night.

Variants (from /home/user/proposals/lamptop/fix_lamptop.py, same numbers):
  3  as decided: the pool on the ground under the lens; the head lamps' patch on the road, two lobes widening and merging.
  5  a little softer: glares a little weaker; the street lamp's pool small, on the pavement round the post (not across the road);
     the road patch a low beam: one wide, short patch, brightest at the bumper, fading before a gently wavering far edge.
  6  as 5, clearly softer.

Stacks after the merge49 lamp chain (tunpool -> lampcap -> gardenlamp -> lampglow). Overlaps with lampglow: lampglow wraps the street
lamp's round glow in eyeGlow (moved toward the eye); here that glow and the bulb beside the head go, replaced by the lens glare (which
does its own move toward the eye), so the street lamp no longer uses eyeGlow; eyeGlow stays for every other lamp. The cars' two round
glow materials (headMat, tailMat) go, and so does their clipping line; lampglow's eyeGlow definition just before them is kept.
The lit plate under the lens is tagged like the bulb it replaces (rvAs(RVLB)), so it moves with its lamp in the reveal.
fix_lampdisc.py (the street lamp's light moved from a fixed spot beside the head into the model's lens) is taken in: the plate, the glare
and the pool here are placed at the lens read from the model the same way (its emissive part through the part's matrix). This applies
either right after lampglow or after lampglow -> lampdisc (it replaces the same line in either form); lampdisc is not needed with it.

usage: fix_lamptop3.py --variant 3|5|6 --src IN -o OUT
       fix_lamptop3.py --check --src IN        (every variant applies; writes nothing)
"""
import argparse, os, sys

APP_DIR = '/home/user/name-town'

# ---- street lamp head: the bulb, its round glow (eyeGlow, from lampglow) and the pool; as lampglow leaves it (the light at a fixed
# (.12,.58,.12) beside the head) or as fix_lampdisc.py leaves it (the light moved into the lens); exactly one of the two must be there
OLD_LAMP = ("hs=fitS('lamp',0,.62);inst('lamp',lx,ty,lz,3*Math.PI/4,hs);const hx=lx+.12,hz=lz+.12,hy=ty+.58;\n"
            "        if(lit){rvAs(RVLB,()=>put(TR(SPH(.035,16,10),hx,hy-.02,hz),winLit,Object.assign({},emis,{flatShading:false})));"
            "eyeGlow(glow(hx,hy-.02,hz,.7));pool(hx,ty,hz,1.5)}}")
OLD_LAMP_DISC = ("hs=fitS('lamp',0,.62);inst('lamp',lx,ty,lz,3*Math.PI/4,hs);/* [lampdisc] the light sits in the model's own lens (the lit part, in the underside of the head at the arm's end), "
                 "turned and scaled as the lamp is; a fixed (.12,.56,.12) put it about .1 out past the head, a ball of light hanging in the air on its own */"
                 "const hp=(MODELS.lamp.lens||(MODELS.lamp.lens=(p=>{p.g.computeBoundingBox();const b=p.g.boundingBox.clone().applyMatrix4(p.mx);return b.getCenter(new THREE.Vector3()).setY(b.min.y)})"
                 "(MODELS.lamp.parts.find(p=>p.m.emissive&&p.m.emissive.getHex())))).clone().applyAxisAngle(new THREE.Vector3(0,1,0),3*Math.PI/4).multiplyScalar(hs),"
                 "hx=lx+hp.x,hz=lz+hp.z,hy=ty+hp.y;\n"
                 "        if(lit){rvAs(RVLB,()=>put(TR(SPH(.02,16,10),hx,hy,hz),winLit,Object.assign({},emis,{flatShading:false})));eyeGlow(glow(hx,hy,hz,.7));pool(hx,ty,hz,1.5)}}")
# the lens's box, read once from the model (its one emissive part, through the part's own matrix, as fix_lampdisc.py does), in the model's frame;
# the lens's underside in world space: the plate, the glare and the pool are placed by it
LENS_AT = ("const lb=MODELS.lamp.lensBox||(MODELS.lamp.lensBox=(p=>{p.g.computeBoundingBox();return p.g.boundingBox.clone().applyMatrix4(p.mx)})"
           "(MODELS.lamp.parts.find(p=>p.m.emissive&&p.m.emissive.getHex()))),"
           "L=lb.getCenter(new THREE.Vector3()).setY(lb.min.y).applyAxisAngle(new THREE.Vector3(0,1,0),rl).multiplyScalar(hs).add(new THREE.Vector3(lx,ty,lz));\n          ")
# a lit plate 2.5 mm proud of the lens's underside, 3 mm inside its edges, its top inside the lens (no shared faces); tagged like the bulb was
PLATE = ("/* a shade: the lit face is the underside, a bright plate just under the lens; it moves with its lamp in the reveal */"
         "rvAs(RVLB,()=>put(TR(new THREE.BoxGeometry((lb.max.x-lb.min.x)*hs-.006,.0035,(lb.max.z-lb.min.z)*hs-.006),L.x,L.y-.00075,L.z,rl),winLit,lampE));")
GLARE = "{const g=lampSpr(LLENS);g.scale.setScalar(.14);g.position.copy(L);world.add(g)}"
LAMP_HEAD = ("hs=fitS('lamp',0,.62),rl=3*Math.PI/4;inst('lamp',lx,ty,lz,rl,hs);\n        if(lit){/* [lamp light] the lamp shines down through the lens under its head "
             "(the model's emissive part): a lit plate just under the lens, a glare at the lens that shows from below and beside and has nothing above the lens's plane "
             "(the head's top and sides stay dark), %s */" + LENS_AT + PLATE + GLARE + "%s}}")
NEW_LAMP = {
    3: LAMP_HEAD % ("and the pool on the ground under the lens", "pool(L.x,ty,L.z,1.5)"),
    # 5 and 6: a small pool lying on the pavement the post stands on (.13 wide, .035 high, along the street), in the street lamps' own pool material
    5: LAMP_HEAD % ("and a small pool of light lying on the pavement the post stands on (.13 wide, .035 high, along the street), so it never spreads across the road",
                    "{const al=c.dir!=='j',m=new THREE.Mesh(poolG,LPOOL);m.position.set(al?lx:lx-.035,ty+.037,al?lz-.035:lz);m.scale.set(al?.8:.13,1,al?.13:.8);m.renderOrder=2;world.add(m)}"),
}
NEW_LAMP[6] = NEW_LAMP[5]

# ---- the cars' lamps: round glows at fixed spots outside the body
OLD_CAR = ("if(lit){[-.09,.09].forEach(o=>{const sp=new THREE.Sprite(headMat);sp.scale.setScalar(.28/sc);sp.position.set(o/sc,.07/sc,.2/sc);car.add(sp)});"
           "[-.05,.05].forEach(o=>{const sp=new THREE.Sprite(tailMat);sp.userData.tail=1;sp.scale.setScalar(.07/sc);sp.position.set(o/sc,.06/sc,-.19/sc);car.add(sp)})}")
# a glare on each lens (one per side of a lens part), and the patch the head lamps throw on the road: a trapezoid from the lamps' front, 6 mm above the road
CAR_LAMPS = ("if(lit){/* [lamp light] each lamp's light comes from the model's own lens (head lamps: the pale emissive part, facing forward; tail lamps: the part named tail, "
             "facing back), one per side: a glare on the lens's face, sized by the lens, that shows only while the lamp faces the eye (a tail lamp's, red, only from behind), "
             "and ahead of the head lamps the soft patch of light they throw on the road */const "
             "side=(g,s)=>{const b=new THREE.Box3(),a=g.attributes.position,v=new THREE.Vector3();for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i);if(v.x*s>0)b.expandByPoint(v)}return b},H=[];\n"
             "          MODELS[km].parts.forEach(pt=>{const nz=pt.m.name==='tail'?-1:pt.m.emissive.getHex()===0xfff3c4?1:0;if(nz)[-1,1].forEach(s=>{const b=side(pt.g,s),"
             "P=b.getCenter(new THREE.Vector3()).setZ(nz>0?b.max.z:b.min.z),w=b.max.x-b.min.x,sp=lampSpr(nz>0?LHEAD:LTAIL);sp.scale.setScalar(w*(nz>0?3.5:2.2));sp.position.copy(P);"
             "if(nz<0)sp.userData.tail=1;else H.push([P,w]);car.add(sp)})});\n"
             "          if(H.length){const x0=Math.min(...H.map(([P,w])=>P.x-%s)),x1=Math.max(...H.map(([P,w])=>P.x+%s)),z0=Math.max(...H.map(([P])=>P.z)),l=%s/sc,y=.006/sc,d=(x1-x0)/2,"
             "g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([x0,y,z0,x1,y,z0,x1+d,y,z0+l,x0-d,y,z0+l],3));"
             "g.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setIndex([0,1,2,0,2,3]);car.add(lampSpr(LROAD,g))}}")
NEW_CAR = {
    3: CAR_LAMPS % ('w', 'w', '.45'),
    # 5 and 6: the low beam's patch is shorter and wider (a lens's width more each side); its own sideways fade leaves its sides dark
    5: CAR_LAMPS % ('2*w', '2*w', '.3'),
}
NEW_CAR[6] = NEW_CAR[5]

# ---- the materials: the kinds of directional light, in place of the cars' two round glow materials (lampglow's eyeGlow stays just before them)
OLD_MATS = "const headMat=glowMat.clone(),tailMat=glowMat.clone();tailMat.color.set('#ff2a14');"
ROAD = {
    3: ("two lobes from the lamps that widen and merge as they reach out, fading with distance",
        "float x=vUv.x*2.-1.,y=vUv.y,w=.3+.35*y,p=(x-.5*(1.-y))/w,q=(x+.5*(1.-y))/w,"
        "a=.32*(exp(-p*p)+exp(-q*q))*smoothstep(0.,.15,y)*pow(1.-y,1.3)*(1.-smoothstep(.8,1.,abs(x)));"),
    # 5 and 6: one patch across (the two lamps' light merged, a little stronger in front of each lamp), brightest at the bumper, fading out
    # before a far edge that wavers gently across, so neither the shape's sides nor its far end show
    5: ("a low beam: one wide, short patch, brightest at the bumper, fading out before a gently wavering far edge",
        "float x=vUv.x*2.-1.,y=vUv.y,e=.8+.06*sin(x*5.7+1.3)+.04*sin(x*12.1+.4),w=.52+.2*y,"
        "a=%s*exp(-x*x/(w*w))*(1.+.18*cos(x*6.3)*(1.-y))*smoothstep(0.,.05,y)*(1.-smoothstep(.1,e,y))*(1.-smoothstep(.55,1.,abs(x)));"),
}
# strengths: (street lamp glare, head lamp glare, road patch, street lamps' pool against the town's pools)
K = {3: ('1.5', '1.6', None, None), 5: ('1.1', '1.15', '.24', '.9'), 6: ('.8', '.85', '.15', '.65')}
LIGHT = (
    "/* [lamp light] a lamp throws its light one way, so none of it is a round ball of light. Each kind below is one shader material shared by every lamp, drawn as a sprite "
    "with a shape of its own (lampSpr), so the town's rules for glows hold for it too: it waits for the town to land in the reveal, and a car's are hidden in a tunnel "
    "(but the tail lamps) and past the island's edge. LDIM: all of it weaker at dusk (the sky still light) than at night, set per town */\n"
    "  const LDIM={value:1},lampMat=(col,k,u,vs,fs,o)=>new THREE.ShaderMaterial(Object.assign({uniforms:Object.assign({uDim:LDIM,uCol:{value:new THREE.Color(col).multiplyScalar(k)}},u),"
    "transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,clipping:true,clippingPlanes:CLIP,\n"
    "      vertexShader:'#include <common>\\n#include <clipping_planes_pars_vertex>\\n'+vs.replace(/}$/,'\\n#include <clipping_planes_vertex>\\n}'),\n"
    "      fragmentShader:'#include <common>\\n#include <clipping_planes_pars_fragment>\\nuniform float uDim;uniform vec3 uCol;\\n'+fs.replace('{','{\\n#include <clipping_planes_fragment>\\n')"
    ".replace(/}$/,'gl_FragColor=vec4(uCol,clamp(a*uDim,0.,1.));\\n#include <tonemapping_fragment>\\n#include <colorspace_fragment>\\n}')},o)),\n"
    "    /* a lens's glare: a small glow at the lens facing the eye, there only while the lens faces the eye (uAx: the way the lamp shines, in the sprite's frame; uF: the cosines "
    "between that and the way to the eye over which it comes up), moved toward the eye by half its size as it comes up so the lamp's housing never cuts it; "
    "with uCut nothing of it shows above the lens's plane */\n"
    "    lensMat=(col,k,ax,f0,f1,cut)=>lampMat(col,k,{uAx:{value:new THREE.Vector3(...ax)},uF:{value:new THREE.Vector2(f0,f1)},uCut:{value:cut}},\n"
    "      'uniform vec3 uAx;uniform vec2 uF;varying vec2 vUv;varying float vA,vH;void main(){vec3 o=(modelMatrix*vec4(0.,0.,0.,1.)).xyz,E=normalize(cameraPosition-o);"
    "float s=length(modelMatrix[0].xyz);vA=smoothstep(uF.x,uF.y,dot(E,normalize(mat3(modelMatrix)*uAx)));'+\n"
    "      'vec3 w=o+E*.5*s*vA+(vec3(viewMatrix[0][0],viewMatrix[1][0],viewMatrix[2][0])*position.x+vec3(viewMatrix[0][1],viewMatrix[1][1],viewMatrix[2][1])*position.y)*s;"
    "vH=(w.y-o.y)/s;vUv=uv;vec4 mvPosition=viewMatrix*vec4(w,1.);gl_Position=projectionMatrix*mvPosition;}',\n"
    "      'uniform float uCut;varying vec2 vUv;varying float vA,vH;void main(){float r=length(vUv-.5)*2.,"
    "a=vA*(exp(-r*r*18.)+.35*exp(-r*r*5.))*(1.-smoothstep(.7,1.,r))*(1.-uCut*smoothstep(-.12,.08,vH));}'),\n"
    "    LLENS=lensMat('#ffe2b0',%s,[0,-1,0],-.45,.3,1),LHEAD=lensMat('#fff4dc',%s,[0,0,1],.3,.9,0),LTAIL=lensMat('#ff2a14',1.3,[0,0,-1],.15,.75,0),\n"
    "    /* the light head lamps throw on the road: a soft patch ahead of the car (uv: x across, y away), %s; drawn just in front of the road */\n"
    "    LROAD=lampMat('#fff1d2',1,{},'varying vec2 vUv;void main(){vUv=uv;vec4 mvPosition=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*mvPosition;}',\n"
    "      'varying vec2 vUv;void main(){%s}',{polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-4}),%s\n"
    "    lampSpr=(m,g)=>{const s=new THREE.Sprite(m);if(g){s.geometry=g;s.frustumCulled=false}s.raycast=()=>{};return s};")
# 5 and 6: the street lamps' pool material: the town's pool, softer; it shares the town's island clip (a clone would get frozen copies of the clip planes)
POOL = ("\n    /* the street lamps' pool on the ground: the town's pool, softer (its strength follows the town's pools at dusk and night);"
        " it shares the town's island clip (a clone would get frozen copies of the clip planes) */\n"
        "    LPOOL=Object.assign(poolM.clone(),{clippingPlanes:CLIP}),")


def new_mats(v):
    gl, hd, rd, _ = K[v]
    what, road = ROAD[3] if v == 3 else (ROAD[5][0], ROAD[5][1] % rd)
    return LIGHT % (gl, hd, what, road, '' if v == 3 else POOL)


# the cars' round glows are gone, so is their clipping (the new materials clip themselves); dusk dims the new kinds with the old glows
OLD_CLIP = "headMat.clippingPlanes=tailMat.clippingPlanes=CLIP;"
OLD_DIM = "glowMat.opacity=night?.55:.5;poolM.opacity=night?.38:.26;"


def apply(src, v):
    dim = OLD_DIM + 'LDIM.value=night?1:.6;' + ('' if v == 3 else 'LPOOL.opacity=poolM.opacity*%s;' % K[v][3])
    if 'const LDIM=' in src:
        raise SystemExit('already applied (LDIM found)')
    plain, disc = src.count(OLD_LAMP), src.count(OLD_LAMP_DISC)
    if plain + disc != 1:
        raise SystemExit('street lamp head: need exactly one of the two forms (lampglow: %d, lampglow + lampdisc: %d)' % (plain, disc))
    edits = [('street lamp head', OLD_LAMP if plain else OLD_LAMP_DISC, NEW_LAMP[v]), ('car lamps', OLD_CAR, NEW_CAR[v]), ('lamp light materials', OLD_MATS, new_mats(v)),
             ('car glow clipping', OLD_CLIP, ''), ('dusk dimming', OLD_DIM, dim)]
    for name, old, new in edits:
        if src.count(old) != 1:
            raise SystemExit('anchor not found exactly once: %s (count %d)' % (name, src.count(old)))
        src = src.replace(old, new)
    for gone in ('headMat', 'tailMat'):
        if gone in src:
            raise SystemExit('%s still used after the edit' % gone)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(K))
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in sorted(K):
            apply(src, v)
        print('ok: variants', ', '.join(map(str, sorted(K))), 'apply to', a.src)
        return
    if a.variant is None:
        sys.exit('--variant is required')
    if not a.o:
        sys.exit('-o OUT is required (the main app is never written)')
    app = os.path.realpath(APP_DIR)
    if os.path.commonpath([os.path.realpath(a.o), app]) == app:
        sys.exit('refusing to write inside ' + APP_DIR)
    open(a.o, 'w', encoding='utf-8').write(apply(src, a.variant))
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()

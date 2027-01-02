#!/usr/bin/env python3
"""Street lamp at dusk and night: the light comes out of the underside of the lamp head, so the head's top must stay dark.

Before: the glow sprite was centred on a bulb that sat beside the head (the bulb's spot was a fixed offset that did not match the
lamp model), so the camera-facing halo was drawn over the head's top and sides, and the bulb hung in the air off the head's tip.

Variants:
  1  the bulb, the halo and the pool on the ground move under the model's lens; the bulb is a small sphere half inside the lens;
     the halo works like the stadium's floodlights: a round glow at the lens, moved toward the eye when the lens (facing down)
     faces the eye, so it is drawn in front of the head from below and beside; from above it stays at the lens and the head hides it.
  2  as 1, but no bulb: a thin bright lens plate just under the model's lens (a shade with a lit underside); the halo as in 1.
  In 1 and 2 the cars' head and tail lamp glows sit on the models' own lenses (they sat outside the body), work the same way
  (each glow also fades as its lamp turns away), and glow weaker at dusk than at night.

  3  directional light instead of round halos (a lamp throws its light one way). Street lamp: the lens plate of 2, a small glare at the
     lens that shows from below and beside and fades out as the eye rises above the lens's plane (nothing of it above that plane, so the
     head stays dark), and the pool on the ground under the lens. Car: a small glare on each head lamp lens, strong only while the lamp
     faces the eye, a small red glow on each tail lamp seen from behind only, and a soft patch of light on the road ahead of the car.
  4  as 3, plus the light in the air: a faint soft cone under each street lamp and a faint beam out of each head lamp.
  5  as 3, reworked and a little softer. Street lamp: the glare a little weaker, and the pool on the ground much smaller, round the foot of
     the post and on the pavement, not across the road. Car: the head lamp glare a little weaker, and the light on the road like a real low beam:
     one patch, wide and short, brightest at the bumper, fading to a soft, slightly uneven far edge a short way ahead (no edge of the shape shows).
     The tail lamps as in 3.
  6  as 5, clearly softer.
  3 to 6 draw every kind of light with one shader material shared by all lamps (weaker at dusk than at night).

Applies to main as it is now (it already holds fix_duskglow.py --variant 1, /home/user/proposals/dusklights); it replaces
fix_lampglow.py and fix_carlamp.py (same lines), so do not apply those two. Works with fix_cartapglow.py (the same lens lookup).

Usage:
  fix_lamptop.py --variant 1|2|3|4|5|6 --src IN -o OUT
  fix_lamptop.py --check --src IN        (verifies that every variant applies; writes nothing)
"""
import argparse, os, sys

APP_DIR = '/home/user/name-town'

OLD_LAMP = ("hs=fitS('lamp',0,.62);inst('lamp',lx,ty,lz,3*Math.PI/4,hs);const hx=lx+.12,hz=lz+.12,hy=ty+.58;\n"
            "        if(lit){put(TR(SPH(.035,16,10),hx,hy-.02,hz),winLit,Object.assign({},emis,{flatShading:false}));glow(hx,hy-.02,hz,.7);pool(hx,ty,hz,1.5)}}")

# the lens's underside, found from the model (its one emissive part), in world space; the bulb or lens plate, the halo and the pool are placed by it
LENS_AT = ("const lb=MODELS.lamp.parts.find(p=>p.m.emissive.getHex()).g.boundingBox,"
           "L=lb.getCenter(new THREE.Vector3()).setY(lb.min.y).multiplyScalar(hs).applyAxisAngle(new THREE.Vector3(0,1,0),rl).add(new THREE.Vector3(lx,ty,lz));\n          ")
LAMP_IN = "hs=fitS('lamp',0,.62),rl=3*Math.PI/4;inst('lamp',lx,ty,lz,rl,hs);\n        if(lit){"
LENS = (LAMP_IN + "/* the light leaves through the lens under the head: the bulb, the halo and the pool sit under the model's own lens (its emissive part), "
        "and the halo is drawn in front of the head only while the lens faces the eye, so from above the head's top stays dark */" + LENS_AT)
# the halo as at the stadium's floodlights: a round glow at the lens, moved toward the eye just before it is drawn by an amount that grows
# as the lens turns to the eye (the lens faces straight down); seen from above it stays at the lens, behind the head, which hides it there
TAIL = ("{const sp=glow(L.x,L.y,L.z,.45),E=new THREE.Vector3();sp.onBeforeRender=(r,s,cam)=>{sp.parent.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(L).normalize();"
        "sp.position.copy(L).addScaledVector(E,.06*THREE.MathUtils.smoothstep(-E.y,-.15,.2));sp.updateMatrixWorld()}}pool(L.x,ty,L.z,1.5)}}")
# a lit lens plate 2.5 mm proud of the lens's underside, 3 mm inside its edges, its top inside the lens (no shared faces)
PLATE = ("/* a shade: the lit face is the underside, a bright plate just under the lens */"
         "put(TR(new THREE.BoxGeometry((lb.max.x-lb.min.x)*hs-.006,.0035,(lb.max.z-lb.min.z)*hs-.006),L.x,L.y-.00075,L.z,rl),winLit,lampE);")
# 3 and 4: the light thrown down (see LIGHT below for the kinds)
DOWN = {
    3: (LAMP_IN + "/* [lamp light] the lamp shines down through the lens under its head (the model's emissive part): a lit plate just under the lens, a glare at the lens "
        "that shows from below and beside and has nothing above the lens's plane (the head's top and sides stay dark), and the pool on the ground under the lens */"
        + LENS_AT + PLATE + "{const g=lampSpr(LLENS);g.scale.setScalar(.14);g.position.copy(L);world.add(g)}pool(L.x,ty,L.z,1.5)}}"),
    4: (LAMP_IN + "/* [lamp light] the lamp shines down through the lens under its head (the model's emissive part): a lit plate just under the lens, a glare at the lens "
        "that shows from below and beside and has nothing above the lens's plane (the head's top and sides stay dark), a faint cone of light from the lens down to the ground, "
        "and the pool on the ground under the lens */"
        + LENS_AT + PLATE + "{const g=lampSpr(LLENS);g.scale.setScalar(.14);g.position.copy(L);world.add(g)}"
        "{const c=lampSpr(LCONE,LCG);c.position.set(L.x,ty,L.z);c.scale.y=L.y-ty;world.add(c)}pool(L.x,ty,L.z,1.5)}}"),
}

# 5 and 6: as 3, but the pool is a long, narrow patch lying on the pavement round the post's foot (off the road), drawn with the street lamps' own pool
# material (LPOOL, softer than the town's other pools)
assert DOWN[3].count("and the pool on the ground under the lens */") == 1 and DOWN[3].count("pool(L.x,ty,L.z,1.5)}}") == 1
LAMP_SOFT = DOWN[3].replace("and the pool on the ground under the lens */", "and a small pool of light lying on the pavement the post stands on (.13 wide, .035 high, along the street), so it never spreads across the road */").replace(
    "pool(L.x,ty,L.z,1.5)}}", "{const al=c.dir!=='j',m=new THREE.Mesh(poolG,LPOOL);m.position.set(al?lx:lx-.035,ty+.037,al?lz-.035:lz);m.scale.set(al?.8:.13,1,al?.13:.8);m.renderOrder=2;world.add(m)}}}")

NEW = {
    # a small bulb, its upper half inside the lens (narrower than the lens, so it never shows through the head's sides)
    1: LENS + "put(TR(SPH(.012,16,10),L.x,L.y,L.z),winLit,Object.assign({},lampE,{flatShading:false}));" + TAIL,
    2: LENS + PLATE + TAIL,
    3: DOWN[3],
    4: DOWN[4],
    5: LAMP_SOFT,
    6: LAMP_SOFT,
}


# the cars' lamps: the glows sat at fixed spots outside the body (the head lamps' beside and ahead of the car, low)
OLD_CAR = ("if(lit){[-.09,.09].forEach(o=>{const sp=new THREE.Sprite(headMat);sp.scale.setScalar(.28/sc);sp.position.set(o/sc,.07/sc,.2/sc);car.add(sp)});"
           "[-.05,.05].forEach(o=>{const sp=new THREE.Sprite(tailMat);sp.userData.tail=1;sp.scale.setScalar(.07/sc);sp.position.set(o/sc,.06/sc,-.19/sc);car.add(sp)})}")
# the box of one side (s: -1 or 1) of a lens part, in the model's frame
SIDE = ("side=(g,s)=>{const b=new THREE.Box3(),a=g.attributes.position,v=new THREE.Vector3();"
        "for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i);if(v.x*s>0)b.expandByPoint(v)}return b}")
# 1 and 2: each glow sits on its own lens of the car's model, sized by the lens, and works like the street lamp's halo
CAR_12 = ("if(lit){/* each lamp's glow sits on the face of the model's own lens (head lamps: the pale emissive part, facing forward; tail lamps: the part named tail, facing back), "
          "sized by the lens; as at the stadium's floodlights it is moved toward the eye just before it is drawn, by as much as the lamp faces the eye, so a lamp facing away keeps "
          "its glow at the lens, hidden by the body, and each glow fades as its lamp turns away (seen edge-on a lamp shows little light); at dusk (the sky still light) "
          "the lamps glow weaker than at night */const E=new THREE.Vector3()," + SIDE + ";\n"
          "          MODELS[km].parts.forEach(pt=>{const nz=pt.m.name==='tail'?-1:pt.m.emissive.getHex()===0xfff3c4?1:0;if(nz)[-1,1].forEach(s=>{const b=side(pt.g,s),"
          "P=b.getCenter(new THREE.Vector3()).setZ(nz>0?b.max.z:b.min.z),m=(nz>0?headMat:tailMat).clone(),sp=new THREE.Sprite(m);m.clippingPlanes=CLIP;if(nz<0)sp.userData.tail=1;"
          "sp.scale.setScalar((b.max.x-b.min.x)*(nz>0?4:2.2));sp.position.copy(P);car.add(sp);"
          "sp.onBeforeRender=(r,s2,cam)=>{car.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(P).normalize();"
          "const f=E.z*nz;m.opacity=(night?1:.6)*THREE.MathUtils.smoothstep(f,-.2,.4);sp.position.copy(P).addScaledVector(E,.25*THREE.MathUtils.smoothstep(f,-.15,.2));sp.updateMatrixWorld()}})})}")
# 3 and 4: a glare on each lens, the patch the head lamps throw on the road (a trapezoid from the lamps' front, .45 long, widening to twice its width, 6 mm above the
# road), and in 4 a beam out of each head lamp (from the lens, .32 long, dipping so its middle ends at 40% of the lamp's height, the road's own fade takes its lower edge)
CAR_LAMPS = ("if(lit){/* [lamp light] each lamp's light comes from the model's own lens (head lamps: the pale emissive part, facing forward; tail lamps: the part named tail, "
             "facing back), one per side: a glare on the lens's face, sized by the lens, that shows only while the lamp faces the eye (a tail lamp's, red, only from behind), "
             "and ahead of the head lamps the soft patch of light they throw on the road%s */const " + SIDE + ",H=[];\n"
             "          MODELS[km].parts.forEach(pt=>{const nz=pt.m.name==='tail'?-1:pt.m.emissive.getHex()===0xfff3c4?1:0;if(nz)[-1,1].forEach(s=>{const b=side(pt.g,s),"
             "P=b.getCenter(new THREE.Vector3()).setZ(nz>0?b.max.z:b.min.z),w=b.max.x-b.min.x,sp=lampSpr(nz>0?LHEAD:LTAIL);sp.scale.setScalar(w*(nz>0?3.5:2.2));sp.position.copy(P);"
             "if(nz<0)sp.userData.tail=1;else H.push([P,w]);car.add(sp)})});\n"
             "          if(H.length){const x0=Math.min(...H.map(([P,w])=>P.x-w)),x1=Math.max(...H.map(([P,w])=>P.x+w)),z0=Math.max(...H.map(([P])=>P.z)),l=.45/sc,y=.006/sc,d=(x1-x0)/2,"
             "g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([x0,y,z0,x1,y,z0,x1+d,y,z0+l,x0-d,y,z0+l],3));"
             "g.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setIndex([0,1,2,0,2,3]);car.add(lampSpr(LROAD,g))%s}}")
# 5 and 6: the low beam's patch is shorter (.3) and wider (a lens's width more each side, out to twice that at its far end); its own sideways fade
# leaves its outer part dark, so its sides never show
CAR_LOW = CAR_LAMPS % ('', '')
for a, b in (('l=.45/sc', 'l=.3/sc'), ('d=(x1-x0)/2', 'd=(x1-x0)*.5'), ('H.map(([P,w])=>P.x-w)', 'H.map(([P,w])=>P.x-2*w)'), ('H.map(([P,w])=>P.x+w)', 'H.map(([P,w])=>P.x+2*w)')):
    assert CAR_LOW.count(a) == 1
    CAR_LOW = CAR_LOW.replace(a, b)
NEW_CAR = {
    1: CAR_12,
    2: CAR_12,
    3: CAR_LAMPS % ('', ''),
    5: CAR_LOW,
    6: CAR_LOW,
    4: CAR_LAMPS % (' and their faint beams in the air',
                    ";const lb=.32/sc;car.add(lampSpr(LBEAM,BGU.mergeGeometries(H.map(([P,w])=>{const t=Math.atan(.6*P.y/lb);"
                    "return new THREE.CylinderGeometry(w*.45,.05/sc,lb,16,1,true).translate(0,-lb/2,0).rotateX(t-Math.PI/2).translate(P.x,P.y,P.z)}))))"),
}

# 3 and 4: the kinds of directional light, in place of the cars' two round glow materials
OLD_MATS = "const headMat=glowMat.clone(),tailMat=glowMat.clone();tailMat.color.set('#ff2a14');"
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
    "    LLENS=lensMat('#ffe2b0',1.5,[0,-1,0],-.45,.3,1),LHEAD=lensMat('#fff4dc',1.6,[0,0,1],.3,.9,0),LTAIL=lensMat('#ff2a14',1.3,[0,0,-1],.15,.75,0),\n"
    "    /* the light head lamps throw on the road: a soft patch ahead of the car (uv: x across, y away), two lobes from the lamps that widen and merge as they reach out, "
    "fading with distance; drawn just in front of the road */\n"
    "    LROAD=lampMat('#fff1d2',1,{},'varying vec2 vUv;void main(){vUv=uv;vec4 mvPosition=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*mvPosition;}',\n"
    "      'varying vec2 vUv;void main(){float x=vUv.x*2.-1.,y=vUv.y,w=.3+.35*y,p=(x-.5*(1.-y))/w,q=(x+.5*(1.-y))/w,"
    "a=.32*(exp(-p*p)+exp(-q*q))*smoothstep(0.,.15,y)*pow(1.-y,1.3)*(1.-smoothstep(.8,1.,abs(x)));}',{polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-4}),%s\n"
    "    lampSpr=(m,g)=>{const s=new THREE.Sprite(m);if(g){s.geometry=g;s.frustumCulled=false}s.raycast=()=>{};return s};")
CONE = (
    "\n    /* light in hazy air: faint, strongest where its surface faces the eye and nothing at its outline, coming up just past the lens (uv.y 1 there), fading out along "
    "its length and just above its frame's floor (the ground under a street lamp, the road under a car) */\n"
    "    coneMat=(col,k)=>lampMat(col,k,{},'varying vec3 vN,vV;varying float vT,vH;void main(){vec4 mvPosition=modelViewMatrix*vec4(position,1.);vN=normalMatrix*normal;"
    "vV=-mvPosition.xyz;vT=1.-uv.y;vH=position.y*length(modelMatrix[1].xyz);gl_Position=projectionMatrix*mvPosition;}',\n"
    "      'varying vec3 vN,vV;varying float vT,vH;void main(){float f=abs(dot(normalize(vN),normalize(vV))),a=f*f*f*smoothstep(0.,.12,vT)*pow(1.-vT,1.5)*smoothstep(0.,.04,vH);}'),\n"
    "    LCONE=coneMat('#ffd9a0',.15),LBEAM=coneMat('#fff1d2',.14),\n"
    "    /* a street lamp's cone, standing on the ground, as tall as one (scaled to the lens's height), the lens's width at its top */\n"
    "    LCG=new THREE.CylinderGeometry(.025,.3,1,24,1,true).translate(0,.5,0),")
NEW_MATS = {3: LIGHT % '', 4: LIGHT % CONE}
# 5 and 6: softer street lamp glare and pool, head lamp glare and road patch: (lamp glare, head lamp glare, road patch, pool against the town's pools)
SOFT = {5: ('1.1', '1.15', '.24', '.9'), 6: ('.8', '.85', '.15', '.65')}
# 5 and 6: the road patch as a low beam: one patch across (the two lamps' light merged, a little stronger in front of each lamp), brightest at the
# bumper and fading out before a far edge that wavers gently across, so neither the shape's sides nor its far end ever show
ROAD_OLD = ("float x=vUv.x*2.-1.,y=vUv.y,w=.3+.35*y,p=(x-.5*(1.-y))/w,q=(x+.5*(1.-y))/w,"
            "a=.32*(exp(-p*p)+exp(-q*q))*smoothstep(0.,.15,y)*pow(1.-y,1.3)*(1.-smoothstep(.8,1.,abs(x)));")
ROAD_LOW = ("float x=vUv.x*2.-1.,y=vUv.y,e=.8+.06*sin(x*5.7+1.3)+.04*sin(x*12.1+.4),w=.52+.2*y,"
            "a=%s*exp(-x*x/(w*w))*(1.+.18*cos(x*6.3)*(1.-y))*smoothstep(0.,.05,y)*(1.-smoothstep(.1,e,y))*(1.-smoothstep(.55,1.,abs(x)));")
POOL = ("\n    /* the street lamps' pool on the ground: the town's pool, softer (its strength follows the town's pools at dusk and night);"
        " it shares the town's island clip (a clone would get frozen copies of the clip planes) */\n"
        "    LPOOL=Object.assign(poolM.clone(),{clippingPlanes:CLIP}),")
for v, (gl, hd, rd, _) in SOFT.items():
    m = LIGHT % POOL
    for a, b in (("LLENS=lensMat('#ffe2b0',1.5,", "LLENS=lensMat('#ffe2b0',%s," % gl), ("LHEAD=lensMat('#fff4dc',1.6,", "LHEAD=lensMat('#fff4dc',%s," % hd),
                 (ROAD_OLD, ROAD_LOW % rd), ("two lobes from the lamps that widen and merge as they reach out, fading with distance",
                                             "a low beam: one wide, short patch, brightest at the bumper, fading out before a gently wavering far edge")):
        assert m.count(a) == 1
        m = m.replace(a, b)
    NEW_MATS[v] = m
# 3 and 4: the cars' round glow materials are gone, so is their clipping (the new materials clip themselves); dusk dims the new kinds with the old glows
OLD_CLIP = "headMat.clippingPlanes=tailMat.clippingPlanes=CLIP;"
OLD_DIM = "glowMat.opacity=night?.55:.5;poolM.opacity=night?.38:.26;"
NEW_DIM = OLD_DIM + "LDIM.value=night?1:.6;"


def apply(src, v):
    edits = [('street lamp head', OLD_LAMP, NEW[v]), ('car lamps', OLD_CAR, NEW_CAR[v])]
    if v >= 3:
        dim = NEW_DIM + ('LPOOL.opacity=poolM.opacity*%s;' % SOFT[v][3] if v in SOFT else '')
        edits += [('lamp light materials', OLD_MATS, NEW_MATS[v]), ('car glow clipping', OLD_CLIP, ''), ('dusk dimming', OLD_DIM, dim)]
    for name, old, new in edits:
        if src.count(old) != 1:
            raise SystemExit('anchor not found exactly once: %s (count %d)' % (name, src.count(old)))
        src = src.replace(old, new)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(NEW))
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in sorted(NEW):
            apply(src, v)
        print('ok: variants', ', '.join(map(str, sorted(NEW))), 'apply to', a.src)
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

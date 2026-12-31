#!/usr/bin/env python3
"""[tunnelfade] a road tunnel turned dark in one step at its mouth (user, 12/31: "can't it get dark little by little?").
How the dark is made: the bore's lining is unlit with baked vertex colours (concrete at the mouth, near black at the back), and the road inside is
the ordinary lit street with one see-through "film" lying on it whose darkness (alpha) is baked per vertex. Two things made the step:
 (a) the film's alpha was (depth)^0.7, a curve that is steepest right at the mouth, while the day lining stayed at full brightness for the first
     12 % of the bore, so the road dropped at once and the walls only later;
 (b) the road inside is lit by the sun like any street, so the hill and the headwall cast their real shadow on it: a hard line (about a quarter
     darker) that lies just inside the mouth whenever the sun stands in front of the portal.
--variant 1 (default) mends (a): one ramp (a smoothstep: no slope at the mouth, none at the dark end, over the whole bore) drives both the film's
  alpha and the lining's colour, day and night; the film has 16 strips instead of 8. Same meshes, materials and end values; the street under the
  film is untouched. The sun's shadow line (b) stays.
--variant 2 mends (a) and (b): the road on a bored tunnel's floor becomes one mesh of its own per mouth (the floor in the hill, as before, and a
  1 mm skin over the street from the hill's face out to the headwall's front, sloping into the street at its end) in the street's own material (asphalt, winter road, cobbles), whose
  shadow lookup is moved to the line just outside the mouth: the floor takes the sun or shade the street has there, so no shadow line crosses the
  mouth and the film alone darkens it. One draw call more per mouth, no light, no pass, nothing per frame.
No random draw is touched by either.
usage: fix_tunnelfade.py (--check | -o OUT) --src IN [--variant 1|2]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, default=1, choices=[1, 2])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("const colF=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=tLerp(night?nf:front,back,THREE.MathUtils.smoothstep(t,night?0:.12,1.02)**(night?.9:1.15));",
      "/* [tunnelfade] one ramp for the lining and the road's film, 0 at the headwall's front to 1 at the bore's end, with no slope at either end, so nothing steps at the mouth */"
      "const ramp=o=>THREE.MathUtils.smoothstep((D-o)/(D-oB),0,1);\n"
      "      const colF=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=tLerp(night?nf:front,back,ramp(o)**(night?.9:1));"),
     ("emit('film',film(r-.01,oB,D,rail?.066:.0065,o=>Math.min(.92,Math.max(0,(D-o)/(D-oB))**.7*.95),night?[.12,.06,.02]:[.02,.02,.025]));",
      "emit('film',film(r-.01,oB,D,rail?.066:.0065,o=>.92*ramp(o),night?[.12,.06,.02]:[.02,.02,.025],16));")]
if a.variant == 2:
    R += [("/* the darkening every vehicle's materials get near a portal: per fragment, by its depth into the bore (uniforms per vehicle) */",
           "/* [tunnelfade] the material of the road on a bore's floor: the street's own (cobbled where the street is), but its sun and shade are looked up on the line just outside the mouth"
           " (aTM: from each vertex out to that line), so the hill's and the headwall's shadow draws no line across the mouth or inside it; the film alone darkens the floor. Its normals are its geometry's own (not the screen's flat ones), so the skin's slope can carry the street's */\n"
           "    const tunFM=cob=>({name:cob?'tunFc':'tunF',flatShading:false,onBeforeCompile:sh=>{if(cob)cobSh(sh);sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute vec3 aTM;')"
           ".replace('#include <shadowmap_vertex>','#ifdef USE_SHADOWMAP\\nworldPosition.xyz+=mat3(modelMatrix)*aTM;\\n#endif\\n#include <shadowmap_vertex>')},customProgramCacheKey:()=>cob?'tunFc':'tunF'});\n"
           "    /* the darkening every vehicle's materials get near a portal: per fragment, by its depth into the bore (uniforms per vehicle) */"),
          ("const TRR=.35;", "const TRR=.35;/* [tunnelfade] the headwall's front, out from the hill's face */const TUD=.14;"),
          ("crown=hs+r,D=.14,oB=bore?-bore.L:", "crown=hs+r,D=TUD,oB=bore?-bore.L:"),
          ("      const holed=(q,o0,o1)=>{const r=(q.rail?.215:TRR)+.004,",
           "      /* [tunnelfade] the road on the floor, one mesh per mouth: the floor in the hill from o0 to the face, and a skin 1 mm proud of the street from the face to just past the headwall's front"
           " (inside the arch trim; under the lamps' pool of light at 2 mm, the cars' blob shadow at 3 mm and the film at 6.5 mm), which then slopes down into the street (meeting its top 3 mm in front of the headwall), so it ends in no step */\n"
           "      const floor=(s,o0)=>{const g=BGU.mergeGeometries([bx(-TRR-.004,TRR+.004,-.013,0,o0,0).toNonIndexed(),extU([[0,-.002],[TUD+.02,-.002],[TUD-.005,.001],[0,.001]],.002-TRR,TRR-.002)],false),P=g.attributes.position,Nn=g.attributes.normal,A=new Float32Array(P.count*3);\n"
           "        /* the slope keeps the street's own normal, and the shift runs out to nothing along it (0 where it meets the street's top), so the two are lit alike there: no line */\n"
           "        for(let i=0;i<P.count;i++){const k=P.getZ(i)>TUD?-.09:TUD+.04-P.getZ(i);A[i*3]=-s.a*k;A[i*3+2]=-s.b*k;if(Nn.getY(i)>.5)Nn.setXYZ(i,0,1,0)}g.setAttribute('aTM',new THREE.BufferAttribute(A,3));g.deleteAttribute('uv');\n"
           "        const m=new THREE.Mesh(fr(s)(g),mat(capC(s.c),tunFM(cobAt(s.c))));m.receiveShadow=true;m.userData.rvStill=1;world.add(m)};\n"
           "      const holed=(q,o0,o1)=>{const r=(q.rail?.215:TRR)+.004,"),
          ("if(!q.rail)put(fr(q)(bx(-r,r,-.013,0,o0,o1)),capC(q.c),cobAt(q.c)?COBR:{}/* [cobbletunnel] a cobbled street stays cobbled inside the bore */);else{",
           "if(!q.rail)(R.thru?R.S:[q]).forEach(s=>floor(s,R.thru?-.5:o0))/* [cobbletunnel] a cobbled street stays cobbled inside the bore; [tunnelfade] through a hill each mouth lays its half */;else{")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

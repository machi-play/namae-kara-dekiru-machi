#!/usr/bin/env python3
"""[tunnelfade] a road tunnel turned dark at once behind its arch (user, 12/31: "can't it get dark little by little?", then "it still feels like
it gets dark suddenly; you may build more than one cell's worth").
How the dark is made: the bore's lining is unlit with baked vertex colours, and the road inside is the ordinary lit street with one see-through
"film" lying on it whose darkness (alpha) is baked per vertex; cars darken themselves per fragment by their depth (tDark). What made it sudden:
 (a) the film's alpha was (depth)^0.7, steepest right at the mouth; the lining went to near black ('#121115') within a dead end's .62, and the
     end wall just behind the arch was black;
 (b) the road inside is lit by the sun like any street, so the hill and the headwall cast a hard shadow line just inside the mouth.
Both variants:
 - a dead-end road bore is deeper: .95 (was .62), and 1.5, on into the hill cell behind, where that cell is plain hill at least as high (no
   water, street, rail, pond, stair notch, landmark, tunnel of its own, mountain field; not in the cobbled town, whose paving map knows one
   cell); the cell behind is carved like the first. Railway bores and through bores keep their length.
 - one ramp from the headwall's front (no slope at the mouth) to .2 before a dead end's wall drives the film's alpha, the lining's colour (by
   day mixed in display space, so walls and road dim at the same rate) and the cars' darkening (same curve, same ends).
 - --curve picks how fast and how deep it gets dark (user: the gentle one is too gentle, the old one too sudden):
     a gentle: depth^1.5; full dark only at 1.5 deep, 80 % at .95 (a short bore ends at about 30 % of the daylit lining), 60 % through a hill;
     b quicker: an S-curve (flat at the mouth, steep in the middle); 97 % dark at .95 (the end about 15 %), 70 % through a hill;
     c quicker still: a steeper S-curve to a darker grey-brown ('#201e1c', about 9 %), full dark in every dead end, 80 % through a hill;
       its film is darker too, so the road at the back is no lighter than the walls;
     d steeper again: flat for the first .05, then a quick fall to '#1a1817' (about 5 %), 85 % through a hill.
 - --depth 2: where the deep bore fits (the same test as for 1.5) it runs 1.9 deep, nearly to the far side of the second cell. The ramp
   still ends at 1.3 deep, so the mouth darkens at the pace of the 1.5 bore and the rest is plain dark.
   Railway bores and unbored portals always get the full dark.
 - by day the darkest lining is a deep grey-brown ('#2b2724'; c: '#201e1c'), and the end wall's middle is a shade under its rim. Night colours
   are unchanged.
 - cars: the same ramp, as deep a dark as the lining's; over the last stretch of a dead end a car takes on the end wall's colour, so it is
   swallowed by the end and not switched off in front of a wall that is no longer black. Their run in and back out is longer by the added depth.
--variant 2 (default, the one to use): also mends (b): the road on a bored tunnel's floor is one mesh of its own per mouth (the floor in the
   hill, and a 1 mm skin over the street under the arch that slopes into the street's top just in front of the headwall) in the street's own
   material, whose shadow lookup is moved to the line just outside the mouth and runs out to no shift where the skin meets the street; the
   skin's slope carries the street's normal. So no shadow line crosses the mouth and the skin's edge is lit exactly as the street beside it.
   One draw call more per mouth.
--variant 1: without that floor; the sun's shadow line (b) stays.
No random draw of the town's generation is touched.
usage: fix_tunnelfade.py (--check | -o OUT) --src IN [--variant 1|2] [--curve a|b|c|d] [--depth 1.5|2]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, default=2, choices=[1, 2])
ap.add_argument('--curve', default='a', choices=['a', 'b', 'c', 'd'])
ap.add_argument('--depth', default='1.5', choices=['1.5', '2'])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
V2 = a.variant == 2
# per curve: the ramp's shape 1-(1-s^P)^Q, its full dark kM (by the bore's length; oB is minus the length) and through a hill, the day's darkest lining, the cars' depth of dark, the film's full alpha and its day colour
P, Q, KM, KT, BACK, CD, FA, FC = {'a': ('1.5', '1.', 'Math.min(1,.45-.37*oB)', '.6', '#2b2724', '.82', '.92', '[.02,.02,.025]'),
                          'b': ('1.5', '1.3', 'Math.min(1,.875-.1*oB)', '.7', '#2b2724', '.82', '.92', '[.02,.02,.025]'),
                          'c': ('1.8', '2.2', '1', '.8', '#201e1c', '.9', '.95', '[.01,.01,.012]'),
                                  'd': ('2.6', '6.5', '1', '.85', '#1a1817', '.93', '.95', '[.006,.006,.007]')}[a.curve]
# the deep dead end's length: 1.5, or with --depth 2 nearly the whole second cell (1.9: .1 of the hill is left behind the end wall)
DEEP = '1.9' if a.depth == '2' else '1.5'
R = [("const front=tCol('#a9a398'),back=tCol('#121115'),",
      "const front=tCol('#a9a398'),back=tCol(night?'#121115':'" + BACK + "')/* [tunnelfade] by day the dark end is a deep grey-brown, not black */,"),
     ("const colF=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=tLerp(night?nf:front,back,THREE.MathUtils.smoothstep(t,night?0:.12,1.02)**(night?.9:1.15));",
      "/* [tunnelfade] one ramp for the lining, the road's film and the cars (tDark has the same curve): 0 at the headwall's front, rising without a step (1-(1-s^P)^Q over its length s) to its full dark kM at .2 before a dead end's wall, at 1.3 deep at the latest (a longer bore is plain dark from there)"
      " (where the cars vanish); through a hill to the middle; a railway bore to its end. kM: a bored road tunnel's full dark, by its length, and less through a hill."
      " By day the lining's colour is mixed in display space, so it dims at the film's rate */\n"
      "      const oK=rail||thru?oB:Math.min(D-.08,Math.max(oB+.2,-1.3)),kM=!bore||rail?1:thru?" + KT + ":" + KM + ",ramp=o=>kM*(1-(1-Math.min(1,Math.max(0,(D-o)/(D-oK)))**" + P + ")**" + Q + "),"
      "sL=(p,q,k)=>{const A=p.getRGB({},THREE.SRGBColorSpace),B=q.getRGB({},THREE.SRGBColorSpace);return new THREE.Color().setRGB(A.r+(B.r-A.r)*k,A.g+(B.g-A.g)*k,A.b+(B.b-A.b)*k,THREE.SRGBColorSpace)};\n"
      "      const colF=(o,u,y)=>{const t=(oF-o)/(oF-oB),base=night?tLerp(nf,back,ramp(o)**.9):sL(front,back,ramp(o));"),
     ("colF(oB,0,hs),tCol(night?'#050407':'#070609')));", "colF(oB,0,hs),night?tCol('#050407'):colF(oB,0,hs).multiplyScalar(.6)/* [tunnelfade] by day the end wall's middle is a shade under its rim, not black */));"),
     ("emit('film',film(r-.01,oB,D,rail?.066:.0065,o=>Math.min(.92,Math.max(0,(D-o)/(D-oB))**.7*.95),night?[.12,.06,.02]:[.02,.02,.025]));",
      "emit('film',film(r-.01,oB,D,rail?.066:.0065,o=>" + FA + "*ramp(o),night?[.12,.06,.02]:" + FC + ",24));"),
     ("`{float dd=dot(vTW-uTO,uTD),k=uTn*smoothstep(-uTa,-uTb,dd);outgoingLight*=mix(vec3(1.),vec3(1.,.78,.5),min(1.,k*1.4)*.55)*(1.-.94*k);}\\n#include <opaque_fragment>`",
      "/* [tunnelfade] the bore's own ramp (tunBuild's) and as deep a dark as the lining's and the road's; over the last stretch of a dead-end bore the car takes on the end wall's colour (uTc), so it is swallowed by the end, not switched off in front of it */"
      "`{float dd=dot(vTW-uTO,uTD),k=uTn*(1.-pow(1.-pow(clamp((dd+uTa)/(uTa-uTb),0.,1.)," + P + ")," + Q + "));outgoingLight*=mix(vec3(1.),vec3(1.,.78,.5),min(1.,k*1.4)*.55)*pow(1.-" + CD + "*k,2.2);outgoingLight=mix(outgoingLight,uTc.rgb,uTc.a*smoothstep(-uTb-.45,-uTb-.1,dd));}\\n#include <opaque_fragment>`"),
     ("uniform vec3 uTO,uTD;uniform float uTa,uTb,uTn;varying vec3 vTW;", "uniform vec3 uTO,uTD;uniform vec4 uTc;uniform float uTa,uTb,uTn;varying vec3 vTW;"),
     ("uTn:{value:0}});", "uTn:{value:0},uTc:{value:new THREE.Vector4()}});"),
     ("return {D,oF,oB,lampO,crown,Hw,r,hs}};", "return {D,oF,oB,lampO,crown,Hw,r,hs,oK,kM,endC:colF(oB,0,hs)}};"),
     ("U.uTa.value=best.oF;U.uTb.value=best.thru?best.oB:Math.min(best.oF-.08,best.oB+.3);U.uTn.value=1;",
      "U.uTa.value=best.D;U.uTb.value=best.oK;U.uTn.value=best.kM;U.uTc.value.set(best.endC.r,best.endC.g,best.endC.b,best.thru||best.oB>0?0:.85);/* [tunnelfade] the ramp's own ends and depth, and the end wall's colour in a bored dead end */"),
     ("if(!(lat<.45&&dd>-1.2&&dd<1.4))continue;", "if(!(lat<.45&&dd>-1.2&&dd<Math.max(1.4,.6-p.oB)))continue;"),
     ("      const tunPair=(c,d)=>{",
      "      /* [tunnelfade] how far a car runs from the street's end into a dead end (and back out of it): past the place where it vanishes, .19 before the end wall; 1.1 for a bore of .62 or none */\n"
      "      const tunLen=(c,d)=>{const p=TUNP.find(p=>p.c===c&&p.a===DIR[d][0]&&p.b===DIR[d][1]);return 1.1+Math.max(0,-.62-(p?p.oB:0))};\n"
      "      const tunPair=(c,d)=>{"),
     ("car.seg=line([s2.E[0]-h[0]*1.1,s2.E[1]-h[1]*1.1],s2.E,c,'in');car.next=s2;car.inD=din;",
      "{const Lq=tunLen(c,d);car.seg=line([s2.E[0]-h[0]*Lq,s2.E[1]-h[1]*Lq],s2.E,c,'in')}car.next=s2;car.inD=din;"),
     ("car.seg=line([sg.E[0]-h[0]*1.1,sg.E[1]-h[1]*1.1],sg.E,c,'in');car.next=sg;car.s=0;",
      "{const Lq=tunLen(c,d);car.seg=line([sg.E[0]-h[0]*Lq,sg.E[1]-h[1]*Lq],sg.E,c,'in')}car.next=sg;car.s=0;"),
     ("L=pr?1:1.1;car.seg=line(sg.X,", "L=pr?1:tunLen(sg.c,sg.dout);car.seg=line(sg.X,"),
     ("    const tunBore=n=>{if(n._tb!==undefined)return n._tb;",
      "    /* [tunnelfade] may a dead-end road bore in n (entered along q) run on into the hill cell behind? Only into plain hill at least as high, with nothing cut into it and no other bore coming into it;"
      " not in a mountain's field, nor in the cobbled town (its paving map knows one cell of bore) */\n"
      "    const tunDeep=(n,q)=>{const m=C[n.i+q.a]?.[n.j+q.b];return T.pal.n!=='石畳の旧市街'&&T.ter!=='山あい'&&!!m&&!isW(m)&&m.t!=='road'&&m.t!=='bridge'&&!m.rail&&!m.wet&&!m.o?.ref&&m.o?.k!=='lm'&&!notchOf(m)&&!notchOf(n)&&!TUN.has(m)&&topY(m)>=topY(n)-.001"
      "&&!tunSides(m).length&&[[1,0],[-1,0],[0,1],[0,-1]].every(([a,b])=>{const k=C[m.i-a]?.[m.j-b];return !k||k===n||!tunSides(k).some(s=>C[k.i+s.a]?.[k.j+s.b]===m)})};\n"
      "    const tunBore=n=>{if(n._tb!==undefined)return n._tb;"),
     ("if(ok&&(S.length===1||thru))R={S,thru,L:thru?.5:.62}}", "if(ok&&(S.length===1||thru))R={S,thru,L:thru?.5:S[0].rail?.62:tunDeep(n,S[0])?" + DEEP + ":.95}}"),
     ("const tunCarve=(n,yT,col)=>{const R=tunBore(n);if(!R)return false;const x0=WX(n.i)+.5,z0=WX(n.j)+.5;",
      "const tunCarve=(n,yT,col)=>{let R=tunBore(n),H=n;if(!R){/* [tunnelfade] the cell behind a deep dead end (H: the bore's own cell) holds its far half */"
      "H=[[1,0],[-1,0],[0,1],[0,-1]].map(([a,b])=>C[n.i-a]?.[n.j-b]).find(k=>{const Q=k&&tunBore(k);return Q&&Q.L>1&&C[k.i+Q.S[0].a]?.[k.j+Q.S[0].b]===n});if(!H)return false;R=tunBore(H)}const x0=WX(H.i)+.5,z0=WX(H.j)+.5;"),
     ("const A=R.S[0];if(R.thru){holed(A,-1,0);return true}\n",
      "const A=R.S[0];if(R.thru){holed(A,-1,0);return true}\n"
      "      if(H!==n){holed(A,-R.L,-1);put(fr(A)(bx(-.5,.5,-.3-A.yR,yT-A.yR,-2,-R.L)),col);return true}if(R.L>1){holed(A,-1,0);return true}\n")]
if V2:
    R += [("/* the darkening every vehicle's materials get near a portal: per fragment, by its depth into the bore (uniforms per vehicle) */",
           "/* [tunnelfade] the material of the road on a bore's floor: the street's own (cobbled where the street is), but its sun and shade are looked up on the line just outside the mouth"
           " (aTM: from each vertex out to that line), so the hill's and the headwall's shadow draws no line across the mouth or inside it; the film alone darkens the floor."
           " Its normals are its geometry's own (not the screen's flat ones), so the skin's slope can carry the street's */\n"
           "    const tunFM=cob=>({name:cob?'tunFc':'tunF',flatShading:false,onBeforeCompile:sh=>{if(cob)cobSh(sh);sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nattribute vec3 aTM;')"
           ".replace('#include <shadowmap_vertex>','#ifdef USE_SHADOWMAP\\nworldPosition.xyz+=mat3(modelMatrix)*aTM;\\n#endif\\n#include <shadowmap_vertex>')},customProgramCacheKey:()=>cob?'tunFc':'tunF'});\n"
           "    /* the darkening every vehicle's materials get near a portal: per fragment, by its depth into the bore (uniforms per vehicle) */"),
          ("const TRR=.35;", "const TRR=.35;/* [tunnelfade] the headwall's front, out from the hill's face */const TUD=.14;"),
          ("crown=hs+r,D=.14,oB=bore?-bore.L:", "crown=hs+r,D=TUD,oB=bore?-bore.L:"),
          ("      const holed=(q,o0,o1)=>{const r=(q.rail?.215:TRR)+.004,",
           "      /* [tunnelfade] the road on the floor, one mesh per mouth: the floor in the hill from o0 to the face, and a skin 1 mm proud of the street from the face to just under the headwall's front"
           " (inside the arch trim; under the lamps' pool of light at 2 mm, the cars' blob shadow at 3 mm and the film at 6.5 mm), which then slopes down into the street (meeting its top 3 mm in front of the headwall), so it ends in no step */\n"
           "      const floor=(s,o0)=>{const g=BGU.mergeGeometries([bx(-TRR-.004,TRR+.004,-.013,0,o0,0).toNonIndexed(),extU([[0,-.002],[TUD+.02,-.002],[TUD-.005,.001],[0,.001]],.002-TRR,TRR-.002)],false),P=g.attributes.position,Nn=g.attributes.normal,A=new Float32Array(P.count*3);\n"
           "        /* the slope keeps the street's own normal, and the shift runs out to nothing along it (0 where it meets the street's top), so the two are lit alike there: no line */\n"
           "        for(let i=0;i<P.count;i++){const k=P.getZ(i)>TUD?-.09:TUD+.04-P.getZ(i);A[i*3]=-s.a*k;A[i*3+2]=-s.b*k;if(Nn.getY(i)>.5)Nn.setXYZ(i,0,1,0)}g.setAttribute('aTM',new THREE.BufferAttribute(A,3));g.deleteAttribute('uv');\n"
           "        const m=new THREE.Mesh(fr(s)(g),mat(capC(s.c),tunFM(cobAt(s.c))));m.receiveShadow=true;m.userData.rvStill=1;world.add(m)};\n"
           "      const holed=(q,o0,o1)=>{const r=(q.rail?.215:TRR)+.004,"),
          ("if(!q.rail)put(fr(q)(bx(-r,r,-.013,0,o0,o1)),capC(q.c),cobAt(q.c)?COBR:{}/* [cobbletunnel] a cobbled street stays cobbled inside the bore */);else{",
           "if(!q.rail){/* [cobbletunnel] a cobbled street stays cobbled inside the bore; [tunnelfade] laid once, from the mouth's own cell: through a hill each mouth lays its half */"
           "if(o1===0)(R.thru?R.S:[q]).forEach(s=>floor(s,R.thru?-.5:-R.L))}else{")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

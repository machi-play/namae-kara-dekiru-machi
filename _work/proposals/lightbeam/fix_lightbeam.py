#!/usr/bin/env python3
"""[lightbeam] the lighthouse's two turning night beams could hardly be seen (user, 12/31, with a picture of a bold yellow beam: "two streaks going
round, at night only" - and, of a first try that only strengthened them: "there is no streak at all, is there?"). They were faint (pale, .32),
thin level fans (seen from above, edge-on), and shown only while they pointed out over the sea - away from where one looks at the town from.
The beams become a warm yellow wedge of light, rounder (.6 of the cone's spread in height, was .38), brighter toward its middle (eleven copies of the cone nested
inside it, ever narrower, of the beam's own material and faint each - the user: "it looks like three lines; blur all but the outermost"); additive, so they brighten what lies behind them and hide nothing. The sea-only test
(and its per-frame work) is gone.
  --variant 1  always on at night, all the way round, clear (each layer .075)      --variant 2  the same, bolder (.11)
  --variant 3  on a tap only (the user: "the two streaks only on a tap", then "a little too fast", "two turns is a bit much", and
               "make the light end pointing out to sea, about 1.3 turns?"): at night the lantern glows as before and no beam shows, and
               nothing turns. A tap brings the two beams out (each layer .11): they sweep --turns times round in --dur seconds, easing in and
               out, and come to rest with one beam pointing straight out to sea, square to the shore (the user: "end at right angles to the island");
               the lens flashes as they arrive, and the light fades there quickly (.4 s; the user: "it takes too long to go out after it stops").
               --end view (the user: "can it turn until it faces the way I am looking?"): it comes to rest along the viewer's line of sight instead
               (one beam toward the camera, one away), following the camera if it moves meanwhile; and the glow round the lantern swells each time a beam
               swings past the viewer ("make the light round here grow stronger when one streak points at me") instead of once at the end.
               By night the lens's two quick flashes at the start are left out (the user: "the lantern lights up a little at first - not needed").
               Replaces the tap's old single quick sweep; do not apply smallfix2 --part beam or smallfix3 --part beamgap with it.
usage: fix_lightbeam.py (--check | -o OUT) --src IN [--variant 1|2|3] [--turns N] [--dur SECONDS]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', default='1', choices=['1', '2', '3']); ap.add_argument('--dur', default='4', type=float); ap.add_argument('--turns', default='1.3', type=float); ap.add_argument('--end', default='sea', choices=['sea', 'view'])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
tap = a.variant == '3'
op = {'1': '.075', '2': '.11', '3': '0'}[a.variant]
def cut(t, s, e):
    if t.count(s) != 1 or t.count(e) != 1 or t.index(e) < t.index(s):
        sys.exit('anchor: %s' % s[:50])
    return t[:t.index(s)] + t[t.index(e) + len(e):]
if not tap:
    t = cut(t, "const sea=L.all.filter(c=>c.t==='sea');let sx=0,sz=0;", "sx/=sl;sz/=sl;\n          ")
t = cut(t, "          /* for each heading, is the beam's path clear of land?", "vis[b]=v}\n")
R = [("new THREE.MeshBasicMaterial({color:'#fff3b0',alphaMap:am,transparent:true,opacity:.3,blending:THREE.AdditiveBlending,", "new THREE.MeshBasicMaterial({color:'#ffd95e'/* [lightbeam] a warm yellow streak */,alphaMap:am,transparent:true,opacity:%s,blending:THREE.AdditiveBlending," % op),
     ("m.geometry.translate(0,-3.5,0);m.geometry.scale(.38,1,1);", "m.geometry.translate(0,-3.5,0);m.geometry.scale(.6,1,1);"),
     ("m.geometry.rotateZ(.012);m.rotation.y=a0;pv.add(m);return m});", "m.geometry.rotateZ(.012);m.rotation.y=a0;%s/* [lightbeam] brighter toward its middle, with no line inside it: copies of it nested inside, each a little narrower and faint, of the beam's own material (two more at full size keep its outer edge clear) */[1,1,.9,.8,.7,.6,.5,.4,.3,.2,.1].forEach(k=>m.add(new THREE.Mesh(m.geometry.clone().scale(1,k,k),m.material)));pv.add(m);return m});" % ("m.visible=false;/* out of sight until a tap (rxLight) */" if tap else "")),
     ("anim.push(t=>{pv.rotation.y=t*.0009;bms.forEach(m=>{const a=pv.rotation.y+m.rotation.y,f=(((a/(Math.PI*2))%1)+1)%1*NB,b0=Math.floor(f)%NB,v=vis[b0]+(vis[(b0+1)%NB]-vis[b0])*(f-Math.floor(f)),c=Math.cos(a)*sx-Math.sin(a)*sz;m.material.opacity=.32*THREE.MathUtils.smoothstep(v,.3,1)*THREE.MathUtils.smoothstep(c,-.2,.3);m.visible=m.material.opacity>.003})})}}",
      "/* [lightbeam] the heading at which the first beam points straight out to sea, square to the island's shore (of the four ways along the grid, the one nearest the mean direction of the sea's cells): where a tap's sweep comes to rest */pv.rotation.y=pv.userData.sea=Math.abs(sx)>Math.abs(sz)?(sx>0?0:Math.PI):(sz>0?-Math.PI/2:Math.PI/2)}}" if tap else "anim.push(t=>{pv.rotation.y=t*.0009;})}}"),
     ("each fades out along its length, and shows only while it sweeps out over the sea (over the town the light is out of sight above the roofs), so it reads as a light for ships */", "each fades out along its length ([lightbeam]: %s) */" % ("they show on a tap only" if tap else "they show all the way round as they turn"))]
if tap:
    if a.end == 'view':
        R.append(("    function rxLight(pv){", "    const rxLV=new THREE.Vector3();\n    function rxLight(pv){"))
    R += [("if(!lz)return null;rxLens(lz);if(pv)rxLight(pv);return {bb:rxBox(lz,.3)}}", "if(!lz)return null;/* [lightbeam] by night the beams' sweep is the whole reaction: the lens's two quick flashes are for the day only */if(pv)rxLight(pv);else rxLens(lz);return {bb:rxBox(lz,.3)}}"),
          ("its lens flashes twice (by day and by night); at night the beam sweeps round as well */", "by day its lens flashes twice; at night the beams sweep round instead */"),
          ("s.renderOrder=4;s.position.copy(pv.position);pv.parent.add(s);return s})()),D=1.7;", "s.renderOrder=4;s.position.copy(pv.position);pv.parent.add(s);return s})()),D=%g;" % a.dur),
          ("rx(pv,'rotation','y',a<D?Math.PI*2*u*u*(3-2*u):0);const fl=Math.exp(-(((a-D)/.2)**2));sp.visible=fl>.01;sp.material.opacity=fl;sp.scale.setScalar(.45+1.2*fl);",
           (("pv.rotation.y=pv.userData.sea-Math.PI*%g*(1-u*u*(3-2*u));const fl=Math.exp(-(((a-D)/.25)**2));" if a.end == 'sea' else "const w=Math.PI*%g*(1-u*u*(3-2*u)),dl=w-Math.PI*Math.round(w/Math.PI),c=pv.parent.worldToLocal(rxLV.copy(camera.position));/* [lightbeam] it comes to rest along the line of sight (one beam toward the viewer, the other away); the glow round the lantern swells each time a beam swings past the viewer */pv.rotation.y=Math.atan2(pv.position.z-c.z,c.x-pv.position.x)-w;const fl=Math.exp(-((dl/.3)**2))*Math.min(1,a/.6)*Math.max(0,Math.min(1,(D+.4-a)/.4));") % (2 * a.turns) + "sp.visible=fl>.01;sp.material.opacity=fl;sp.scale.setScalar(.6+2.2*fl);")),
          ("(pv.userData.lbeam||[]).forEach(m=>rx(m,'material','opacity',.3*Math.sin(Math.PI*Math.min(1,a/(D+.5)))));return a<D+.6},",
           "(pv.userData.lbeam||[]).forEach(m=>{const o=.11*Math.min(1,a/.6)*Math.max(0,Math.min(1,(D+.4-a)/.4));rx(m,'material','opacity',o);m.visible=o>.001});return a<D+.4},"),
          ("end(){rx(pv,'rotation','y',0);sp.visible=false;(pv.userData.lbeam||[]).forEach(m=>rx(m,'material','opacity',0))}})", "end(){sp.visible=false;(pv.userData.lbeam||[]).forEach(m=>{rx(m,'material','opacity',0);m.visible=false})}})"),
          ("/* 灯台: the light sweeps once round, quickly and smoothly, and flashes bright as it comes back */", "/* 灯台: [lightbeam] the two beams come out, sweep round and come to rest pointing out to sea, the lens flashes wide, and the light fades there */")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

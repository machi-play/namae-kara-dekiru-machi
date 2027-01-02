#!/usr/bin/env python3
"""[globelamp] One globe lamp for the whole town (user, 1/1: "every place that uses this lamp gets the other lamp").
The lamp to go: a square base block, a plain round post and a bare faceted globe with no cap. It had two private
builders (both called glamp): the park's three lamps (two on the lawn, one on the paved square) and the library
forecourt's one. They now call the landmarks' shared lamp ([parklamp]: flared cast foot, slim tapered post, two-step
collar, globe, low cap with a knob), which gets a third argument: the height its foot starts at. Each lamp keeps its
place; it starts 3 cm under the surface it stands on, exactly as the shared lamp does on the other landmarks' slabs
(foot at 0, slab top .03), so the same part of the foot shows everywhere. Tops: park .497 (lawn) / .505 (paving),
before .490 / .498; library .502, before .466. Light as before at each place: the globe's emissive material and one
additive glow sprite per lamp, no real light. No random draw is touched. Both private builders and the park's
now-unused lamp colour are removed.
 --hall  the city hall's four lamps too (a small round foot, a slim post, a smooth bare globe r .03, top .43): they
         are built in the other landmark function, so the lamp's body moves out into one function (globeLamp) that
         both call. Same x/z; foot 3 cm under the forecourt's surface (.02); top .475; glow sprite .5 as the shared
         lamp's (was .4). The lamp at x .983 stands on a strip only .036 wide between the car park's kerb (.964) and
         the plot's edge (1.0): it alone gets a slim foot (r .015, top .0135, lip .0155): .968 to .998.
Usage: fix_globelamp.py --src IN [--hall] (--check | -o OUT)"""
import argparse, os, sys
R = [
 # the shared lamp: every height measured from y0
 ("const lamp=(px,pz)=>{/* [parklamp] a globe post lamp (the user's picked drawing): a tall flared cast foot with a lip, a slim tapered round post, a two-step collar, a large globe, a low cap with a knob */const ir='#30373a';"
  "CY(.016,.032,.075,8,ir,px,0,pz);CY(.018,.018,.006,8,ir,px,.075,pz);CY(.009,.013,.297,10,ir,px,.081,pz);CY(.016,.01,.01,10,ir,px,.378,pz);CY(.02,.02,.006,10,ir,px,.388,pz);"
  "add(SPH(.04,16,12),lit?winLit:'#f6f5f0',px,.432,pz,lit?emis:{});CY(.012,.019,.008,10,ir,px,.469,pz);CY(.004,.008,.008,8,ir,px,.477,pz);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,.43,pz);",
  "const lamp=(px,pz,y0=0)=>{/* [parklamp] a globe post lamp (the user's picked drawing): a tall flared cast foot with a lip, a slim tapered round post, a two-step collar, a large globe, a low cap with a knob. [globelamp] y0: where its foot starts, 3 cm under the surface it stands on (0 on a slab whose top is .03) */const ir='#30373a';"
  "CY(.016,.032,.075,8,ir,px,y0,pz);CY(.018,.018,.006,8,ir,px,y0+.075,pz);CY(.009,.013,.297,10,ir,px,y0+.081,pz);CY(.016,.01,.01,10,ir,px,y0+.378,pz);CY(.02,.02,.006,10,ir,px,y0+.388,pz);"
  "add(SPH(.04,16,12),lit?winLit:'#f6f5f0',px,y0+.432,pz,lit?emis:{});CY(.012,.019,.008,10,ir,px,y0+.469,pz);CY(.004,.008,.008,8,ir,px,y0+.477,pz);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,y0+.43,pz);"),
 # the park: its own builder goes, the three lamps stay where they were
 ("        const glamp=(x,z,y0=GL)=>{B(.06,.045,.06,PC.lampC,x,y0-.004,z);add(new THREE.CylinderGeometry(.012,.015,.335,12),PC.lampC,x,y0+.04+.1675,z,{flatShading:false});/* a round post, its top (.375) 19 mm inside the globe */const b=add(new THREE.IcosahedronGeometry(.046,2),lit?winLit:'#fafafa',x,y0+.36+.042,z,lit?Object.assign({flatShading:true},emis):{flatShading:true,emissive:'#ffffff',emissiveIntensity:.4},false);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(x,y0+.4,z);sp.scale.setScalar(.5);g.add(eyeGlow(sp))}};\n"
  "        glamp(-.7,-.06);glamp(-.02,.24,GP);glamp(.74,.14);",
  "        /* [globelamp] the town's shared globe lamp, two on the lawn and one on the paved square */lamp(-.7,-.06,GL-.03);lamp(-.02,.24,GP-.03);lamp(.74,.14,GL-.03);"),
 ("seatB:'#407de4',lampC:'#666b7a',wood:", "seatB:'#407de4',wood:"),
 # the library forecourt (paving top .047)
 ("        const glamp=(x,z)=>{B(.04,.03,.04,'#646a73',x,.045,z,{},false);add(new THREE.CylinderGeometry(.009,.011,.335,12),'#6a7079',x,.073+.1675,z,{flatShading:false});add(new THREE.IcosahedronGeometry(.036,1),lit?winLit:'#ffffff',x,.43,z,lit?Object.assign({flatShading:true},emis):{flatShading:true,emissive:'#ffffff',emissiveIntensity:.6},false);if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(x,.43,z);sp.scale.setScalar(.5);g.add(eyeGlow(sp))}};\n"
  "        glamp(.26,.5);",
  "        /* [globelamp] the town's shared globe lamp on the forecourt's paving (top .047) */lamp(.26,.5,.017);"),
]
HEAD = "const lamp=(px,pz,y0=0)=>{"
H_LM2 = "    function landmark2(k,x,y,z,face,S=2){"
H_DEF = ("          const glamp=(px,pz,py=.02)=>{CY(.016,.018,.012,8,'#24272d',px,py,pz);CY(.008,.01,.355,12,'#24272d',px,py+.012,pz);add(new THREE.SphereGeometry(.03,14,10),lit?winLit:'#f6f6f3',px,py+.38,pz,lit?emis:{flatShading:false},false);\n"
         "            if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,py+.38,pz);sp.scale.setScalar(.4);g.add(eyeGlow(sp))}};\n")
H_USE = "glamp(L1-.02,.36);glamp(L1-.02,.78);glamp(-.93,.32);glamp(.983,.62)/* [walkmat] past the car park's kerb */}"
H_NEW = "[[L1-.02,.36],[L1-.02,.78],[-.93,.32],[.983,.62,.015]/* [walkmat] past the car park's kerb: a slim foot (r .015) on the strip between the kerb (.964) and the plot's edge (1.0), 4 mm and 2 mm clear */].forEach(([px,pz,rf])=>globeLamp(add,CY,g,px,pz,-.01,rf))/* [globelamp] the town's shared globe lamp, its foot 3 cm under the forecourt's surface (.02) */}"
def hall(t):
    # the shared lamp's body becomes a function both landmark functions can reach; landmark2's lamp calls it
    new0 = R[0][1]; tail = "sp.scale.setScalar(.5);g.add(eyeGlow(sp))}};"
    a = t.index(new0); b = t.index(tail, a) + len(tail); body = t[a + len(HEAD):b - 1]
    if t.count(H_LM2) != 1 or t.count(H_DEF) != 1 or t.count(H_USE) != 1: sys.exit('hall anchors x%d x%d x%d' % (t.count(H_LM2), t.count(H_DEF), t.count(H_USE)))
    F0 = "CY(.016,.032,.075,8,ir,px,y0,pz);CY(.018,.018,.006,8,ir,px,y0+.075,pz);"
    if body.count(F0) != 1: sys.exit('foot anchor')
    body = body.replace(F0, "/* [globelamp] rf: the foot's radius on the ground; its top half as wide but never thinner than the post's foot, the lip 2 mm proud of it */const ft=Math.max(rf/2,.0135);CY(ft,rf,.075,8,ir,px,y0,pz);CY(ft+.002,ft+.002,.006,8,ir,px,y0+.075,pz);")
    t = t[:a] + "const lamp=(px,pz,y0=0)=>globeLamp(add,CY,g,px,pz,y0);" + t[b:]
    t = t.replace(H_LM2, "    /* [globelamp] the one globe lamp of both landmark functions, built with the caller's add, CY and group */\n    function globeLamp(add,CY,g,px,pz,y0,rf=.032){" + body + "\n" + H_LM2)
    return t.replace(H_DEF, '').replace(H_USE, H_NEW)
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o'); p.add_argument('--hall', action='store_true')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for old, new in R:
        if t.count(old) != 1: sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
        t = t.replace(old, new)
    if a.hall: t = hall(t)
    if a.check: print('ok'); return
    if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()

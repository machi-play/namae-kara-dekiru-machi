"""[staff] The helper both staff scripts put into landmark2, right after `person`: a shopkeeper or stallholder built on the town's own
person (the same capsule body, sphere head and scale), with two arms, an apron and something on the head.
It is inserted once: if the other staff script has already put it in, it is reused as it is."""
ANCHOR = "par.add(p);return p};\n      const sign="
HELPER = (
    "par.add(p);return p};\n"
    "      /* [staff] a shopkeeper or stallholder: one of the town's people (person, the same body, head and scale) with two arms, an apron and something on the head.\n"
    "         o: top (shirt, happi or jacket colour), sl (short sleeves), puff (a padded winter jacket), ap (apron colour), rub (a long rubber apron and white rubber boots),\n"
    "         hp (a happi's or samue's lapels and sash), tw (a towel round the neck), hat ('cap', 'hachi' a twisted towel headband, 'knit' with a bobble, 'wrap' a cloth tied over the head) and hc its colour,\n"
    "         ra / la (each arm: [shoulder forward, elbow forward, outward], radians), glow (warm light falling on them).\n"
    "         Returns the figure; userData.hand is a frame at the right hand kept upright (y up, z forward) for what it holds, userData.wrist turns the hand */\n"
    "      const staff=(par,px,py,pz,ry,sc,o)=>{const p=person(px,pz,o.top,sc,par);p.position.y=py;p.rotation.y=ry;p.userData.staff=1;const pf=(o.puff?1.1:1)*.8,rB=.033*sc*pf,Y=v=>.028+v*sc,skin='#f1c9a5',\n"
    "          M=(geo,c,x,y,z,q,op)=>{const m=new THREE.Mesh(geo,mat(c,Object.assign({flatShading:false},op||{})));m.position.set(x,y,z);m.castShadow=true;(q||p).add(m);return m};\n"
    "        /* the body a fifth slimmer than a walker's (more again in a padded jacket): standing still at a counter with arms and an apron on, the walkers' body reads stocky */\n"
    "        p.children[2].scale.set(pf,1,pf);\n"
    "        /* arms: a pivot at the shoulder, the upper arm (in the top's colour), a pivot at the elbow, the forearm (bare with short sleeves) and the hand */\n"
    "        const arm=(e,[a,b,r])=>{const s=new THREE.Group();s.position.set(e*(rB+.004*sc),Y(.122),0);s.rotation.set(-a,0,e*r);p.add(s);const ua=.04*sc,fa=.036*sc,ar=.0085*sc*(o.puff?1.15:1);\n"
    "          M(new THREE.CapsuleGeometry(ar,ua-ar,3,8),o.top,0,-ua/2,0,s);const el=new THREE.Group();el.position.y=-ua;el.rotation.x=-b;s.add(el);\n"
    "          M(new THREE.CapsuleGeometry(ar*.92,fa-ar,3,8),o.sl?skin:o.top,0,-fa/2,0,el);const h=new THREE.Group();h.position.y=-fa;el.add(h);M(SPH(.0095*sc,10,8),skin,0,0,0,h);\n"
    "          const u=new THREE.Group();u.quaternion.copy(s.quaternion).multiply(el.quaternion).invert();h.add(u);return [h,u]};\n"
    "        const [wr,hu]=arm(-1,o.ra||[.2,.5,.06]);arm(1,o.la||[.2,.5,.06]);p.userData.hand=hu;p.userData.wrist=wr;\n"
    "        /* an apron over the front: a long rubber one down to the boots, or a cloth one to the knees */\n"
    "        if(o.ap){const t=Y(.112),b=Y(o.rub?.012:.04),r=rB+.003*sc;M(new THREE.CylinderGeometry(r,r*(o.rub?1.08:1.04),t-b,16,1,true,-1.15,2.3),o.ap,0,(t+b)/2,0,p,{side:THREE.DoubleSide,roughness:o.rub?.4:.9})}\n"
    "        if(o.rub)[-1,1].forEach(e=>M(new THREE.CylinderGeometry(.0135*sc,.0135*sc,.03*sc,8),'#f4f5f2',e*.014*sc,.029+.015*sc,0,p,{roughness:.4}));\n"
    "        /* a happi's or a samue's lapels down the front and a sash at the waist */\n"
    "        if(o.hp){[-1,1].forEach(e=>{M(new THREE.CylinderGeometry(rB+.0012*sc,rB+.0012*sc,.042*sc,4,1,true,e*.32-.09,.18),o.hp,0,Y(.086),0,p,{side:THREE.DoubleSide});M(SPH(rB+.0012*sc,4,6,Math.PI/2+e*.32-.09,.18,.55,Math.PI/2-.55),o.hp,0,Y(.1075),0,p,{side:THREE.DoubleSide})});M(new THREE.CylinderGeometry(rB+.0016*sc,rB+.0016*sc,.009*sc,16,1,true),o.hp,0,Y(.068),0,p,{side:THREE.DoubleSide})}\n"
    "        if(o.tw)M(new THREE.TorusGeometry(.02*sc,.0055*sc,6,14).rotateX(Math.PI/2),'#f4f1ea',0,Y(.141),.002*sc);\n"
    "        const hc=o.hc||'#f4f1ea';\n"
    "        if(o.hat==='hachi'){M(new THREE.TorusGeometry(.0314*sc,.005*sc,6,16).rotateX(Math.PI/2),hc,0,Y(.176),0);M(SPH(.0075*sc,8,6),hc,-.013*sc,Y(.177),.028*sc)}\n"
    "        else if(o.hat==='cap'){M(SPH(.0335*sc,12,8,0,Math.PI*2,0,Math.PI/2),hc,0,Y(.172),0);M(new THREE.CylinderGeometry(.022*sc,.022*sc,.003*sc,14),hc,0,Y(.1725),.03*sc)}\n"
    "        else if(o.hat==='knit'){M(SPH(.035*sc,12,8,0,Math.PI*2,0,Math.PI/2).scale(1,1.15,1),hc,0,Y(.168),0);M(new THREE.CylinderGeometry(.0356*sc,.0356*sc,.01*sc,16,1,true),hc,0,Y(.173),0,p,{side:THREE.DoubleSide});M(SPH(.009*sc,8,6),hc,0,Y(.168)+.042*sc,0)}\n"
    "        else if(o.hat==='wrap'){M(SPH(.0338*sc,12,8,0,Math.PI*2,0,Math.PI*.55),hc,0,Y(.17),0);M(SPH(.007*sc,8,6),hc,0,Y(.17)+.004*sc,-.033*sc)}\n"
    "        /* warm light on them from the lamps or the shop (their own colours, glowing a little) */\n"
    "        if(o.glow)p.traverse(m=>{if(!m.isMesh)return;const t=m.material;m.material=mat('#'+t.color.getHexString(),{flatShading:t.flatShading,side:t.side,roughness:t.roughness,emissive:'#ffc98a',emissiveIntensity:o.glow})});\n"
    "        return p};\n"
    "      const sign=")


def put_helper(t):
    """the text with the helper in it (once)"""
    if 'const staff=(par,px,py,pz,ry,sc,o)=>' in t:
        if t.count(HELPER) != 1:
            raise SystemExit('a different staff helper is already in the source')
        return t
    if t.count(ANCHOR) != 1:
        raise SystemExit('helper anchor x%d' % t.count(ANCHOR))
    return t.replace(ANCHOR, HELPER)


def refuse_out(o, main):
    import os
    if not o:
        raise SystemExit('refusing: give -o OUT')
    r = os.path.realpath(o)
    if r == os.path.realpath(main) or r.startswith('/home/user/name-town/'):
        raise SystemExit('refusing: never write inside /home/user/name-town/')

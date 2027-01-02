#!/usr/bin/env python3
"""[pitch] the school's football goals and yard lines (学校の校庭のサッカーゴールと白線).

  python3 fix_pitch.py --variant N --src SRC -o OUT   write the patched app to OUT (OUT may not be the main app)
  python3 fix_pitch.py --check [--src SRC]            only verify that every anchor occurs exactly once; writes nothing

  --variant 0  the app unchanged (現在): each goal is three white bars with a flat see-through slab standing loose behind it
  python3 fix_pitch.py --stadium-only --src SRC -o OUT  only the two stadium edits below, on today's app (no school changes)

  (variants 1-3 also carry the two stadium edits: the scoreboard's back is a plain steel panel, the display only on the side facing the pitch;
   at dusk and at night every light of the stadium stays on: no window left dark by the town's 'some windows off' pass,
   and the floodlights light the bowl: pitch, track and stands glow evenly, faint light cones from the towers;
   in winter the pitch is cleared of snow (green turf, lines, goals) with a low bank of snow round it on the snowy track; the stands as today)
  --variant 1  goals only: white steel school goals (posts, crossbar, top bars, rear stays, ground frame), a white mesh net, sandbags on the back bar
  --variant 2  the goals of 1 + the lime lines of a junior (8-a-side) pitch in place of the oval and the single line
  --variant 3  the goals of 1 + the pitch of 2 inside a two-lane running track (校庭の200mトラック)

Every replacement is exact-once. Nothing here draws from the town's random stream, so every town lays out as before.
"""
import argparse, hashlib, os, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
SRCJS = lambda n: open(os.path.join(D, 'src', n), encoding='utf-8').read()

# the school's goals: three boxes and a loose see-through slab 4 cm behind the mouth
A_GOAL = ("        /* goals, bars, flagpole, cherry tree */\n"
          "        [-1,1].forEach(sx=>{const gx=sx*.62,o={};add(new THREE.BoxGeometry(.012,.12,.012),'#ffffff',gx,.08,.3,o);add(new THREE.BoxGeometry(.012,.12,.012),'#ffffff',gx,.08,.54,o);add(new THREE.BoxGeometry(.012,.012,.25),'#ffffff',gx,.14,.42,o);\n"
          "          add(new THREE.BoxGeometry(.004,.11,.24),'#ffffff',gx+sx*.04,.08,.42,{transparent:true,opacity:.45},false)});\n")
# the yard's lines: a squashed oval and one line across it
A_LINES = ("        const trk=new THREE.RingGeometry(.29,.31,48);trk.scale(1.75,1,1);trk.rotateX(-Math.PI/2);add(trk,'#ffffff',0,.022,.42,{},false);\n"
           "        add(new THREE.BoxGeometry(.012,.002,.6),'#ffffff',0,.022,.42,{},false);\n")
# the stadium's scoreboard: the display on both faces, so it shows from outside the stadium too
A_SCORE = "          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;[1,-1].forEach(sd=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(.37,.16),new THREE.MeshBasicMaterial({map:tx,color:lit?'#ffffff':'#e6e6e6'}));m.position.set(0,.465,sd*.0205);if(sd<0)m.rotation.y=Math.PI;sb.add(m)})}\n"
B_SCORE = ("          /* [pitch] the display only on the face turned to the pitch (2.5 mm proud of the case, clear of its face); the back, seen from outside the stadium, is the rear of a real scoreboard: grey painted steel cladding with horizontal ribs inside the dark case's rim */\n"
           "          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;{const m=new THREE.Mesh(new THREE.PlaneGeometry(.37,.16),new THREE.MeshBasicMaterial({map:tx,color:lit?'#ffffff':'#e6e6e6'}));m.position.set(0,.465,.0225);sb.add(m)}\n"
           "          SB(.37,.16,.004,'#5b636d',0,.385,-.0225);[.41,.44,.47,.5,.53].forEach(y=>SB(.36,.005,.004,'#4b525b',0,y-.0025,-.0265))}\n")
# the stadium at dusk and at night: the town's pass that turns off about half of a landmark's lit windows leaves the stadium dark in patches
A_LIGHTS = "        const CZ=-.08,RX=.8,RZ=.64,SG=32,"
B_LIGHTS = ("        /* [pitch] a stadium at dusk or at night has every light on: the pass that turns off some landmark windows leaves it alone (as the Ferris wheel's cabins); the floodlights, the entrance and the scoreboard are lit already */\n"
            "        if(lit)g.userData.allLit=1;\n"
            "        /* [pitch] floodlit at dusk and at night (no real lights, nothing outside the bowl changes): the pitch, the track and the stands glow evenly in their own colours under a warm white, as at a night match;\n"
            "           in snow only the white pitch (a glowing surface keeps no snow); a faint cone of light from each tower's lamps down to the pitch */\n"
            "        const FLD=lit,FLW=new THREE.Color('#fff3dc'),FL=m=>{if(!FLD||winter&&!m.material.map)return m;const mt=m.material.clone();if(mt.map){mt.emissiveMap=mt.map;mt.emissive.copy(FLW)}else mt.emissive.copy(mt.color);mt.emissiveIntensity=(night?.45:.28)*(mt.map?1:.7)*(winter?.5:1);m.material=mt;return m};\n" + A_LIGHTS)
# the stadium in winter: the pitch is drawn as white stripes and the snow covers it, lines and all
A_WPITCH = "t.fillStyle=winter?(q%2?'#f2f5f7':'#eaeff3'):(q%2?SC.pitA:SC.pitB);"
B_WPITCH = "t.fillStyle=q%2?SC.pitA:SC.pitB;"
# ... so in snow the pitch is kept clear for play, as a stadium's is: green turf, its lines and goals, no snow on it; the snow pushed off it lies in a low bank round the pitch on the snowy track
WPM = ("\n          /* [pitch] in snow the pitch is cleared for play (no snow on the turf); what was pushed off lies in a low bank round it on the track, clear of the goals' nets */\n"
       "          if(winter){pm.userData.nosnow=1;const sb=(w,d,h,x,z)=>B(w,h,d,'#f3f6f9',x,FY,z,{},false);[-1,1].forEach(s=>{sb(.88,.012,.012,0,CZ+s*.264);sb(.012,.5,.01,s*.44,CZ)})}")
# the bowl's insides, made floodlit by FL (above), and the light cones at the towers
FLOOD = [("oval(new THREE.CylinderGeometry(.756,.756,FY-Y0,SG*2),SC.track,(FY+Y0)/2,{roughness:.9,flatShading:false});",
          "FL(oval(new THREE.CylinderGeometry(.756,.756,FY-Y0,SG*2),SC.track,(FY+Y0)/2,{roughness:.9,flatShading:false}));"),
         ("pm.receiveShadow=true;g.add(pm);", "pm.receiveShadow=true;g.add(FL(pm));" + WPM),
         ("m.material.needsUpdate=true}return m};", "m.material.needsUpdate=true}return FL(m)};"),
         ("if(lit){const sp=new THREE.Sprite(glowMat);sp.scale.setScalar(.75);sp.position.set(px+dx*.11,HT-.02,pz+dz*.11);g.add(sp)}});",
          "if(lit){const sp=new THREE.Sprite(glowMat);sp.scale.setScalar(.75);sp.position.set(px+dx*.11,HT-.02,pz+dz*.11);g.add(sp)}\n"
          "__BEAM__")]
VARIANTS = [0, 1, 2, 3]

# the beams from the towers at dusk and night (--beam): each starts as wide as the lamp rack and widens down to the pitch
_BA = "          if(FLD){const a=new THREE.Vector3(px+dx*.1,HT-.03,pz+dz*.1),b=new THREE.Vector3(px*.25,FY,CZ+(pz-CZ)*.25),L=a.distanceTo(b),"
_BZ = ("cn=new THREE.Mesh(new THREE.CylinderGeometry(.09,.36,L,24,1,true).translate(0,-L/2,0),cm);\n"
       "            cn.position.copy(a);cn.quaternion.setFromUnitVectors(new THREE.Vector3(0,-1,0),b.sub(a).normalize());cn.castShadow=false;g.add(cn)}});")
BEAMS = {
    # none: as on a clear night at a real stadium, no beam shows, only the lit bowl
    'none': "});",
    # sharp: an even, hard-edged beam
    'sharp': _BA + "cm=new THREE.MeshBasicMaterial({color:'#fff1cf',transparent:true,opacity:night?.07:.045,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}),\n              " + _BZ,
    # soft: as in light mist, brightest where it leaves the rack and fading toward the pitch, its sides dissolving where they are seen edge-on
    'soft': _BA + "cm=new THREE.ShaderMaterial({uniforms:{op:{value:night?.24:.16}},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,\n"
            "                vertexShader:'varying vec3 vN,vV;varying float vU;void main(){vec4 p=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-p.xyz);vU=uv.y;gl_Position=projectionMatrix*p;}',\n"
            "                fragmentShader:'uniform float op;varying vec3 vN,vV;varying float vU;void main(){float e=pow(abs(dot(normalize(vN),normalize(vV))),2.);gl_FragColor=vec4(vec3(1.,.945,.81)*op*e*vU*vU,1.);}'}),\n              " + _BZ,
}


def lines(track):
    s = SRCJS('lines.js')
    s = s.replace('__TRACK__', '1' if track else '0').replace('__TRACKDOC__', ', round a two-lane running track (straights and half circles)' if track else '')
    return s


STADIUM = [(A_SCORE, B_SCORE), (A_LIGHTS, B_LIGHTS), (A_WPITCH, B_WPITCH)] + FLOOD


def edits(variant):
    if variant == 0:
        return []
    out = [(A_GOAL, SRCJS('goal.js'))] + STADIUM
    if variant >= 2:
        out.append((A_LINES, lines(variant == 3)))
    return out


def apply(text, variant, stadium_only=False, beam='none'):
    for a, b in (STADIUM if stadium_only else edits(variant)):
        b = b.replace('__BEAM__', BEAMS[beam])
        n = text.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (must be exactly once): %r' % (n, a[:80]))
        text = text.replace(a, b)
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--stadium-only', action='store_true', help='only the stadium edits (the scoreboard\'s plain back, every light on at dusk and night) on today\'s app, no school changes')
    ap.add_argument('--src', default=os.path.join(D, 'index_orig.html'))
    ap.add_argument('--beam', choices=sorted(BEAMS), default='none', help='light beams from the towers at dusk and night')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(src.encode('utf-8')).hexdigest())
    if a.check:
        for a_ in (A_GOAL, A_LINES, A_SCORE, A_LIGHTS, A_WPITCH) + tuple(a for a, _ in FLOOD):
            n = src.count(a_)
            print('anchor x%d %s' % (n, 'ok' if n == 1 else 'FAIL'), repr(a_[:60]))
            if n != 1:
                sys.exit(1)
        print('check ok')
        return
    if a.stadium_only:
        a.variant = a.variant or 0
    if (a.variant is None and not a.stadium_only) or not a.out:
        ap.error('--variant and -o are required (or use --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app: ' + MAIN)
    out = apply(src, a.variant, a.stadium_only, a.beam)
    open(a.out, 'w', encoding='utf-8').write(out)
    print('stadium only' if a.stadium_only else 'variant %d' % a.variant, 'written to', a.out, 'md5', hashlib.md5(out.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()

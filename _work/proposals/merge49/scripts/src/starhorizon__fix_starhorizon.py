#!/usr/bin/env python3
"""Stars down to the town's horizon, and the moon always above the horizon.
  a  地平線まで星: seen from above (polar <= 62 deg, the starting view included) the sky's lower edge is the eye's own horizon, so
     no star shows beside the island; lowered toward the side view (polar 62 -> 76 deg, smoothly) it slides down to the town's own
     horizon, the level of the island's ground at its far side as the eye sees it (worked out every frame). Stars run down to that
     line, fewer and dimmer over its last ~3 deg (as near a real horizon); the Milky Way fades out there as before.
  b  島のまわりにも星: no lower edge at all: the stars (and the Milky Way) go on below the horizon all round the floating
     island, down to the bottom of the screen, as if the island floats among the stars.
  moon (in both): the moon, crescent or not, always stands at least 3 deg above the horizon as the eye sees it; from a high
     view it is lifted (it used to hang 13 deg up seen from the town's centre, i.e. 4 deg BELOW the eye's horizon in the
     starting view).
usage: fix_starhorizon.py [--variant a|b] [--src IN] (-o OUT | --check)"""
import argparse, os, sys
MAIN = os.path.realpath('/home/user/name-town/index.html')
TOWN = os.path.realpath('/home/user/name-town')

OLD_EDGE = (
    "      /* the sky's lower edge: stars far below it are taken away and the Milky Way fades out there */\n"
    "      {const f=new THREE.Vector3();vc.getWorldDirection(f);const nL=new THREE.Vector3(0,1,0).applyQuaternion(skyDome.quaternion.clone().invert()),h=0;"
    "/* no star below the horizon: under it is only the backdrop */skyDome.userData.hu.uN.value.copy(nL);skyDome.userData.hu.uH.value=h;\n"
    "        skyDome.userData.pts.children.forEach(m=>{const P=m.geometry.attributes.position,C=m.geometry.attributes.color,np=[],nc=[];for(let i=0;i<P.count;i++)"
    "{if(P.getX(i)*nL.x+P.getY(i)*nL.y+P.getZ(i)*nL.z<h+.03)continue;np.push(P.getX(i),P.getY(i),P.getZ(i));nc.push(C.getX(i),C.getY(i),C.getZ(i))}"
    "m.geometry.setAttribute('position',new THREE.Float32BufferAttribute(np,3));m.geometry.setAttribute('color',new THREE.Float32BufferAttribute(nc,3))})}")

EDGE_A = (
    "      /* [starhorizon] the sky's lower edge is the town's own horizon: the level of the island's ground at its far side, as the eye sees it (set every frame, below, as uH).\n"
    "         Every star is kept; the stars fade out and thin over the last ~3 deg above that line (as near a real horizon), the Milky Way fades out there too */\n"
    "      {const nL=new THREE.Vector3(0,1,0).applyQuaternion(skyDome.quaternion.clone().invert()),hu=skyDome.userData.hu;hu.uN.value.copy(nL);\n"
    "        skyDome.userData.pts.children.forEach(m=>{m.material.onBeforeCompile=sh=>{Object.assign(sh.uniforms,{uN:hu.uN,uH:hu.uH});"
    "sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvSP=position;');"
    "sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP;uniform vec3 uN;uniform float uH;')"
    ".replace('#include <opaque_fragment>','{float f=smoothstep(uH,uH+.055,dot(normalize(vSP),uN)),k=fract(sin(dot(vSP,vec3(12.9898,78.233,37.719)))*43758.5453);outgoingLight*=f*smoothstep(k-.1,k+.1,f*1.25);}\\n#include <opaque_fragment>')}})}")

EDGE_B = (
    "      /* [starhorizon] no lower edge: the stars and the Milky Way go on below the horizon all round the floating island, as if it floats among the stars */\n"
    "      skyDome.userData.hu.uN.value.copy(new THREE.Vector3(0,1,0).applyQuaternion(skyDome.quaternion.clone().invert()));")

OLD_FRAME = "    if(skyDome){skyDome.position.copy(camera.position);skyDome.scale.setScalar(camera.far*.9)}\n"
FRAME_A = (
    "    if(skyDome){skyDome.position.copy(camera.position);skyDome.scale.setScalar(camera.far*.9);"
    "/* [starhorizon] the sky's lower edge: looking down on the island (polar up to 62 deg, the starting view's 56 included) it is the eye's own horizon, so no star shows beside the island;"
    " lowered toward the side view it slides smoothly down to the town's horizon, the island's ground (y 0) at its far side as the eye sees it (reached at polar 76 deg) */"
    "const c=camera.position,D=Math.hypot(c.x,c.z)+N/2,t=THREE.MathUtils.smoothstep(controls.getPolarAngle(),THREE.MathUtils.degToRad(62),THREE.MathUtils.degToRad(76));"
    "skyDome.userData.hu.uH.value=t*Math.min(0,-c.y/Math.hypot(D,c.y))}\n")

OLD_MOON = ("s.material.opacity=s.userData.op*THREE.MathUtils.smoothstep((D-camera.position.length())/R,0,.3)}\n")
NEW_MOON = (OLD_MOON +
    "    /* [starhorizon] the moon always stands above the horizon as the eye sees it, at least 3 deg up: seen from high above it is lifted (never below the horizon beside the island) */"
    "if(moon&&moon.userData.dir){const p=moon.position,c=camera.position,y=c.y+Math.hypot(p.x-c.x,p.z-c.z)*Math.tan(THREE.MathUtils.degToRad(3));if(p.y<y)p.y=y}\n")

VARIANTS = {
    'a': [(OLD_EDGE, EDGE_A), (OLD_FRAME, FRAME_A), (OLD_MOON, NEW_MOON)],
    'b': [(OLD_EDGE, EDGE_B), (OLD_MOON, NEW_MOON)],
}


def patch(s, v):
    for o, n in VARIANTS[v]:
        c = s.count(o)
        if c != 1:
            raise SystemExit('anchor x%d: %s' % (c, o[:80]))
        s = s.replace(o, n)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', choices=sorted(VARIANTS), default='a')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for v in sorted(VARIANTS):
            for o, _ in VARIANTS[v]:
                c = s.count(o)
                if c != 1:
                    ok = False
                    print('%s: anchor x%d: %s' % (v, c, o[:80]))
        print('check ok' if ok else 'check FAILED')
        sys.exit(0 if ok else 1)
    if not a.o:
        raise SystemExit('need -o OUT (or --check)')
    out = os.path.realpath(a.o)
    if out == TOWN or out.startswith(TOWN + os.sep):
        raise SystemExit('refusing to write under /home/user/name-town')
    s = patch(s, a.variant)
    open(out, 'w', encoding='utf-8').write(s)
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""[duskbg] the evening sky behind the town changes gently as the view is turned (夕方の空の色).

  python3 fix_duskbg.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place; refuses the main app)
  python3 fix_duskbg.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  西の夕焼け: the sun's huge glow card is dropped (the sun keeps its disc and its own small halo, same place); the backdrop keeps its
               violet-top / pink-bottom gradient on the screen and is warmed by the pixel's compass bearing toward the set sun
               (a cos-lobe about 65 deg each side), orange low and rose higher up, most at the bottom: facing west the sky is warm, turning away it cools little by little
  --variant 2  空いっぱいの夕焼け: as 1 with a wider lobe (about 90 deg each side) and a pink floor all round (the Belt of Venus on the east side)
  --variant 3  今の色に近い夕焼け: as 2, warmer all round (a pink floor of almost half), so the first view stays about as pink as today

What was wrong: at dusk the sun sprite carries a warm glow about 100 deg across. Turning the view, it covers the whole backdrop pink for most
headings; when the camera comes round to the sun's side the [skyfixed] rule fades it from full to nothing within about 15 deg of turning
(smoothstep over 0..0.3 of its distance), so the backdrop flips from pink to its plain violet - and back again a quarter turn later.

The sun's disc, the first star (一番星), the moon and the stars stay exactly where they are. 朝 is unchanged. Every replacement is exact-once.
Nothing here draws from the town's random stream, so every town lays out as before.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# ---- anchors (main) ----
A_BAND = ("g.save();g.translate(o,o);g.scale(1,.42);const wg=g.createRadialGradient(0,0,0,0,0,o);wg.addColorStop(0,'rgba(255,190,120,.85)');"
          "wg.addColorStop(.3,'rgba(255,150,110,.5)');wg.addColorStop(.65,'rgba(250,130,130,.2)');wg.addColorStop(1,'rgba(250,130,130,0)');"
          "g.fillStyle=wg;g.fillRect(-o,-o,S,S);g.restore();")
A_SUN = "sunSpr.userData.dir=sunDir(T);sunSpr.userData.ang=eve?2.4:.45;scene.add(sunSpr)}"
A_DROP = "if(sunSpr){scene.remove(sunSpr);sunSpr.material.map.dispose();sunSpr.material.dispose();sunSpr=null}"
ANCHORS = [('band', A_BAND), ('sun', A_SUN), ('drop', A_DROP)]

NAMES = {1: '西の夕焼け', 2: '空いっぱいの夕焼け', 3: '今の色に近い夕焼け'}
CARDS = [[0, '現在', '夕日のまわりの大きな光が、向きを変えると急に消えたり出たりして、空がピンクから青むらさきへ一気に変わる', ''],
         [1, '西の夕焼け', '西を向くと低いところほど夕焼け色、向きを変えると少しずつ青むらさきへ。夕日と一番星の場所はそのまま', '日の入りのあとの西の空（低いほど赤く、上と東は青むらさき）'],
         [2, '空いっぱいの夕焼け', '1より夕焼けの広がりが大きく、東の低い空にもうすいピンクの帯が残る', '東の空のビーナスベルト（日の入りのあと東に出るピンクの帯）'],
         [3, '今の色に近い夕焼け', 'はじめの見え方は今と同じくらいピンク。西へ向くほど夕焼け色が濃く、東へ向いても青むらさきになりきらない', 'マジックアワー（日の入りのあと空全体がピンクに染まる時間）']]

# warm colour low, warm colour high (orange low, rose higher up, as in a real afterglow), lobe power, strength at the bottom, at the top, floor away from the sun (all sRGB, like the backdrop's own gradient)
PARAM = {1: ("'#f4a578'", "'#e58f9c'", 2.0, .78, .4, 0.0), 2: ("'#f2a28a'", "'#e48aa0'", 1.0, .7, .45, .22), 3: ("'#f2a88c'", "'#e07f9c'", 1.0, .8, .7, .45)}


def sky_js(v):
    """the backdrop as a sky shell round the eye (drawn first, behind everything): the screen-fixed violet-to-pink gradient of before,
    warmed by each pixel's compass bearing toward the set sun, so it turns with the town and changes gently as the view is turned"""
    W, Rc, P, kb, kt, fl = PARAM[v]
    return ("(()=>{/* [duskbg] the dusk backdrop: the same violet-top, pink-bottom gradient on the screen as before, warmed by where each pixel looks:\n"
            "        toward the set sun the low part of the sky glows, and it cools little by little the further the view turns away (a lobe on the compass bearing, not a card hung in the sky),\n"
            "        so turning the town changes the sky gradually and never switches it. Drawn first and behind everything, round the eye, whatever the zoom;\n"
            "        straight away from the sun the lobe's base rounds a hair below 0, where pow is undefined (NaN on most GPUs, which the dusk bloom spreads into a big black box), so it is held at 0 */\n"
            "        const c3=h=>new THREE.Vector3(...hex(h).map(x=>x/255)),m=new THREE.Mesh(new THREE.SphereGeometry(1,48,24),new THREE.ShaderMaterial({uniforms:{uS:{value:sunDir(T)},uZ:{value:c3(sky[0])},uH:{value:c3(sky[1])},uW:{value:c3(%s)},uR:{value:c3(%s)},uK:{value:new THREE.Vector4(%s,%s,%s,%s)}},\n"
            "          vertexShader:'varying vec3 vD;varying vec4 vC;void main(){vD=position;vec4 p=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);vC=p;gl_Position=vec4(p.xy,p.w*.99999,p.w);}',\n"
            "          fragmentShader:'uniform vec3 uS,uZ,uH,uW,uR;uniform vec4 uK;varying vec3 vD;varying vec4 vC;void main(){float t=clamp(vC.y/vC.w*.5+.5,0.,1.);vec3 c=mix(uH,uZ,t);'+\n"
            "            'float l=pow(max(.5+.5*dot(normalize(vD.xz+1e-6),normalize(uS.xz)),0.),uK.x);c=mix(c,mix(uW,uR,t),mix(uK.w,1.,l)*mix(uK.y,uK.z,t));'+\n"
            "            'gl_FragColor=vec4(mix(c/12.92,pow((c+.055)/1.055,vec3(2.4)),step(.04045,c)),1.);\\n#include <colorspace_fragment>\\n}',\n"
            "          side:THREE.BackSide,depthTest:false,depthWrite:false,fog:false}));m.renderOrder=-12;m.frustumCulled=false;m.raycast=()=>{};scene.add(m);return m})()"
            % (W, Rc, P, kb, kt, fl))


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at build time by window.__DBV (0 = the app as it is)."""
    drop = (A_DROP, A_DROP.replace("if(sunSpr){", "if(sunSpr){const k=sunSpr.userData.sky;if(k){scene.remove(k);k.geometry.dispose();k.material.dispose()}"))
    if page:
        return [
            (A_BAND, "if(!(window.__DBV|0)){" + A_BAND + "}"),
            (A_SUN, A_SUN[:-1] + ";{const DBV=window.__DBV|0;" + "".join("if(eve&&DBV===%d)sunSpr.userData.sky=%s;" % (v, sky_js(v)) for v in (1, 2, 3)) + "}}"),
            drop]
    if variant == 0:
        return []
    return [(A_BAND, "/* [duskbg] no wide glow on the card: the evening's warm light is in the backdrop (below), by the compass bearing */"),
            (A_SUN, A_SUN[:-1] + ";if(eve)sunSpr.userData.sky=" + sky_js(variant) + "}"), drop]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2, 3])
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc in ANCHORS:
            n = src.count(anc)
            print('%-5s %d' % (name, n))
            bad |= n != 1
        if bad:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None:
        ap.error('--variant N or --check')
    dst = os.path.abspath(a.out or a.src)
    if dst == os.path.abspath(MAIN):
        raise SystemExit('refusing to write the main app (%s); give -o OUT' % MAIN)
    out = apply(src, edits(a.variant))
    open(dst, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, NAMES.get(a.variant, '現在'), '->', dst, len(out))


if __name__ == '__main__':
    main()

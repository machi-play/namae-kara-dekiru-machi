#!/usr/bin/env python3
"""[skyfixed] the sun (its disc and glow), the moon and the first star (一番星) hang at fixed places in the world a little outside the island,
like the lamps of a diorama: zoom in and they come nearer and grow, turn or pan the town and they shift against it (parallax).
The stars, the Milky Way, the Dipper and the comet stay on the sky dome round the eye (unchanged); the backdrop stays on the screen (unchanged).

  python3 fix_skyfixed.py --variant N -o OUT [--src index.html]   write the patched app to OUT (never onto the main app)
  python3 fix_skyfixed.py --check [--src index.html]              only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在: the sun and the moon are infinitely far; zooming never moves them)
  --variant 1  島の1.5倍の距離: hung 1.5 island-widths from the town's centre (strong parallax)
  --variant 2  島の3倍の距離: hung 3 island-widths out (milder parallax)
  --variant 3  1.5倍＋大きさの上限: as 1, but the sun's and the moon's size on screen is held to at most 1.6x the first view's

The sun stands exactly along the sunlight (sunDir) as seen from the town's centre, the moon along the moonlight's bearing.
Every replacement is exact-once. Nothing here draws from the town's random stream. The opening (its own 2D canvas) is not touched.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
# R: distance from the town's centre in island widths (N); CL: largest size on screen relative to the first view's (0: no limit);
# MEL / SEL: elevation (deg, seen from the town's centre) of the moon / the first star
VARIANTS = {0: None, 1: dict(R='1.5', CL='0', MEL='13', SEL='16'), 2: dict(R='3', CL='0', MEL='13', SEL='16'), 3: dict(R='1.5', CL='1.6', MEL='13', SEL='16')}
CARDS = [
  [0, '現在', '太陽・月はとても遠く（無限遠）。拡大しても回しても、画面の同じ所にいる', '実際の空（太陽・月は遠すぎて動かない）'],
  [1, '島の1.5倍の距離', '太陽・月を町の中心から島1.5個分の所に置く。拡大するとぐっと近づき、位置も大きくずれる', 'ジオラマ・箱庭の照明（模型の外に吊った太陽）'],
  [2, '島の3倍の距離', '島3個分の所に置く。近づき方・ずれ方はおだやか', '舞台の書き割り（奥の背景に描いた太陽・月）'],
  [3, '1.5倍＋大きさの上限', '1と同じ場所。いちばん拡大しても太陽・月は最初の1.6倍までの大きさ', 'プラネタリウム・模型の太陽（近づいても大きくなりすぎない）'],
]

C_HELP = ("    /* [skyfixed] the sun, its glow, the first star and the moon are part of the sky behind the town: drawn right after the sky dome and before everything else,\n"
          "       not tested against depth, so the island always covers them and none of them is ever cut by the ground (blended as usual, though not in the transparent pass) */\n"
          "    for(const s of [moon,estar])if(s&&s.parent===scene){scene.remove(s);s.material.map.dispose();s.material.dispose()}/* the last town's, hung on the scene (below) */\n"
          "    const skyBack=(s,o)=>{const m=s.material;Object.assign(m,{transparent:false,blending:THREE.CustomBlending,blendSrc:THREE.SrcAlphaFactor,blendDst:THREE.OneMinusSrcAlphaFactor,blendSrcAlpha:THREE.OneFactor,blendDstAlpha:THREE.OneMinusSrcAlphaFactor,depthTest:false,depthWrite:false});s.renderOrder=o;s.frustumCulled=false;s.userData.op=m.opacity};\n")

A_HELP = "    yield;if(night&&!T.cv.has('nomoon')){/* 朔: the new moon"
A_MOON = "mo.renderOrder=-1;/* on the sky dome, never nearer than the town: turned to the far side it sets behind the island instead of hanging in front of it */(skyDome||world).add(mo);"
N_MOON = "/* [skyfixed] hung in the world a little outside the island (placed below) */skyBack(mo,-1);scene.add(mo);"
A_SUN = ("sunSpr.renderOrder=-2;sunSpr.frustumCulled=false;\n      const Ls=LIGHT[T.time],az=THREE.MathUtils.degToRad(Ls.az),e=THREE.MathUtils.degToRad(eve?3:6);"
         "sunSpr.userData.dir=new THREE.Vector3(Math.cos(e)*Math.cos(az),Math.sin(e),Math.cos(e)*Math.sin(az));")
N_SUN = "skyBack(sunSpr,-2);\n      /* [skyfixed] exactly where the sunlight comes from, seen from the town's centre */sunSpr.userData.dir=sunDir(T);"
A_STAR = "st.renderOrder=-1;world.add(st);estar=st;"
N_STAR = "skyBack(st,-1);scene.add(st);estar=st;"
A_STC = ("/* 一番星 stands fixed in the dusk sky in the west, 20° along the horizon from where the sun has set (its afterglow), so it is seen only facing west; it is 2° up because the camera "
         "(fov 28°, tilted at least 10° down) sees no higher than 4° above the horizon; like the sun it is kept far out along its direction from the eye (frame), at the same size as before, and it twinkles */")
N_STC = ("/* 一番星 stands fixed in the dusk sky in the west, 20° along the horizon from where the sun has set (its afterglow), so it is seen only facing west; "
         "[skyfixed] like the sun it hangs a little outside the island (frame), a little higher than the sun, and it twinkles */")
A_STD = "const sa=THREE.MathUtils.degToRad(LIGHT['夕方'].az+20),se=THREE.MathUtils.degToRad(2);"
N_STD = "const sa=THREE.MathUtils.degToRad(LIGHT['夕方'].az+20),se=THREE.MathUtils.degToRad({SEL});"
A_MPL = "const dm=mw.clone().applyQuaternion(skyDome.quaternion.clone().invert());moon.position.copy(dm).multiplyScalar(.9);moon.scale.setScalar(.9*N*.42/(fitD*1.7))"
N_MPL = ("/* [skyfixed] on the moonlight's bearing, {MEL}° up seen from the town's centre, hung a little outside the island (frame); the same size as before in the first view */"
         "{{const e=THREE.MathUtils.degToRad({MEL}),h=Math.hypot(mw.x,mw.z);moon.userData.dir=new THREE.Vector3(mw.x/h*Math.cos(e),Math.sin(e),mw.z/h*Math.cos(e))}}moon.userData.ang=N*.42/(fitD*1.7)")
A_FRM = ("    for(const s of [sunSpr,estar])if(s){const r=camera.far*.85;s.position.copy(camera.position).addScaledVector(s.userData.dir,r);"
         "s.scale.setScalar(r*s.userData.ang*(s.userData.k||1))}\n")
N_FRM = ("    /* [skyfixed] the sun, the first star and the moon hang at fixed places, {R} island-widths from the town's centre along their direction, like the lamps of a diorama:\n"
         "       zoom in and they come nearer and grow, turn or pan the town and they shift against it. Their size is set so that the first view shows them as before{CLT}.\n"
         "       Seen from their own side of the town (no farther off than its centre) they fade out instead of hanging in front of it */\n"
         "    for(const s of [sunSpr,estar,moon])if(s&&s.userData.dir){{const R=N*{R},D=s.position.copy(s.userData.dir).multiplyScalar(R).distanceTo(camera.position);"
         "s.scale.setScalar({SZ}*(s.userData.k||1));s.material.opacity=s.userData.op*THREE.MathUtils.smoothstep((D-camera.position.length())/R,0,.3)}}\n")


def edits(variant, params=None):
    """(anchor, replacement) pairs. params: a dict of JS expressions for R, CL, MEL, SEL (the test page passes window.__SFP.*, with
    the app's own code kept for variant 0 behind window.__SFV)."""
    page = params is not None
    p = params if page else VARIANTS[variant]
    if p is None:
        return []
    cl = p['CL']
    if page:
        sz = f"({cl}>0?Math.min(s.userData.ang*(fitD+R),{cl}*s.userData.ang*D):s.userData.ang*(fitD+R))"
        clt = ' (on the test page: no larger on screen than CL times that, when CL>0)'
    elif float(cl) > 0:
        sz = f"Math.min(s.userData.ang*(fitD+R),{cl}*s.userData.ang*D)"
        clt = f', and they never grow beyond {cl} times that size on screen'
    else:
        sz = "s.userData.ang*(fitD+R)"
        clt = ''
    f = dict(R=p['R'], MEL=p['MEL'], SEL=p['SEL'], SZ=sz, CLT=clt)
    new = [(A_HELP, C_HELP + A_HELP), (A_MOON, N_MOON), (A_SUN, N_SUN), (A_STAR, N_STAR), (A_STC, N_STC),
           (A_STD, N_STD.format(**f)), (A_MPL, N_MPL.format(**f)), (A_FRM, N_FRM.format(**f))]
    if not page:
        return new
    # test page: the app's own code stays in place for #v0 (window.__SFV 0)
    g = lambda a, b: f"if(window.__SFV){{{b}}}else{{{a}}}"
    out = []
    for a, b in new:
        if a in (A_HELP, A_STC):
            out.append((a, b))
        elif a == A_SUN:
            out.append((a, g(a.replace('\n      ', ''), b.replace('\n      ', ''))))
        elif a == A_STD:
            out.append((a, "const sa=THREE.MathUtils.degToRad(LIGHT['夕方'].az+20),se=THREE.MathUtils.degToRad(window.__SFV?" + p['SEL'] + ":2);"))
        elif a == A_FRM:
            out.append((a, "    if(!window.__SFV){" + a.strip() + "}else{\n" + b + "    }\n"))
        else:
            out.append((a, g(a, b)))
    return out


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {a[:100]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, choices=sorted(VARIANTS))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for anc, _ in edits(1):
            n = s.count(anc)
            bad += n != 1
            print(('ok  ' if n == 1 else 'FAIL') + f' {n}x  {anc.strip()[:70]!r}')
        print('check:', 'ok' if not bad else f'{bad} anchor(s) not found exactly once')
        sys.exit(1 if bad else 0)
    if a.variant is None:
        ap.error('--variant N or --check')
    if not a.out:
        ap.error('-o OUT is required (the main app is never written)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app; write a copy and let the merge agent apply it')
    out = apply(s, edits(a.variant))
    open(a.out, 'w', encoding='utf-8').write(out)
    print(f'variant {a.variant} written to {a.out}')


if __name__ == '__main__':
    main()

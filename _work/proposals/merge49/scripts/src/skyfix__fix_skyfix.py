#!/usr/bin/env python3
"""Sky fixes (audit 12/17 items 7, 8, 9).
  snowsky   雪の日は曇り空: while snow is falling (a winter town with 雪のふる冬's snow) the sky is overcast, morning, day, evening
            and night alike: a soft grey backdrop (evening: a faint warm tint low down; night: dark grey-blue), the clouds grey,
            flatter and spread wide (stratus-like), the light dimmer and flatter (the sun weak and grey, the sky light a little
            stronger, so shadows are faint and soft); no sun disc or glow, no dusk glow, no first star, no stars, no moon.
            The snow on the ground is unchanged. 雪晴 (snow under a clear-sky name: the label 「雪雲の切れ間の青空」) is left as it is.
  stars     満天の星は月なし: a 満天の星 night (fx stars) has no moon, unless the name also calls for one
            (三, the crescent, or a character of 月の夜: 月・夜・宵・朧 … / tsuki, luna, moon).
  crescent  三日月は西の低い空: the moon (the crescent of 三, and the crescent every other moonlit night shows) hangs low in the
            west, just above the island's edge on the left of the starting view (the bearing of the evening sun), its lit
            side turned down and to the right, toward the sun below the horizon (an evening crescent in the northern sky).
            The moonlight comes from there. Only its place and tilt change (its picture is untouched, so 330 「満月」 composes).
usage: fix_skyfix.py [--only snowsky,stars,crescent] [--src IN] (-o OUT | --check)"""
import argparse, os, sys
MAIN = os.path.realpath('/home/user/name-town/index.html')
TOWN = os.path.realpath('/home/user/name-town')

SNOWSKY = [
    ("'夜':['#22407f','#6a88c6']};",
     "'夜':['#22407f','#6a88c6']};\n"
     "/* [skyfix] the overcast sky while snow falls (雪の日の曇り空): soft grey, the evening's with a faint warm tint low down, the night's dark grey-blue */"
     "const SNOWSKY={'朝':['#9aa1ab','#d8d6d3'],'昼':['#9fa7b1','#dde1e5'],'夕方':['#6d6b77','#b5a19a'],'夜':['#1d2331','#3a4357']};"),
    ("winter=T.season==='冬';WINTER=winter;",
     "winter=T.season==='冬',/* [skyfix] snow is falling: the sky is overcast (雪晴, the clear-sky name, keeps its broken clouds and blue) */"
     "snowSky=winter&&T.fx.has('snow')&&!T.fx.has('brokencloud');WINTER=winter;"),
    ("yield;{const cc=night?'#9aa5d6':T.time==='夕方'?'#ffe6d6':T.time==='朝'?'#fff4ea':'#ffffff',",
     "yield;{const cc=snowSky?{夜:'#454d61',夕方:'#a49c9f',朝:'#c4c6ca',昼:'#c9ced5'}[T.time]:night?'#9aa5d6':T.time==='夕方'?'#ffe6d6':T.time==='朝'?'#fff4ea':'#ffffff',"),
    ("g.scale.setScalar((.85+q()*.5)*(brk?.62:1));",
     "g.scale.setScalar((.85+q()*.5)*(brk?.62:1));/* [skyfix] snow clouds are low flat sheets, spread wide */if(snowSky)g.scale.multiply(new THREE.Vector3(1.9,.5,1.9));"),
    ("const sky=SKY[T.time],SX=night&&T.fx.has('stars')?",
     "const sky=(snowSky?SNOWSKY:SKY)[T.time],SX=night&&!snowSky&&T.fx.has('stars')?"),
    ("if(SX)SX.bg(g,gr,W,H);else{if(night){",
     "if(SX)SX.bg(g,gr,W,H);else{if(night&&!snowSky){"),
    ("if(night){const q=rng(T.seed);{",
     "if(night&&!snowSky){const q=rng(T.seed);{"),
    ("if(night)scene.fog.color.set('#3d5aa0')}",
     "if(night&&!snowSky)scene.fog.color.set('#3d5aa0')}"),
    ("yield;if(night&&!T.cv.has('nomoon')){",
     "yield;if(night&&!snowSky&&!T.cv.has('nomoon')){"),
    ("yield;if(T.time==='夕方'||T.time==='朝'){const eve=",
     "yield;if((T.time==='夕方'||T.time==='朝')&&!snowSky){const eve="),
    ("yield;if(T.time==='夕方'&&T.cv.has('estar')){",
     "yield;if(T.time==='夕方'&&!snowSky&&T.cv.has('estar')){"),
    ("sun.castShadow=!night;",
     "sun.castShadow=!night;/* [skyfix] under the snow clouds the light is dim, grey and from all round: a weak sun (faint, soft shadows) and a little more sky light */"
     "if(snowSky){hemi.color.set(mix(Li.sk,'#dfe3e8',.7));hemi.intensity=Li.hi*1.12;sun.color.set(mix(Li.sun,'#e6e8ec',.75));sun.intensity=Li.si*.42}"),
]

STARS = [
    ("!T.cv.has('nomoon')){/* 朔: the new moon leaves the sky to the stars; 三: a thin crescent */",
     "!T.cv.has('nomoon')&&(!T.fx.has('stars')||T.cv.has('crescent')||T.hits.some(h=>/^月の夜/.test(h.e[3])))){/* 朔: the new moon leaves the sky to the stars; 三: a thin crescent;"
     " [skyfix] 満天の星 is a moonless night (a bright moon hides the faint stars), unless the name also brings the moon (三, or 月の夜) */"),
]

CRESCENT = [
    ("const mw=T.cv.has('dipper')?(()=>{const h=new THREE.Vector3(-d.x,0,-d.z).normalize(),e=THREE.MathUtils.degToRad(8);return h.multiplyScalar(Math.cos(e)).setY(Math.sin(e))})():lift(.5,.72,9);\n"
     "        moonLit(mw);/* [skyfixed] on the moonlight's bearing, 13° up seen from the town's centre, hung a little outside the island (frame); the same size as before in the first view */"
     "{const e=THREE.MathUtils.degToRad(13),h=Math.hypot(mw.x,mw.z);moon.userData.dir=new THREE.Vector3(mw.x/h*Math.cos(e),Math.sin(e),mw.z/h*Math.cos(e))}",
     "/* [skyfix] the crescent is an evening moon: it follows the sun down and sets in the west two or three hours after it, so it hangs low on the west side of the sky"
     " (the left of the starting view, toward where the evening sun sets), just above the island's far edge as the first view sees it"
     " (the island floats in the sky, so from the first view's height the low western sky shows beside it): hung a little outside the island (frame), where that line of sight meets the sphere it hangs on. Its lit side is turned down and to the right, toward the sun below the horizon */"
     "const mw=(()=>{const X=-.68,P=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([x,z])=>new THREE.Vector3(x*N/2,WY,z*N/2).project(vc));let ey=-1;"
     "for(let k=0;k<4;k++){const a=P[k],b=P[(k+1)%4];if((a.x-X)*(b.x-X)<=0&&a.x!==b.x)ey=Math.max(ey,a.y+(b.y-a.y)*(X-a.x)/(b.x-a.x))}"
     "const o=vc.position,r=new THREE.Vector3(X,Math.min(ey+.14,.8),.5).unproject(vc).sub(o).normalize(),R=N*3,bq=o.dot(r),q=bq*bq-o.lengthSq()+R*R;"
     "return (q>0?o.clone().addScaledVector(r,Math.sqrt(q)-bq):r).normalize()})();\n"
     "        moonLit(mw);moon.userData.dir=mw;moon.material.rotation=-.6;"),
]

PARTS = {'snowsky': SNOWSKY, 'stars': STARS, 'crescent': CRESCENT}


def patch(s, only):
    for k in only:
        for o, n in PARTS[k]:
            c = s.count(o)
            if c != 1:
                raise SystemExit('%s: anchor x%d: %s' % (k, c, o[:80]))
            s = s.replace(o, n)
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', default='snowsky,stars,crescent')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    only = [k for k in a.only.split(',') if k]
    bad = [k for k in only if k not in PARTS]
    if bad:
        raise SystemExit('unknown part: ' + ','.join(bad))
    s = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for k in only:
            for o, _ in PARTS[k]:
                c = s.count(o)
                if c != 1:
                    ok = False
                    print('%s: anchor x%d: %s' % (k, c, o[:80]))
        try:
            patch(s, only)
            print('all together: ok')
        except SystemExit as e:
            ok = False
            print('all together:', e)
        print('check ok' if ok else 'check FAILED')
        sys.exit(0 if ok else 1)
    if not a.o:
        raise SystemExit('need -o OUT (or --check)')
    out = os.path.realpath(a.o)
    if out == TOWN or out.startswith(TOWN + os.sep):
        raise SystemExit('refusing to write under /home/user/name-town')
    s = patch(s, only)
    open(out, 'w', encoding='utf-8').write(s)
    print('wrote', out, ','.join(only))


if __name__ == '__main__':
    main()

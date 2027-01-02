#!/usr/bin/env python3
"""schoolfence: the school yard's fence ends on posts — user report 「小学校の柵の末端がない」.

Cause: the yard's two side fences were a single rail each (x ±.98, z -.03..+.97) with no posts at all, so the rail's back end
(z -.03) stopped in mid-air; the front runs were rails with thin posts from a float-stepped loop.
Fix: one fence helper for the four runs (two rails each, as the front had): heavier end/corner posts at the two front corners and
at the side runs' back ends, the gate pillars closing the front runs at the gate; line posts evenly between (n = round(L/.12) bays,
so a post at each end); the rails run from post face to post face (3 mm into each end post / pillar), so no rail overhangs a post
and none ends in the air. The side runs move 5 mm in (x ±.98 -> ±.975) so no post face lies in the yard's edge. Line posts .018 and end posts .024 against .012 rails (reference: 学校の校庭のネットフェンス / パイプ柵 —
heavier 端柱・コーナー柱, 間柱 about every 2 m, 上下の胴縁 between them). No random stream is touched.

usage:  python3 fix_schoolfence.py [--check] --src SRC -o OUT
   --check   only verify every anchor occurs exactly once in SRC (nothing written; -o not needed)
   --src     the app's index.html to read (required)
   -o OUT    the file to write (required unless --check); never the main app itself
Every replacement must match exactly once or nothing is written.
"""
import os
import sys

MAIN = '/home/user/name-town/index.html'

OLD = ("        /* front fence with gate pillars */\n"
       "        const fzz=.97;[[-.98,-.26],[.26,.98]].forEach(([a,b])=>{add(new THREE.BoxGeometry(b-a,.012,.012),'#a9b1ba',(a+b)/2,.14,fzz,{},false);add(new THREE.BoxGeometry(b-a,.012,.012),'#a9b1ba',(a+b)/2,.06,fzz,{},false);\n"
       "          for(let u=a;u<=b+1e-6;u+=.12)add(new THREE.BoxGeometry(.01,.15,.01),'#a9b1ba',u,.075,fzz,{},false)});\n"
       "        [-.26,.26].forEach(px=>{add(new THREE.BoxGeometry(.07,.24,.07),'#ddd7cb',px,.12,fzz);add(new THREE.BoxGeometry(.09,.02,.09),'#9d968a',px,.25,fzz)});\n"
       "        /* side fences */\n"
       "        [-.98,.98].forEach(px=>{add(new THREE.BoxGeometry(.012,.012,1.0),'#a9b1ba',px,.14,.47,{},false)});\n")
NEW = ("        /* the yard's fence (a school's net fence): front runs from the corners to the gate pillars, side runs (x ±.975, the posts' faces clear of the yard's edge) from the corners back to z -.03; each run's two rails start and end on a post:\n"
       "           heavier end posts at the corners and the side runs' back ends, the gate pillars at the gate, line posts evenly between (about every .12); the rails run from post face to post face, 3 mm into each end post */\n"
       "        const fzz=.97,FC='#a9b1ba',fpost=(px,pz,s)=>add(new THREE.BoxGeometry(s,.145,s),FC,px,.0775,pz,{},false),\n"
       "          frun=(x0,z0,x1,z1,e0,e1)=>{const L=Math.hypot(x1-x0,z1-z0),ux=(x1-x0)/L,uz=(z1-z0)/L,n=Math.max(1,Math.round(L/.12)),r0=e0-.003,r1=L-e1+.003,rc=(r0+r1)/2;\n"
       "            [.14,.06].forEach(py=>add(new THREE.BoxGeometry(ux?r1-r0:.012,.012,uz?r1-r0:.012),FC,x0+ux*rc,py,z0+uz*rc,{},false));for(let u=1;u<n;u++)fpost(x0+ux*L*u/n,z0+uz*L*u/n,.018)};\n"
       "        [-1,1].forEach(sx=>{const fx=sx*.975;fpost(fx,fzz,.024);fpost(fx,-.03,.024);frun(fx,fzz,sx*.26,fzz,.012,.035);frun(fx,fzz,fx,-.03,.012,.012)});\n"
       "        [-.26,.26].forEach(px=>{add(new THREE.BoxGeometry(.07,.24,.07),'#ddd7cb',px,.12,fzz);add(new THREE.BoxGeometry(.09,.02,.09),'#9d968a',px,.25,fzz)});\n")

EDITS = [(OLD, NEW)]


def check(t):
    bad = [(t.count(a), a.split('\n')[0][:90]) for a, _ in EDITS if t.count(a) != 1]
    for n, a in bad:
        print('anchor found %d times (need 1): %s' % (n, a))
    return not bad


def apply(t):
    if not check(t):
        raise SystemExit('not applied')
    for a, b in EDITS:
        t = t.replace(a, b)
    return t


def main(argv):
    src = out = None
    chk = False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == '--check':
            chk = True
        elif a == '--src' and i + 1 < len(argv):
            i += 1
            src = argv[i]
        elif a == '-o' and i + 1 < len(argv):
            i += 1
            out = argv[i]
        else:
            raise SystemExit(__doc__)
        i += 1
    if not src:
        raise SystemExit('--src is required\n' + __doc__)
    t = open(src, encoding='utf-8').read()
    if chk:
        ok = check(t)
        print('check:', 'OK (all anchors exactly once)' if ok else 'FAILED')
        sys.exit(0 if ok else 1)
    if not out:
        raise SystemExit('-o is required\n' + __doc__)
    main_dir = os.path.realpath(os.path.dirname(MAIN))
    if os.path.realpath(os.path.dirname(os.path.abspath(out))).startswith(main_dir):
        raise SystemExit('refusing to write into the main app folder: ' + out)
    r = apply(t)
    open(out, 'w', encoding='utf-8').write(r)
    print('written', out)


if __name__ == '__main__':
    main(sys.argv[1:])

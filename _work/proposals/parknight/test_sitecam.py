#!/usr/bin/env python3
"""[test_sitecam] TEST PAGE ONLY. Never for the body.

For a watch page of the walkers that go up a landmark's footpath: once a town with a building site (工事中のビル, 'newtown') or a library stands, the view
opens close on that landmark's footpath (seen from the street side, a little from the left, looking down at about 50 degrees) and the town stops turning.
The view is set once; after that it is the user's to turn and zoom as always. Nothing of the town or its people is changed.
It also leaves window.__SITECAM (the walkers, the footpath and the time the view was set) for the test's own measuring.
The anchor must be found exactly once, or the script stops and names it.
usage: test_sitecam.py --check --src IN  |  test_sitecam.py --src IN -o OUT   (OUT never under /home/user/name-town, never the body)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
BODY = '/home/user/namae-kara-dekiru-machi/index.html'
A = "let last=0;anim.push(t=>{const dt=last?Math.max(0,Math.min(60,t-last)):0;last=t;const m=t%SC;"
SNIP = ("/* [test_sitecam] TEST PAGE ONLY: open close on the footpath of the building site or the library, the town not turning */"
        "{const sg=WS.find(s=>s.k==='l'&&['newtown','library'].includes(s.lot.R.lm)),W0=world;window.__SITECAM={P,WS,sg,t0:0};"
        "if(sg){const iv=setInterval(()=>{if(world!==W0){clearInterval(iv);return}const mk=document.getElementById('mk');if(R3.busy||!(mk.hidden||mk.classList.contains('out')))return;clearInterval(iv);"
        "setTimeout(()=>{if(world!==W0)return;R3.spin(false);document.getElementById('rotA').setAttribute('aria-pressed','false');"
        "const a=Math.atan2(sg.A.x-sg.B.x,sg.A.z-sg.B.z)+.7,ph=.87,d=Math.max(controls.minDistance*1.05,4.6),t=world.localToWorld(new THREE.Vector3((sg.A.x+sg.B.x*2)/3,sg.B.y,(sg.A.z+sg.B.z*2)/3));"
        "controls.target.copy(t);camera.position.set(t.x+d*Math.sin(ph)*Math.sin(a),t.y+d*Math.cos(ph),t.z+d*Math.sin(ph)*Math.cos(a));controls.update();window.__SITECAM.t0=performance.now()},700)},200)}}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf8').read()
    n = t.count(A)
    if n != 1:
        sys.exit('anchor found %d times (need 1): %s' % (n, A[:90]))
    t = t.replace(A, SNIP + A)
    if a.check:
        print('ok: 1 anchor, found once')
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    o = os.path.realpath(a.o)
    if o.startswith(MAIN + '/') or o == MAIN or o == BODY:
        sys.exit('refusing to write there: ' + o)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)


if __name__ == '__main__':
    main()

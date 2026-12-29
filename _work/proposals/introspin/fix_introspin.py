#!/usr/bin/env python3
"""[introspin] the turning demo town on the opening screen (and the page's 回す button) turns at one steady speed: one turn in 30 s by the clock.

  python3 fix_introspin.py -o OUT [--src index.html]   write the patched app to OUT
  python3 fix_introspin.py --check [--src index.html]  only verify that every anchor is found exactly once; writes nothing

Cause: OrbitControls.update() was called with no time step, so auto-rotate turned a fixed 0.104 deg every drawn frame
(2*pi/3600*1.04). The speed was therefore the frame rate times that step: 57.7 s a turn at 60 fps, 28.8 s at 120 fps, and it
jumped whenever the browser's frame rate changed (adaptive-refresh screens, power saving, the demo's text animations, long frames).
Fix: the time since the last drawn frame is passed in (autoRotateSpeed 2 = 30 s a turn, the r160 definition), held to 0..0.25 s
(a resize draws with performance.now(), which can be later than the next frame's time) and restarted after a pause (page hidden, off screen, building), so the angle follows the clock; only the first 1.5 s
of a spin speeds up gently (smoothstep). The controls' own damping spreads any long frame over the next few frames.

Every replacement is exact-once. The default --src is index_orig.html beside this script; the main app is never written.
"""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town'

EDITS = [
    ("controls.autoRotateSpeed=1.04;",
     "controls.autoRotateSpeed=2/* one turn in 30 s by the clock: draw() passes the time since the last frame */;"),
    ("  let rotLeft=0,zoomTo=null,edgeD=1,zf=null,zd=0;",
     "  let rotLeft=0,zoomTo=null,edgeD=1,zf=null,zd=0,lastT=0,spinK=0;"),
    ("  function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;draw(t)}",
     "  /* a frame not drawn (hidden, off screen, building) restarts the clock, so the turn never jumps on return */\n"
     "  function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen){lastT=0;return}draw(t)}"),
    ("controls.autoRotate=controls.autoRotate&&!reduce.matches;controls.update();panTick();",
     "controls.autoRotate=controls.autoRotate&&!reduce.matches;\n"
     "    /* the turn follows the clock, not the frame count, so it keeps one speed whatever the screen's frame rate; a spin eases in over its first 1.5 s */\n"
     "    {const dt=lastT?Math.min(.25,Math.max(0,t-lastT)/1000):0;lastT=t;spinK=controls.autoRotate?Math.min(1,spinK+dt/1.5):0;controls.update(dt*spinK*spinK*(3-2*spinK))}panTick();"),
]


def apply(src):
    for a, b in EDITS:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {a[:90]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=os.path.join(D, 'index_orig.html'))
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    out = apply(src)
    if a.check:
        print(f'ok: {len(EDITS)} anchors found exactly once in {a.src}')
        return
    if not a.out:
        raise SystemExit('give -o OUT (the main app is never written)')
    p = os.path.realpath(a.out)
    if p == os.path.realpath(MAIN) or p.startswith(os.path.realpath(MAIN) + os.sep):
        raise SystemExit(f'refusing to write under {MAIN}')
    open(p, 'w', encoding='utf-8').write(out)
    print(f'wrote {p}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""[camspeed] the town that turns by itself (the opening screen's demo town, and 自動回転) keeps one speed even when the frames come unevenly.

  python3 fix_camspeed.py --check [--src index.html]   only verify that every anchor is found exactly once (prints ok); writes nothing
  python3 fix_camspeed.py -o OUT [--src index.html]    write the patched app to OUT

Cause: the turn's angle was already taken from the clock ([introspin]), but it was handed to OrbitControls, whose damping spreads it over
the next frames by a fixed share a FRAME (8 %), whatever their length. So the shown speed followed the frame rate of the moment: with
frames alternating 16/33 ms it swung between 9 and 18 deg/s on every frame, and after one long frame (120-260 ms) it fell to 2-3 deg/s
and then ran at up to 29 deg/s for a third of a second (nominal: 12 deg/s).
Fix: the turn is applied to the eye directly, by the clock. Its speed follows the wanted one with the same soft start and stop the
damping gave at 60 frames a second (time constant 0.2 s), integrated exactly over each frame's time, so the angle shown is the one for
that moment at any frame rate. OrbitControls gets a time step of 0 (it adds no turn of its own); it still handles the drag, the zoom and
their damping as before. As before the turn rests while a finger or the mouse holds the town (start..end of the controls), eases in
over 1.5 s, and the buttons, R3.spin and reduced motion work through controls.autoRotate.
One more thing follows from it: when the first town is made, the demo's turn used to run on for a moment into the new town's
first view (1.6-2.4 deg off the starting direction, depending on the frames); R3.spin(false) now ends the turn at once, so that view
is the plain starting view (45 deg) every time, as for every later town.
No random draw is added, removed or moved; no text on screen changes.
"""
import argparse, os, sys

MAIN = '/home/user/name-town'

EDITS = [
    ("controls.autoRotateSpeed=2/* one turn in 30 s by the clock: draw() passes the time since the last frame */;",
     "controls.autoRotateSpeed=2/* one turn in 30 s by the clock: draw() turns the eye itself ([camspeed]) */;"),
    ("  let rotLeft=0,zoomTo=null,edgeD=1,zf=null,zd=0,lastT=0,spinK=0;",
     "  let rotLeft=0,zoomTo=null,edgeD=1,zf=null,zd=0,lastT=0,spinK=0,spinV=0,held=false;\n"
     "  /* [camspeed] held: a finger or the mouse is on the town (the controls' own state), when the turn rests */controls.addEventListener('start',()=>{held=true});controls.addEventListener('end',()=>{held=false});"),
    ("    /* the turn follows the clock, not the frame count, so it keeps one speed whatever the screen's frame rate; a spin eases in over its first 1.5 s */\n"
     "    {const dt=lastT?Math.min(.25,Math.max(0,t-lastT)/1000):0;lastT=t;spinK=controls.autoRotate?Math.min(1,spinK+dt/1.5):0;controls.update(dt*spinK*spinK*(3-2*spinK))}panTick();",
     "    /* the turn follows the clock, not the frame count, so it keeps one speed whatever the screen's frame rate; a spin eases in over its first 1.5 s.\n"
     "       [camspeed] the eye is turned here, not by the controls (their damping works by the frame, which made the speed follow each frame's length):\n"
     "       spinV, the speed now (rad/s), follows the wanted one softly (0.2 s, as the damping did at 60 frames a second) and is summed exactly over the frame's time */\n"
     "    {const dt=lastT?Math.min(.25,Math.max(0,t-lastT)/1000):0;lastT=t;spinK=controls.autoRotate?Math.min(1,spinK+dt/1.5):0;\n"
     "      const w=held?0:controls.autoRotateSpeed*Math.PI/30*spinK*spinK*(3-2*spinK),e=Math.exp(-dt/.2),a=w*dt+(spinV-w)*.2*(1-e);spinV=w+(spinV-w)*e;\n"
     "      if(a)camera.position.sub(controls.target).applyAxisAngle(up,-a).add(controls.target);controls.update(0)}panTick();"),
    ("  R3.spin=v=>{controls.autoRotate=v};",
     "  R3.spin=v=>{controls.autoRotate=v;/* [camspeed] stopped from outside (the demo town gives way to a town being made) the turn ends at once, so the new town's first view is the same every time */if(!v)spinV=0};"),
]


def apply(src):
    for a, _ in EDITS:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {a[:90]!r}')
    for a, b in EDITS:
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    out = apply(open(a.src, encoding='utf-8').read())
    if a.check:
        print('ok')
        return
    if not a.out:
        raise SystemExit('give -o OUT or --check')
    p = os.path.realpath(a.out)
    if p == os.path.realpath(MAIN) or p.startswith(os.path.realpath(MAIN) + os.sep):
        raise SystemExit(f'refusing to write under {MAIN}')
    open(p, 'w', encoding='utf-8').write(out)
    print(f'wrote {p}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""なめらかな案内 (「さっきのテストページの彩虹台で案内するカメラががたついていました」).

Before: the tour's glides read the clock themselves (performance.now() when the tour's tick runs), while the picture of that frame is shown at the
frame's own time (the time requestAnimationFrame gives draw()). How late the tick runs inside its frame changes from frame to frame (the work
before it, a busy main thread, a long frame after a card opens or closes), so the view was placed for a time a little off from the one it is
shown at, by a different amount each frame: on an even 60 fps screen the eye moved by uneven steps (fast-slow-fast) all through a glide, worst
at its fastest middle. A draw() outside the frames (a resize) used a later clock, and the next frame's earlier time moved the view back.
After: the tour runs on its own clock made of the frames' times: draw() hands its frame time to the tour's tick, and each frame moves the tour on by
the time since the last frame (never backward, and at most 1/20 s, as the town's coming-down does, so one long frame, such as the first after the
tour's views are worked out, never makes a glide jump). Each frame's view is the one for the time it is shown at, so a glide moves by even steps
whatever the frame's work. The stops, their views, the glides' times, the cards' times and the eased path are unchanged (on a screen slower than
20 frames a second the tour takes longer, as the coming-down does).
usage: fix_tourcam.py --check | [--src IN] -o OUT   (never writes inside /home/user/name-town/; IN defaults to the main file)"""
import os, sys, argparse
MAIN = '/home/user/name-town/index.html'
TOWN = os.path.realpath('/home/user/name-town')

R = [
    # draw() hands the frame's time to the tour
    ("panTick();R3.co&&R3.co.tick();",
     "panTick();R3.co&&R3.co.tick(t);"),
    # the tour starts at its first frame
    ("st.push({P:P0,g:rm?0:2200});tour={st,rm,a:P0,k:0,t0:performance.now(),hold:0}},2400)}",
     "st.push({P:P0,g:rm?0:2200});tour={st,rm,a:P0,k:0,t0:0,hold:0}},2400)}"),
    # its clock: the frames' time, never backward
    ("    /* each frame, after the controls: the glide to the stop, then its card for its time; the last stop is the whole island again */\n"
     "    function tick(){if(!tour)return;const n=performance.now(),s=tour.st[tour.k],",
     "    /* each frame, after the controls: the glide to the stop, then its card for its time; the last stop is the whole island again.\n"
     "       [tourcam] the tour's clock (n) is made of the frames' times (t, as draw() is given it), not read while the frame is being made: each view is the one\n"
     "       for the moment it is shown, so a glide moves by even steps however late in its frame the tick runs. It starts at 0 on the tour's first frame and goes\n"
     "       on by each frame's time, never backward and at most 1/20 s (as the coming-down), so one long frame never makes it jump */\n"
     "    function tick(t){if(!tour)return;const n=tour.n=tour.lt===undefined?0:tour.n+Math.min(50,Math.max(0,t-tour.lt));tour.lt=t;const s=tour.st[tour.k],"),
]

def apply(t):
    for a, b in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:90]))
        t = t.replace(a, b)
    return t

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = [x[:90] for x, _ in R if t.count(x) != 1]
        print('check ok' if not bad else 'check FAILED: ' + ' | '.join(bad))
        sys.exit(1 if bad else 0)
    if not a.o:
        sys.exit('need -o OUT (or --check)')
    out = os.path.realpath(a.o)
    if out == TOWN or out.startswith(TOWN + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf-8').write(apply(t))
    print('wrote', out)

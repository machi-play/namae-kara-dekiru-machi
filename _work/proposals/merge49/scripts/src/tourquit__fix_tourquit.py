#!/usr/bin/env python3
"""さわったら案内しない (「もうズームして終わっているのに、なんかいろんな場所を案内し始めて驚いた」, 「画面にさわったけど、なんか普通に案内し始めたよ」).

Before:
 (1) a mouse wheel or a trackpad pinch over the town never reached the tour's quit: the stage's own wheel zoom listens in the capture phase and stops
     the event (stopPropagation), so the figure's wheel listener (bubble phase) and the controls' 'start' never fired, and Safari's trackpad pinch
     (gesture events) had no listener. Zooming neither ended a running tour nor kept one from starting.
 (2) the other inputs (pointerdown on the stage, a key, a drag or a touch pinch of the view) only cleared the tour's timers and the running tour. The tour
     is scheduled by go(), which runs from the 「できました」 badge, i.e. only once the curtain has lifted and the town has come down: an input while the town
     was dropping in found nothing to clear, so go() scheduled the tour anyway, 2.4 s later, and the view glided away from where the user had put it.
After: the figure hears wheel and gesturestart in the capture phase (before the stage's zoom stops them), and an input is remembered (userIn) from the
moment the town starts being made; go() still sets up the chips and taps, but does not schedule the tour when the user has already touched the view.
Inputs while the making screen still covers the stage (its 「タップでスキップ」, a key that skips it, the Enter that starts the build) act on the show
only and do not count. Once started, any input ends the tour as before (now a wheel too).
usage: fix_tourquit.py --check | [--src IN] -o OUT   (never writes inside /home/user/name-town/; IN defaults to the main file)"""
import os, sys, argparse
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'

def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)

def apply(t):
    t = rep(t, "A thing of the sky (or a bird, the sun, the moon) is shown from the whole view. Any touch, wheel or key ends the tour where it\n       is (the view stays, the card closes);",
            "A thing of the sky (or a bird, the sun, the moon) is shown from the whole view. Any touch, wheel or key ends the tour where it\n       is (the view stays, the card closes); one made once the making screen has lifted and before the tour starts (the town coming down, the badge, the wait) means it does not start (userIn);")
    t = rep(t, "    let tour=null;const S0=new THREE.Spherical(),", "    let tour=null,userIn=false;const S0=new THREE.Spherical(),")
    t = rep(t, "    function stop(){clear();tour=null;tstop()}", "    function stop(){clear();tour=null;userIn=false;tstop()}")
    t = rep(t, "    function go(T,hits,lab,alive){stop();live=alive;if(!hits.length)return;const its=tgo(T,hits,lab);pose0=new Map();",
            "    function go(T,hits,lab,alive){const u=userIn;stop();live=alive;if(!hits.length)return;const its=tgo(T,hits,lab);if(u)return;pose0=new Map();")
    t = rep(t, "    const quit=()=>{clear();if(tour){tour=null;closeCard()}};",
            "    const quit=()=>{const m=$('mk');if(m.hidden||m.classList.contains('out'))userIn=true;clear();if(tour){tour=null;closeCard()}};")
    # the stage's wheel zoom stops the wheel in the capture phase: hear it (and Safari's trackpad pinch) before that
    t = rep(t, "fig.addEventListener('pointerdown',quit,true);fig.addEventListener('wheel',quit,{passive:true});",
            "fig.addEventListener('pointerdown',quit,true);['wheel','gesturestart'].forEach(k=>fig.addEventListener(k,quit,{capture:true,passive:true}));")
    return t

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t)
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('refusing: give -o OUT')
    o = os.path.realpath(a.o)
    if o == os.path.realpath(TOWN) or o.startswith(os.path.realpath(TOWN) + os.sep):
        sys.exit('refusing: never write inside %s' % TOWN)
    open(o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', o)

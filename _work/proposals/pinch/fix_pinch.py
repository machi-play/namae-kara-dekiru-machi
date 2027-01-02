#!/usr/bin/env python3
"""[pinch] a trackpad pinch zooms the town as much as the fingers move.

Chrome, Edge and Firefox send a trackpad pinch as wheel events with ctrlKey set (deltaY = -100*ln(scale) per event). The app let those fall through
to OrbitControls, whose zoom is 0.95^(|deltaY|/100) per event, so a whole pinch moved the camera only a few per cent. Now the wheel listener zooms
them itself, about the spot under the fingers (zAim), within min/max distance. The plain wheel, the two-finger swipe and Safari's gesture events
are unchanged.

  python3 fix_pinch.py --check --src index.html                       only verify that every anchor is found exactly once; writes nothing
  python3 fix_pinch.py --variant N --src index.html -o OUT.html       write the patched app to OUT (never to the main app)

  --variant 0  the app unchanged (現在)
  --variant 1  Chromeのページ拡大と同じ: each event scales by exp(-deltaY/100), applied at once (1:1 with the fingers)
  --variant 2  Appleマップ風（速め）: exp(-deltaY/60), about 1.7x faster, through the app's usual zoom glide
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

A_CMT = "a trackpad's two-finger swipe slides the view, a pinch (ctrl) is the controls' zoom.\n"
A_WHEEL = ("zAim(e.clientX,e.clientY);if(e.ctrlKey||e.metaKey)return;\n"
           "    e.preventDefault();e.stopPropagation();if(wg.k++<3&&!wg.pad)wg.pad=padLike(e);")

CMT = {1: "a trackpad's two-finger swipe slides the view,\n"
          "     a pinch (a ctrl or ⌘ wheel, as Chrome, Edge and Firefox send it) zooms as the browser's own page zoom does: each event scales by exp(-deltaY/100) at once, about the spot under the fingers.\n",
       2: "a trackpad's two-finger swipe slides the view,\n"
          "     a pinch (a ctrl or ⌘ wheel, as Chrome, Edge and Firefox send it) zooms by exp(-deltaY/60), a little ahead of the fingers, gliding like the wheel, about the spot under them.\n"}

# the step of one pinch event, in e-folds of distance (line and page steps scaled as for the mouse wheel), at most .25 per event
LOGF = "THREE.MathUtils.clamp(e.deltaY*(e.deltaMode===1?33:e.deltaMode===2?400:1)/%s,-.25,.25)"
ZOOM = {1: "const d=camera.position.distanceTo(controls.target),nd=THREE.MathUtils.clamp(d*Math.exp(" + LOGF % 100 + "),controls.minDistance,controls.maxDistance);"
           "zoomTo=null;camera.position.sub(controls.target).setLength(nd).add(controls.target)",
        2: "dolly(Math.exp(" + LOGF % 60 + "))"}
VARIANTS = [0, 1, 2]


def wheel(z):
    return ("zAim(e.clientX,e.clientY);\n"
            "    e.preventDefault();e.stopPropagation();if(e.ctrlKey||e.metaKey){" + z + ";return}if(wg.k++<3&&!wg.pad)wg.pad=padLike(e);")


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen while it runs by window.__PNV (0 = the app as it is)."""
    if page:
        return [(A_WHEEL, "zAim(e.clientX,e.clientY);if((e.ctrlKey||e.metaKey)&&!window.__PNV)return;\n"
                          "    e.preventDefault();e.stopPropagation();if(e.ctrlKey||e.metaKey){if(window.__PNV===1){" + ZOOM[1] + "}else " + ZOOM[2] + ";return}"
                          "if(wg.k++<3&&!wg.pad)wg.pad=padLike(e);")]
    if variant == 0:
        return []
    return [(A_CMT, CMT[variant]), (A_WHEEL, wheel(ZOOM[variant]))]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc in (('comment', A_CMT), ('wheel', A_WHEEL)):
            n = src.count(anc)
            print('%-8s %d' % (name, n))
            bad |= n != 1
        if bad:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None or not a.out:
        ap.error('--variant N and -o OUT are required (or --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN) or os.path.realpath(a.out).startswith(os.path.dirname(MAIN) + os.sep):
        raise SystemExit('refusing to write the main app (%s)' % MAIN)
    out = apply(src, edits(a.variant))
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', a.out, len(out))


if __name__ == '__main__':
    main()

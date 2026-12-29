#!/usr/bin/env python3
"""[twonames] A town made from two names says so when its two districts are joined, and its sign names both people with ＆.

  1. The sign at the top left of the 3D view (#tn the town's name, #ts under it): for two people 「陽翔＆結愛 のまち」 (it was 「陽翔 と 結愛 のまち」),
     written as the one-person 「翔 のまち」 is: the name(s), a space, のまち.
  2. The 「できました」 badge (#done, the app's one short message, shown once the town is all there) gets one more line for two people, under
     「ができました」: 「陽翔のまちと結愛のまちがつながりました」, in the badge's own ink and lettering, coming in with 「ができました」 and going with the badge.

When it shows: the badge is the callback of R3.reveal, which runs only once the reveal is over. In the current main the bridge is there from the
start, so the line comes with the town. With fix_bridge3.py (variants 5 to 8) the reveal lasts until the bridge's show has ended
(RV.t<DUR+RV.M.brD), so the line comes when the bridge is done, with no hook in the bridge code; with reduced motion the bridge is there at once and so is
the line. Apply this script to the main file as it is, or to the output of fix_bridge3.py (any variant); the anchors are the same in both.

usage: fix_twonames.py --src IN -o OUT  |  --check --src IN   (OUT is required and may never be inside /home/user/name-town/;
       --check tries IN as it is and IN with each fix_bridge3.py variant applied first)"""
import argparse, os, sys
sys.path.insert(0, '/home/user/proposals/bridge3')
import fix_bridge3 as B
APP = '/home/user/name-town'

EDITS = [
    # the sign: both names joined by ＆, then のまち as for one person
    ("$('ts').textContent=T.two?`${T.A.n} と ${T.B.n} のまち`:",
     "$('ts').textContent=T.two?`${T.A.n}＆${T.B.n} のまち`:"),
    # the badge's line for two people
    ("<span class=\"sub\">ができました</span>${nn?",
     "<span class=\"sub\">ができました</span>${T.two?`<span class=\"cn\">${esc(T.A.n)}のまちと${esc(T.B.n)}のまちがつながりました</span>`:''}${nn?"),
    # its look: the badge's sub line, a little smaller, wrapping inside the badge if the names are long
    (".v5 .fd{display:inline-block;",
     ".v5 .cn{display:block;max-width:var(--fw);margin:2px auto 0;font-weight:700;font-size:clamp(13px,2.1cqw,16px);line-height:1.4;overflow-wrap:anywhere;color:#4d463c;text-shadow:0 0 8px #fff,0 0 2px #fff;animation:v5s 2.5s both}\n"
     ".v5 .fd{display:inline-block;"),
    ("「できました」 (ひかり文字): the town's name lights up letter by letter on a soft glow, a few sparkles (きらり) around it; sized to the 3D view (cqw) */",
     "「できました」 (ひかり文字): the town's name lights up letter by letter on a soft glow, a few sparkles (きらり) around it; sized to the 3D view (cqw); for two people a line (.cn) says their districts are joined [twonames] */"),
]


def apply(t):
    """each anchor must occur exactly once in the text as it stands when its edit is applied"""
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:80]))
        t = t.replace(a, b)
    return t


def refused(o):
    """why an output path may not be written (None if it may): none given, or inside the app's folder (the main file included)"""
    if not o:
        return 'refusing: give -o'
    out, app = os.path.realpath(o), os.path.realpath(APP)
    if out == app or out.startswith(app + os.sep):
        return 'refusing: never write inside ' + APP
    return None


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        apply(t)
        for v in B.V:
            apply(B.apply(t, v))
        print('check ok (as it is, and on top of fix_bridge3 variants %s)' % ', '.join(map(str, B.V)))
        sys.exit()
    why = refused(a.o)
    if why:
        sys.exit(why)
    open(a.o, 'w', encoding='utf8').write(apply(t))
    print('wrote', os.path.realpath(a.o))

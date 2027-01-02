#!/usr/bin/env python3
"""[mastjoin] the overhead line's masts: the steady arm starts inside the brace (「微妙に離れているかも」).

  python3 fix_mastjoin.py --src IN -o OUT      write the patched app (never under /home/user/name-town)
  python3 fix_mastjoin.py --src IN --check     only verify that the anchor occurs exactly once; writes nothing

What was wrong: every mast of the railway (on the station plot, on the land cells, on the bridge's piers) has a beam over the track
(y .494 to .506), a diagonal brace from the mast up into the beam, and a thin steady arm (1.5 mm) from the brace down to the contact wire.
The arm's upper end was put at y .4888, 6.2 mm short of the brace's end: 5 mm under the beam and about 1.5 mm clear of the brace's
underside, so it hung in the air beside the joint.
The fix: the arm starts on the brace's own axis line, 1 cm before the brace's end (y .493, just under the beam), so its end is inside
the brace (4 mm round) and nothing shows through; its lower end on the contact wire is unchanged. The brace itself already ends at the
beam's centre, inside it. One function (RFmast) draws the arm for all the masts, so one change covers them all; it does not depend on
fix_railbridge.py (the bridge's masts have a longer brace: the arm's end is inside it there too).
"""
import argparse, hashlib, pathlib, sys

A = "RFrod([mx,.4888,TZ-.1062],[mx,.4737,TZ-.0005],.0015,'#7d858f')};"
B = ("/* [mastjoin] the arm's upper end lies on the brace's axis, inside the brace (it was 1.5 mm clear of it, under the beam) */"
     "RFrod([mx,.493,TZ-.11],[mx,.4737,TZ-.0005],.0015,'#7d858f')};")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    t = pathlib.Path(a.src).read_text(encoding='utf8')
    print('src', a.src, 'md5', hashlib.md5(t.encode('utf8')).hexdigest())
    if t.count(A) != 1:
        sys.exit('anchor not exactly once (%d): %s' % (t.count(A), A[:60]))
    if a.check:
        print('check ok: 1 anchor, exactly once')
        return
    if not a.out:
        sys.exit('-o OUT needed')
    out = pathlib.Path(a.out).resolve()
    if str(out).startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    out.write_text(t.replace(A, B), encoding='utf8')
    print('wrote', out)


if __name__ == '__main__':
    main()

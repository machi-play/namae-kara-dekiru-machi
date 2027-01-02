#!/usr/bin/env python3
"""[demoout] how the demo card's 3D town (陽翔) leaves at the end of each round (user 12/15:
「説明（陽翔）の時だけど、３Dが消える時変な消え方する。全部引っ込んで消えるみたいな」).

Cause (main, line 188): before each round the fields fade out with
    .out .c1,.out .c2,.out .ibd,.out .ichips li,.out .ipic{animation:iout .35s ease forwards}
    @keyframes iout{from{opacity:1;max-width:5em}to{opacity:0;max-width:5em}}
The max-width:5em is meant for the typed name only (.c1/.c2, so it does not collapse while it fades), but the same keyframes run on the
month (.ibd), the chips and the picture (.ipic). For .35 s each of them is squeezed to 5em wide: the picture with the live island shrinks to a
small thumbnail, the chips fold into tall narrow pills, the month field narrows, and the steps below jump up and back down. That is the
"everything retracts and vanishes". It is CSS only; the 3D town itself does not move.

Every variant keeps max-width:5em for the typed name only, keeps the .35 s exit and the round timing (IH 3000 / IL 13500 / 350 ms gap),
and keeps the entry (irise at 3.8 s) as it is. Nothing changes size during the exit, so nothing below moves.
  --variant 0  the app unchanged (現在)
  --variant 1  one soft dissolve of every field and the picture, opacity only (reference: a slideshow's cross-dissolve)
  --variant 2  the fields dissolve; the picture sinks 14 px as it fades (reference: a stage lift lowering the set at a scene change)
  --variant 3  the fields dissolve; the picture first veils to the card's sky colour, then goes (reference: a film's fade to colour between scenes)

usage:
  python3 fix_demoout.py --variant N --src IN.html -o OUT.html     write the patched app (refuses to write into /home/user/name-town/)
  python3 fix_demoout.py --variant N --src IN.html --check         only verify every anchor is found exactly once; writes nothing
"""
import argparse, os, sys

A_KF = "@keyframes iout{from{opacity:1;max-width:5em}to{opacity:0;max-width:5em}}"
A_OUT = ".out .c1,.out .c2,.out .ibd,.out .ichips li,.out .ipic{animation:iout .35s ease forwards}"

# the name keeps its width while it fades; the rest only fade
B_BASE = (".out .c1,.out .c2{animation:iout .35s ease forwards}.out .ibd,.out .ichips li,.out .ipic{animation:ifade .35s ease forwards}")
KF_FADE = "@keyframes ifade{from{opacity:1}to{opacity:0}}"

VAR = {
    1: (B_BASE, A_KF + KF_FADE),
    2: (B_BASE + ".out .ipic{animation:isink .35s cubic-bezier(.4,0,.7,.6) forwards}",
        A_KF + KF_FADE + "@keyframes isink{from{opacity:1;transform:none}to{opacity:0;transform:translateY(14px)}}"),
    3: (B_BASE + ".out .ipic{animation:ifade .12s ease .23s both}.out .ipic::after{content:'';position:absolute;inset:0;background:#cfe7f6;pointer-events:none;animation:iveil .23s ease forwards}",
        A_KF + KF_FADE + "@keyframes iveil{from{opacity:0}to{opacity:1}}"),
}


def edits(v):
    if v == 0:
        return []
    out, kf = VAR[v]
    return [(A_OUT, out), (A_KF, kf)]


def apply(src, v):
    t = src
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {a[:80]}')
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--variant', type=int, default=1, choices=[0, 1, 2, 3])
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    t = apply(src, a.variant)
    if a.check:
        print(f'ok: variant {a.variant}, {len(edits(a.variant))} anchors each found exactly once')
        return
    if not a.out:
        ap.error('-o OUT is required (or use --check)')
    if os.path.realpath(a.out).startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write into /home/user/name-town/')
    open(a.out, 'w', encoding='utf-8').write(t)
    print('wrote', a.out, 'variant', a.variant)


if __name__ == '__main__':
    main()

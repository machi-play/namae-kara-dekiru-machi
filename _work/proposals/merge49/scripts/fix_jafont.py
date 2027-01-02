#!/usr/bin/env python3
"""[merge49 copy: the plaque anchor dropped, see EXACT] Make every sign/label font prefer Japanese fonts (so 花 etc. never fall to a Chinese default face).

One stack JF is defined at the top of the module script; every canvas font that ended in plain
sans-serif, and the three hand-written stacks (plaque, park sign, police car), use it.  Stacks that
start with a deliberate web font (Zen Maru Gothic: body, street-name sign, landmark label, opening;
Noto Sans JP: the city hall's cut letters) keep that font first and get JF as their fallback.
Left as they are: SFG (the house name sign, already Japanese-first) and the unused SFL/SFBR.

usage: fix_jafont.py [--check] [--src IN] [-o OUT]
"""
import argparse, os, re, sys

MAIN = '/home/user/name-town/index.html'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out.html')
# JF holds system fonts only: the page's web fonts ("Zen Maru Gothic", and "Noto Sans JP" which is
# loaded with just 市役所 and so hides an installed Noto Sans JP) would make the face depend on load timing.
JF = ('"Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic UI","Yu Gothic","YuGothic",Meiryo,'
      '"Noto Sans CJK JP","IPAGothic","IPAexGothic",sans-serif')

EXACT = [  # (old, new, count)
    ('<script type="module">\n',
     '<script type="module">\n/* sign and label lettering: Japanese fonts first (the default face can give Chinese letter shapes) */\n'
     "const JF='" + JF + "';\n", 1),
    ('font:500 16px/1.6 "Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif;',
     'font:500 16px/1.6 "Zen Maru Gothic","Hiragino Maru Gothic ProN",' + JF + ';', 1),
    ('''const HALLF='600 $px "Noto Sans JP","Hiragino Sans","Yu Gothic","IPAGothic",sans-serif',''',
     '''const HALLF=`600 $px "Noto Sans JP",${JF}`,''', 1),
    # [merge49 copy] the 扁額 plaque stack (2x) is gone since merge48's tunnelplaque made it a Mincho stack (Japanese-first already); its entry is dropped
    ('''g.font='bold 46px "Noto Sans JP","Hiragino Sans",sans-serif';''', 'g.font=`bold 46px ${JF}`;', 1),
    ('''x.font='bold 104px "Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic","Noto Sans JP","IPAGothic",sans-serif';''',
     'x.font=`bold 104px ${JF}`;', 1),
    ('''const SNF='"Zen Maru Gothic","Hiragino Kaku Gothic ProN","Hiragino Sans","Noto Sans JP","Yu Gothic",Meiryo,sans-serif';''',
     'const SNF=`"Zen Maru Gothic",${JF}`;', 1),
    ('''LF='"Zen Maru Gothic","Hiragino Kaku Gothic ProN","Hiragino Sans","Noto Sans JP",sans-serif',''',
     'LF=`"Zen Maru Gothic",${JF}`,', 1),
    ('''const FONT='"Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif',''',
     'const FONT=`"Zen Maru Gothic","Hiragino Maru Gothic ProN",${JF}`,', 1),
]
REGEX = [  # plain sans-serif in canvas fonts: 'bold 50px sans-serif' and `bold ${fs}px sans-serif`
    (r"'(bold \d+px) sans-serif'", r'`\1 ${JF}`', 9),
    (r"`(bold \$\{[^`{}]*\}px) sans-serif`", r'`\1 ${JF}`', 9),  # [merge49 copy] 8 -> 9: busstopsign 1 adds one more such font (the route sign), which jafont's rule covers too
]


def patch(h):
    if 'const JF=' in h:
        raise ValueError('already applied (const JF= found)')
    for o, n, k in EXACT:
        if h.count(o) != k:
            raise ValueError(f'anchor x{h.count(o)} (want {k}): {o[:70]}')
        h = h.replace(o, n)
    for p, r, k in REGEX:
        h, c = re.subn(p, r, h)
        if c != k:
            raise ValueError(f'regex x{c} (want {k}): {p}')
    rest = [m.start() for m in re.finditer(r'sans-serif', h)]
    # left: JF itself, the CSS body stack, SFG, SFL
    if len(rest) != 4:
        raise ValueError(f'sans-serif left x{len(rest)} (want 4)')
    return h


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true', help='only report whether the patch applies')
    a.add_argument('--src', default=MAIN)
    a.add_argument('-o', '--out', default=OUT)
    x = a.parse_args()
    h = open(x.src, encoding='utf8').read()
    try:
        n = patch(h)
    except ValueError as e:
        sys.exit(f'fix_jafont: {e}')
    if x.check:
        print('fix_jafont: applies cleanly to', x.src)
        return
    out = os.path.realpath(x.out)
    if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
        sys.exit('fix_jafont: refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf8').write(n)
    print(f'fix_jafont: wrote {out} ({len(h)} -> {len(n)} chars)')


if __name__ == '__main__':
    main()

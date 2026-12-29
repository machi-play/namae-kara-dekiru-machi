#!/usr/bin/env python3
"""[story] the town profile panel (まちのプロフィール): every table row on one line where it can be, and a story that is easier to read.

  python3 fix_story.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_story.py --check [--src index.html]                 only verify that every anchor is found exactly once (all variants); writes nothing

  --variant 1  rows 町の花・名物 removed (the story is the one place that names them), 季節 reason without the month
               (「秋（美咲の誕生月から）」); story unchanged, one block
  --variant 2  as 1, and the story breaks the line after each sentence (。), wording unchanged
  --variant 3  as 2, and shorter wordings for the rows that wrap on a phone:
               季節 「秋（美咲の誕生月）」「夏（ひまわりの季節）」「夏（花火の季節）」「冬（名前の「雪」）」, 時間 「夜（名前の「星」）」,
               two-person シンボル without the names (「観覧車・時計台」)
  --variant 4  as 2, layout only (no wording change): narrower gap after the row names, on a phone the row names at most 4 characters
               wide (「ふたつを／結ぶ橋」 takes two lines, so the value column is as wide as for one person), dd letter-spacing -.02em,
               and on a phone the card's side padding 22 → 16 px
  --variant 5  3 and 4 together (shorter wordings and the layout fit)

Every replacement is exact-once. Nothing touches the town's random stream.
"""
import argparse

VARIANTS = (1, 2, 3, 4, 5)
WORD = (3, 5)  # the shorter row wordings
FIT = (4, 5)  # the layout-only fit

# makeTown: why the season / the time of day
A_SWHY = "  const sWhy=sH?`名前の「${sH.src}」から`:sAlt?(sAlt[0]==='flk'?`名前の花（${FLN[flk]}）の季節から`:`名前の「${fwH.src}」（夏祭りの花火）から`):A.b?`${A.n}の誕生月（${A.m}月）から`:'名前の響きから';\n"
A_TWHY = "if(tH){time=tH.e[4].time;tWhy=`名前の「${tH.src}」から`}"
# apply(): the flower, the rows, the story
A_FLOWER = "  const flower=T.two?`${FLOWERS[T.A.m-1]}と${FLOWERS[T.B.m-1]}`:FLOWERS[T.A.m-1];\n"
A_ROWS = "['シンボル',sym],['町の花',flower],['名物',T.food],"
A_STORY0 = "  $('story').textContent=ms+(T.two\n"
A_STORY1 = "町の花は${FLOWERS[T.A.m-1]}、名物は${T.food}。`);\n"
# the story's style
A_CSS = ".story{font-size:17px;line-height:1.8;border-top:1px solid var(--line);padding-top:14px;margin:0 0 14px}\n"

SWHY = {1: "  const sWhy=sH?`名前の「${sH.src}」から`:sAlt?(sAlt[0]==='flk'?`名前の花（${FLN[flk]}）の季節から`:`名前の「${fwH.src}」（夏祭りの花火）から`):A.b?`${A.n}の誕生月から`:'名前の響きから';\n",
        3: "  const sWhy=sH?`名前の「${sH.src}」`:sAlt?(sAlt[0]==='flk'?`${FLN[flk]}の季節`:'花火の季節'):A.b?`${A.n}の誕生月`:'名前の響き';\n"}
TWHY3 = "if(tH){time=tH.e[4].time;tWhy=`名前の「${tH.src}」`}"
SYM3 = "['シンボル',T.two?`${T.A.lm.n}・${T.B.lm.n}`:sym],"
BR = ".replace(/。(?=.)/g,'。\\n')"
CSS_BR = "white-space:pre-line;"
CSS_FIT = "#prof{column-gap:12px}#prof dd{letter-spacing:-.02em}@media(max-width:600px){#pcard{padding-inline:16px}#prof dt{white-space:normal;max-width:4em}}"


def edits(variant):
    if variant == 0:
        return []
    out = [(A_SWHY, SWHY[3 if variant in WORD else 1]),
           (A_FLOWER, ""),
           (A_ROWS, SYM3 if variant in WORD else "['シンボル',sym],"),
           # the flower now lives only in the story: worked out right there, and both kinds of town use it
           (A_STORY0, A_FLOWER + "  $('story').textContent=" + ("(" if variant >= 2 else "") + "ms+(T.two\n"),
           (A_STORY1, "町の花は${flower}、名物は${T.food}。`)" + (")" + BR if variant >= 2 else "") + ";\n")]
    if variant in WORD:
        out.append((A_TWHY, TWHY3))
    if variant >= 2:
        out.append((A_CSS, A_CSS.replace('line-height:1.8;', 'line-height:1.8;' + CSS_BR) + (CSS_FIT + "\n" if variant in FIT else "")))
    return out


def page_edits():
    """every variant in one file, chosen at run time by window.__STV (0 = the app as it is); used by build_page.py"""
    V = "window.__STV"
    W = "[3,5].includes(" + V + ")"
    s0 = A_SWHY.strip().rstrip(';')[len('const sWhy='):]
    s1 = SWHY[1].strip().rstrip(';')[len('const sWhy='):]
    s3 = SWHY[3].strip().rstrip(';')[len('const sWhy='):]
    return [(A_SWHY, f"  const sWhy={W}?{s3}:{V}?{s1}:{s0};\n"),
            (A_TWHY, "if(tH){time=tH.e[4].time;tWhy=" + W + "?`名前の「${tH.src}」`:`名前の「${tH.src}」から`}"),
            (A_ROWS, "['シンボル'," + W + "&&T.two?`${T.A.lm.n}・${T.B.lm.n}`:sym],..." + "(" + V + "?[]:[['町の花',flower],['名物',T.food]]),"),
            (A_STORY0, "  $('story').textContent=(" + V + ">=2?s=>s" + BR + ":s=>s)(ms+(T.two\n"),
            (A_STORY1, "町の花は${flower}、名物は${T.food}。`));\n"),
            (A_CSS, ','.join(f'body.stv{v} .story' for v in (2, 3, 4, 5)) + "{" + CSS_BR + "}" + ''.join(CSS_FIT.replace('#prof', f'body.stv{v} #prof').replace('#pcard', f'body.stv{v} #pcard') for v in FIT) + "\n" + A_CSS)]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {a[:80]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=(0,) + VARIANTS, default=2)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in VARIANTS:
            apply(src, edits(v))
        print('check ok: every anchor found exactly once (variants %s)' % ', '.join(map(str, VARIANTS)))
        return
    out = apply(src, edits(a.variant))
    open(a.out or a.src, 'w', encoding='utf-8').write(out)
    print('wrote', a.out or a.src, 'variant', a.variant)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""[rainbow] where the rainbow of a 虹・七・雨かんむり day stands round the floating island (the look is the same soft picture-book band in every variant: one bow, no secondary).

  python3 fix_rainbow.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_rainbow.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在: the 42° sky bow, out of the first view)
  --variant 1  島をまたぐ虹: a bow over the whole island, feet just past its corners
  --variant 2  島のうしろの空: a large bow behind the island, feet fading into the haze below it
  --variant 3  水しぶきの小さな虹: a small bow in the spray over the town's sea or river
  --variant 4  島をかこむ丸い虹: a whole circle round the island, as seen from a plane
  --variant 5  空の虹（物理どおり）: the current 42° placement in the new look (for comparison)
  variants 1–5 face the eye (they turn or move with the camera); 6–8 are fixed in the world: set down once, they turn with the island when the town is turned,
  facing the first view; only their strength follows the eye (a flat bow fades out seen edge-on, from the side or from straight above)
  --variant 6  島をまたぐ虹（固定）: the bow of 1, standing for good across the island's diagonal that faces the first view
  --variant 7  島のうしろの空（固定）: the bow of 2, standing for good beyond the far corner of the first view (fades out seen from behind)
  --variant 8  水しぶきの小さな虹（固定）: a small fixed bow over the town's sea or river; a town without one gets 6

Every replacement is exact-once. Nothing here draws from the town's random stream, so every town lays out as before. The day/evening/night gating is unchanged.
"""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__))
SRC = lambda f: open(os.path.join(D, 'src', f), encoding='utf-8').read()
A_BOW = open(os.path.join(D, 'src', 'anchor.txt'), encoding='utf-8').read()
VARIANTS = [0, 1, 2, 3, 4, 5, 6, 7, 8]
# the source pieces of each variant after common.js (the last one closes the block)
PARTS = {k: [f'v{k}.js'] for k in VARIANTS[1:]}
PARTS.update({6: ['fixed.js', 'span.js', 'v6.js'], 7: ['fixed.js', 'v7.js'], 8: ['fixed.js', 'span.js', 'v8.js']})
CARDS = [
  [0, '現在', '空に42°の虹。島を見下ろす最初の視点では画面の外で、カメラを低くしたときだけ見える', '実際の虹の位置（太陽と反対側・42°）'],
  [1, '島をまたぐ虹', '島のまん中を通って、左右の角のすぐ外まで大きくかかる。建物や木より必ず高く、いつも正面を向く', '絵本の「虹の橋」・虹が町をまたぐ写真'],
  [2, '島のうしろの空', '島の向こうの空に大きく立ち、足もとは島の横を下りて下のもやに消える', '浮島・天空の城の絵本の背景の虹'],
  [3, '水しぶきの小さな虹', '町の海や川の上、水しぶきの中に小さな虹。足もとは水面に溶ける（水がない町は砂浜や広場の上）', '滝・噴水・波しぶきにかかる小さな虹（華厳の滝、ナイアガラ）'],
  [4, '島をかこむ丸い虹', '島のうしろに丸い虹の輪。下半分は島の下の空にかかる', '飛行機や山頂から見下ろす円い虹（全円の虹）'],
  [5, '空の虹（物理どおり）', '現在と同じ42°の位置に、新しいやわらかい描き方で（比較用）', '実際の虹（太陽と反対側・42°）'],
  [6, '島をまたぐ虹（固定）', '1の虹を、最初の視点に向けて島の対角線の上に置いたまま。回すと島といっしょに回り、真横や真上から見ると薄く消える', '町をまたぐ虹の写真・絵本の「虹の橋」'],
  [7, '島のうしろの空（固定）', '2の虹を、最初の視点から見て島の向こうに置いたまま。回すと島といっしょに回り、裏側からは見えない（本物の虹も太陽を背にしたときだけ見える）', '浮島・天空の城の絵本の背景の虹'],
  [8, '水しぶきの小さな虹（固定）', '町の海や川の上に小さな虹を置いたまま。回すと島といっしょに回る。水がない町は6と同じ', '滝・噴水にかかる小さな虹（華厳の滝、ナイアガラ）'],
]


def body(k):
    return ''.join(SRC(f) for f in PARTS[k])


def edits(variant, page=None):
    """(anchor, replacement) pairs. page=[k, ...]: those variants in one file, chosen at build time by window.__RBV (0 = the app as it is)."""
    common = SRC('common.js')
    if page:
        sw = ''.join(f"      {'if' if i == 0 else 'else if'}(RBV==={k}){{\n" + body(k).rstrip('\n')[:-1] + "\n      }\n" for i, k in enumerate(page)) + "      }\n"
        return [(A_BOW, "    const RBV=window.__RBV|0;if(!RBV){\n" + A_BOW + "    }else{\n" + common + sw + "    }\n")]
    if variant == 0:
        return []
    return [(A_BOW, common + body(variant))]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {a[:100]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    if a.check:
        n = s.count(A_BOW)
        print(('ok' if n == 1 else 'FAIL') + f': rainbow anchor found {n}x')
        sys.exit(0 if n == 1 else 1)
    if a.variant is None:
        ap.error('--variant N or --check')
    out = apply(s, edits(a.variant))
    open(a.out or a.src, 'w', encoding='utf-8').write(out)
    print(f'variant {a.variant} written to {a.out or a.src}')


if __name__ == '__main__':
    main()

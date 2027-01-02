#!/usr/bin/env python3
"""[autumnbirds] 秋の鳥がよく分からない (user remark 12/11).

Cause: in an inland autumn town from October on (and in an autumn named by a character) the 空をわたる鳥 are the winter sparrows: a mid-brown
(#7a5638) body on the swallow's long swept wings. Against the straw-coloured autumn grass and the orange evening light the brown hardly shows, the
shape is neither a sparrow nor a swallow (at the usual distance it reads as a brown hawk or a pterosaur), and the birds circle low among the
buildings, so they are mostly seen against the ground. September keeps its swallows, the sea keeps its gulls, and winter keeps its sparrows.

  python3 fix_autumnbirds.py --src index.html -o OUT [--variant N]   write the patched app to OUT (--src and -o both required; refuses to write the main app)
  python3 fix_autumnbirds.py --check --src index.html [--variant N]   only verify that every anchor is found exactly once; writes nothing

Variants (autumn inland, October-November or an autumn named by a character; everything else unchanged):
  1 (default) 雁行: seven マガン in an uneven V cross the whole sky high over the island, one straight pass after another on a new heading,
    slow deep beats; grey-brown with a long dark neck, a white blaze and a pink-orange bill
  2 ムクドリの群れ: fourteen starlings in a loose, breathing flock wheeling round over the town, flap-flap-glide; dark grey-brown,
    blackish head with white cheeks, orange bill, small star-shaped wings
  3 夕焼けのカラス: in the evening four ハシブトガラス (glossy black, fingered wing tips, fan tail) cross the sky going home in a loose straggle;
    in the morning and the day the 雁行 of variant 1
"""
import argparse, hashlib, os, sys

D = os.path.dirname(os.path.abspath(__file__)) + '/'
MAIN = os.path.realpath('/home/user/name-town/index.html')
CARDS = [[0, '現在', '10〜11月の内陸の秋は茶色のスズメ（ツバメ形の長い翼）が低く回る。枯れ草色の地面と夕方の光に溶ける', ''],
         [1, '雁行（マガン）', '灰褐色のマガン7羽が「く」の字に並び、島の上空をゆっくり羽ばたきながら一直線に横切る。毎回ちがう向き', 'マガンの雁行（秋の渡り、宮城・伊豆沼の飛来）'],
         [2, 'ムクドリの群れ', '黒っぽいムクドリ14羽がひとかたまりで町の上を回る。白いほお・オレンジのくちばし・三角の翼、はばたいて滑空', 'ムクドリの群飛（秋の刈田とねぐら入り前の群れ）'],
         [3, '夕焼けのカラス', '夕方は黒いハシブトガラス4羽が指のような翼先で空を横切って帰る。朝・昼は1の雁行', '童謡「夕焼け小焼け」のねぐらへ帰るカラス']]

DOC = {1: 'seven マガン crossing in a V (雁行)', 2: 'a wheeling flock of ムクドリ', 3: 'the 雁行 of マガン by day, ハシブトガラス going home in the evening'}


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file for the test page, chosen when a town is built by window.__ABV (0 = the app as it is)."""
    js = JS_EMBED
    if page:
        js = js.replace('__AV__', 'window.__ABV|0').replace('__KIND_DOC__', 'the variant chosen on the test page')
        cond = "&&(window.__ABV|0)>0"
    else:
        js = js.replace('__AV__', str(variant)).replace('__KIND_DOC__', DOC[variant])
        cond = ''
    return [
        ("""      const swal=T.mon?T.mon>=4&&T.mon<=9:T.season==='春'||T.season==='夏';""",
         """      const swal=T.mon?T.mon>=4&&T.mon<=9:T.season==='春'||T.season==='夏';
      /* [autumnbirds] an inland autumn without swallows has its own autumn birds (below) instead of the sparrows */const aut=T.season==='秋'&&!swal&&!L.all.some(c=>c.t==='sea')""" + cond + ';'),
        ("nS=seaC.length?0:5;", "nS=seaC.length||aut?0:5;"),
        ("""      if(reduce.matches)anim.push(()=>{});/* the birds keep flying""", js + """      if(reduce.matches)anim.push(()=>{});/* the birds keep flying"""),
    ]


JS_EMBED = r'''__JS__'''


def apply(src, variant, page=False):
    h = src
    for old, new in edits(variant, page):
        n = h.count(old)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {old[:90]!r}')
        h = h.replace(old, new)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=[1, 2, 3])
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    out = apply(src, a.variant)
    if a.check:
        print(f'OK variant {a.variant}: {len(edits(a.variant))} anchors, each found once in {a.src} (md5 {hashlib.md5(src.encode()).hexdigest()})')
        return
    if not a.out:
        sys.exit('need -o OUT (or --check)')
    if os.path.realpath(a.out) == MAIN:
        sys.exit('refusing to write the main app; write to a copy')
    open(a.out, 'w', encoding='utf-8').write(out)
    print(f'wrote {a.out} (variant {a.variant})')


if __name__ == '__main__':
    main()

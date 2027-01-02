#!/usr/bin/env python3
"""[opsun] オープニング「なまえがふってくる」の太陽と鳥（と雲）の最後の位置を、地平線からの高さで決める。

  python3 fix_opsun.py --variant N -o OUT [--src index.html]   パッチを当てたアプリを OUT に書く（OUT は必須。元ファイルは上書きしない）
  python3 fix_opsun.py --check [--src index.html]              すべてのアンカーが1回ずつあるかだけ確かめる（何も書かない）

今は太陽 y=H*.20・鳥 y=H*.19（画面の高さの割合）なので、縦長の画面ほど空が高くなり、太陽と鳥が地平線（H*.62）から遠く離れる。
ここでは「空の枠」 sky = min(地平線までの高さ, 幅×K) を作り、太陽・鳥・雲をその枠の中で地平線から測って置く。
横長・iPad では sky = 地平線までの高さ（今と同じ）になるので、デスクトップはそのまま（案2・3は鳥/太陽の高さ自体を変える）。
陽・翔が落ちてくる着地点も、今と同じ割合（太陽と地平線の間の 8/21、鳥は 19/43）で最後の位置から測るので、「落ちてきて、空にのぼる」はそのまま。
形・色・タイミング・文字は変えない。位置の式だけ。すべて exact-once。
"""
import argparse, sys

# variant: K (空の枠＝幅の何倍まで), HS/HB (太陽/鳥：枠の何割だけ地平線より上), SX/BX (縦画面の x：幅の割合), CL (雲：1=今のまま, 0=枠に合わせる)
VARIANTS = {
    0: None,
    1: dict(K='.9', HS='21/31', HB='43/62', SX='.32', BX='.62', CL='.5', name='横長と同じ間合い'),
    2: dict(K='.9', HS='2/3', HB='.4', SX='.3', BX='.62', CL='.5', name='三分割の対角線'),
    3: dict(K='.9', HS='.56', HB='.66', SX='.3', BX='.62', CL='.5', name='低い朝の太陽'),
    4: dict(K='1.1', HS='21/31', HB='43/62', SX='.32', BX='.68', CL='.5', name='少しだけ下げる'),
}

A_GY = "u=S/100,gy=H*.62;"
N_GY = ("u=S/100,gy=H*.62,\n      /* [opsun] the sky the sun, the bird and the clouds sit in: up from the horizon, at most {K} of the width, so a tall phone does not leave them\n"
        "         far up in an empty sky (wide screens and tablets: the whole sky, as before); SY/BY where the sun and the bird end up */\n"
        "      sky=Math.min(gy,S*{K}),SY=gy-sky*{HS},BY=gy-sky*{HB};")
A_C = "cloud(W*k.x+dx*(i%2?-1:1),H*k.y,S*.15*k.s)"
N_C = "cloud(W*k.x+dx*(i%2?-1:1),gy-(gy-H*k.y)*({CL}+(1-{CL})*sky/gy),S*.15*k.s)"
A_S1 = "x1=land?W/2-.18*S:W*.32,y1=lerp(-fs,H*.36,f1)"
N_S1 = "x1=land?W/2-.18*S:W*{SX},y1=lerp(-fs,SY+(gy-SY)*8/21,f1)"
A_S2 = "sunY=lerp(y1,H*.2,rise)"
N_S2 = "sunY=lerp(y1,SY,rise)"
A_B1 = "x2=land?W/2+.18*S:W*.68,y2=lerp(-fs,H*.38,f2)"
N_B1 = "x2=land?W/2+.18*S:W*{BX},y2=lerp(-fs,BY+(gy-BY)*19/43,f2)"
A_B2 = "by=lerp(y2,H*.19,fl)"
N_B2 = "by=lerp(y2,BY,fl)"

PAIRS = [(A_GY, N_GY), (A_C, N_C), (A_S1, N_S1), (A_S2, N_S2), (A_B1, N_B1), (A_B2, N_B2)]
ALL = [a for a, _ in PAIRS]


def edits(variant, params=None):
    """params: a dict of JS expressions (the test page passes window.__OSP fields); otherwise the variant's numbers"""
    p = params or VARIANTS[variant]
    if p is None:
        return []
    out = []
    for a, n in PAIRS:
        if a == A_C and params is None and p['CL'] == '1':
            continue
        b = n
        for k in ('K', 'HS', 'HB', 'SX', 'BX', 'CL'):
            b = b.replace('{' + k + '}', p[k])
        out.append((a, b))
    return out


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (want 1): {a[:90]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('--variant', type=int, choices=sorted(VARIANTS))
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = [(x[:70], src.count(x)) for x in ALL if src.count(x) != 1]
        if not bad:
            for v in VARIANTS:
                apply(src, edits(v))
        print('check: all anchors exactly once' if not bad else f'check FAILED: {bad}')
        sys.exit(1 if bad else 0)
    if a.variant is None or not a.out:
        ap.error('--variant N -o OUT, or --check')
    out = apply(src, edits(a.variant))
    open(a.out, 'w', encoding='utf-8').write(out)
    print(f'variant {a.variant}: {len(edits(a.variant))} edits -> {a.out}')


if __name__ == '__main__':
    main()

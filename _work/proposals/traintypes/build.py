#!/usr/bin/env python3
"""Build the test page traintypes/page from main (which has the opening doors, traindoor variant 2, since merge48):
v0 = main as it is (the current train only); v1..v6 = + fix_traintypes.py --types <one candidate> (that candidate comes first, then the current train, in turn);
v7 = + fix_traintypes.py --types ltd,com (the suggested pair: current, 特急, current, 通勤 ...). Each with the auto-build snippet before </body>,
plus index.html with the cards (towns with a station)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
PAGES = [None, 'ltd', 'com', 'loc', 'kan', 'dmu', 'ngt', 'ltd,com']

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, ty in enumerate(PAGES):
        if ty:
            subprocess.run([sys.executable, H / 'fix_traintypes.py', '--types', ty, '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', ty, len(t))

NEXT = 'このページでは、つぎに来る電車がこれで、そのあとは今の電車とかわるがわるやってくる。'
C = [["v0", "0 現在", "いつも同じ電車（クリーム色と赤の3両）がやってくる。ドアは案2（片開きのドアと赤いランプ）"],
     ["v1", "候補1 特急電車", "白い車体に紺色の窓の帯と赤い線。先頭は丸く長くのびて、運転席の窓がぐるりと回りこむ。3両で、ドアは1両に1つ。" + NEXT + "参考：特急用の電車の流線形の先頭"],
     ["v2", "候補2 通勤電車", "ぎん色のステンレスの車体に青緑の帯。顔は平らで黒く、大きな窓。3両で、ドアは1両に3つ。" + NEXT + "参考：都市の通勤電車"],
     ["v3", "候補3 ローカル線の電車", "上が白、下が水色の2両の電車。顔は平らで、窓が3つならぶ。" + NEXT + "参考：地方の線を走る短い電車"],
     ["v4", "候補4 観光列車", "こい赤色に金色の線。たて長の大きな窓で、先頭も大きなガラス。2両。" + NEXT + "参考：けしきを楽しむ観光列車"],
     ["v5", "候補5 ディーゼルカー", "アイボリーに緑の帯の1両だけの車両。パンタグラフはなく、屋根にエンジンのえんとつ。" + NEXT + "参考：地方の線のディーゼルカー"],
     ["v6", "候補6 夜行列車", "こい青色に白い線が3本。小さな窓がならび、先頭には丸いマーク。3両。" + NEXT + "参考：夜どおし走る寝台列車"],
     ["v7", "案1 2種類がくわわる（特急と通勤）", "今の電車に、2種類の電車がくわわって、かわるがわるやってくる（今の電車→特急→今の電車→通勤…。どちらが先かは町ごとに決まる）。参考：町の駅にいろいろな電車が来る様子"]]
S = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>駅にやってくる電車の種類：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')

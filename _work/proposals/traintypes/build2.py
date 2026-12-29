#!/usr/bin/env python3
"""Build the test page traintypes/page2 from main: the express in the town's taste (ltdA/B/C), the first express (ltd) with its doors fixed, the commuter train (adopted)
with each new express, and the night lift (--nightface) on every page but v0.
v0 = main as it is; v1 = + the first express (ltd); v2..v4 = + one new express (it comes first, then the current train, in turn);
v5..v7 = + the commuter train and one new express (current, commuter, current, express ...); v8 = main + the night lift only.
Each with the auto-build snippet before </body>, plus index.html with the cards (the towns of page/, with a station)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page2'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
PAGES = [None, 'ltd', 'ltdA', 'ltdB', 'ltdC', 'com,ltdA', 'com,ltdB', 'com,ltdC', '']

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, ty in enumerate(PAGES):
        if ty is None:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        else:
            subprocess.run([sys.executable, H / 'fix_traintypes.py', '--nightface', '--types', ty, '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', ty, len(t))

NEXT = 'このページでは、つぎに来る電車がこれで、そのあとは今の電車とかわるがわるやってくる。駅にとまると、ドアが開く。'
NIGHT = '夜は、電車の色がくらくなりすぎないように、少し明るく見える。'
PAIR = 'このページでは、今の電車→通勤電車→今の電車→特急…の順に、かわるがわるやってくる（どちらが先かは町ごとに決まる）。'
C = [["v0", "0 現在", "いつも同じ電車（クリーム色と赤の、みっつの車両）がやってくる。夜は電車がかなりくらく見える。"],
     ["v1", "前の特急", "白い車体に紺色の窓の帯と赤い線。先頭は長くのびて、運転席の窓がぐるりと回りこむ。前は駅でドアが開かなかったのを直した。" + NEXT + NIGHT + "参考：特急用の電車の流線形の先頭"],
     ["v2", "特急A クリーム色と赤だいだい", "クリーム色の車体に、やさしい赤だいだいの帯。屋根はあたたかい灰色。先頭はまるく、前の特急より短め。窓は先頭の前から横へ回りこむ。みっつの車両で、ドアは車両ごとにひとつ。" + NEXT + NIGHT + "参考：昔の特急電車のクリーム色に赤の帯"],
     ["v3", "特急B 空色と白", "白い車体に、空色の窓まわりと青い線。屋根はうすい灰色。先頭はまるくて、少しすっきり細め。みっつの車両で、ドアは車両ごとにひとつ。" + NEXT + NIGHT + "参考：海ぞいを走るリゾート特急"],
     ["v4", "特急C 黄色と白", "下がやわらかい黄色、上が白で、そのあいだに茶色の線。屋根はあたたかい灰色。先頭はまるい。みっつの車両で、ドアは車両ごとにひとつ。" + NEXT + NIGHT + "参考：山の観光地へ向かう特急"],
     ["v5", "案 通勤＋特急A", "今の電車に、通勤電車と特急A（クリーム色と赤だいだい）がくわわる。" + PAIR + NIGHT + "参考：町の駅にいろいろな電車が来る様子"],
     ["v6", "案 通勤＋特急B", "今の電車に、通勤電車と特急B（空色と白）がくわわる。" + PAIR + NIGHT + "参考：町の駅にいろいろな電車が来る様子"],
     ["v7", "案 通勤＋特急C", "今の電車に、通勤電車と特急C（黄色と白）がくわわる。" + PAIR + NIGHT + "参考：町の駅にいろいろな電車が来る様子"],
     ["v8", "夜の明るさだけ", "電車は今のまま。夜だけ、電車の色と帯が、まわりの家と同じくらいに見えるように少し明るくした。参考：夜の駅で、ホームのあかりに照らされた電車"]]
S = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>駅にやってくる特急：比べる</title>'), ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')

#!/usr/bin/env python3
"""Build the test page winterstadium/page: v0 = main as it is, v1..v4 = main + fix_winterstadium.py --variant N (the stadium in winter);
each with the auto-build snippet before </body>, plus index.html with the cards (winter stadium towns, and one summer town where nothing changes)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(5):
        if k:
            subprocess.run([sys.executable, H / 'fix_winterstadium.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "冬も芝が緑のままで、客席にも雪がない"],
     ["v1", "冬だけドーム", "冬のあいだだけ、白い膜の屋根をふくらませてスタジアムをおおう。屋根の上には雪がつもり、夜は屋根のふちの窓に中の明かりがもれる。照明塔は冬は消えている。参考：東京ドームの空気でふくらませた屋根、札幌ドーム"],
     ["v2", "開閉式の屋根（冬は閉じる）", "冬は金属の屋根を閉じる。左右ふたつの屋根がまん中で合わさり、つなぎ目の線が見える。屋根の上には雪がつもる。照明塔は冬は消えている。参考：大分のスタジアムの開く屋根、豊田スタジアム"],
     ["v3", "雪のスタジアム", "屋根はなし。ピッチは雪でまっ白になり、白線がうっすら見える。客席の段とトラックにも雪がつもる。参考：冬の札幌や東北のサッカー場"],
     ["v4", "冬芝の手入れ", "冬の芝は休んでいて、くすんだ緑と茶色のまじった色になる。客席には、うっすら雪。参考：冬枯れの芝のグラウンド"]]
S = json.loads((H / 'work' / 'S.json').read_text(encoding='utf8'))
idx = (L / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>冬のスタジアム：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')

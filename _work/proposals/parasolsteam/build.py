#!/usr/bin/env python3
"""Build the test page parasolsteam/page: v0 = main as it is, v1 = fix_parasolsteam.py --only parasol, v2 = --only steam, v3 = both;
each with the auto-build snippet before </body>, plus index.html with the cards (starts on 0 現在)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
PARTS = [None, 'parasol', 'steam', 'parasol,steam']

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, e in enumerate(PARTS):
        if e:
            subprocess.run([sys.executable, H / 'fix_parasolsteam.py', '--only', e, '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', e, len(t))

C = [["v0", "0 現在", "夜の砂浜にパラソルが開いたまま。冬の露天風呂は湯気が見えず、お湯が氷の色"],
     ["v1", "パラソル", "パラソルは昼だけ。夕方と夜、朝早くは片づけて、砂浜には何もない。参考：海水浴場は夕方にパラソルを片づける"],
     ["v2", "湯気とお湯", "冬は湯けむりを多く、大きく、高く。少し灰色がかった白で、下のほうは濃く、雪の白の前でも見える。お湯は乳白色がかった緑の温泉の色で、雪がつもらない。足湯も同じお湯。参考：雪見風呂（冬の露天風呂の湯けむり）"],
     ["v3", "両方", "パラソルの片づけと、湯気とお湯の直しを両方入れる。参考：海水浴場の夕方の片づけ、雪見風呂"]]
S = [["夏の夜の浜（海月）", "海月", "2000-07-15"], ["冬の温泉（泉）", "泉", "2000-01-15"], ["冬の夜の温泉（泉夜）", "泉夜", "2000-01-15"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>夜のパラソルと冬の湯けむり：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')

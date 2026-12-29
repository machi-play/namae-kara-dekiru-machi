#!/usr/bin/env python3
"""Build the test page nemoappear/page: v0 = main as it is, v1..v3 = main + fix_nemoappear.py --variant N;
each with the auto-build snippet before </body>, plus index.html with the cards (spring towns that have the nemophila hill)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in range(4):
        if k:
            subprocess.run([sys.executable, H / 'fix_nemoappear.py', '--variant', str(k), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "ネモフィラの花が、下からせり上がるように出てくる"],
     ["v1", "案 咲きひろがる", "丘は地面といっしょに最初からある。花はそれぞれの場所で、少しずつずれて、小さなつぼみから開くように咲いていく。参考：花が咲くタイムラプス"],
     ["v2", "案 ほかの花畑と同じ", "丘は地面といっしょに最初からある。花はほかの花畑と同じように、その場でいっせいに大きくなる。参考：チューリップやコスモスの花畑の出かた"],
     ["v3", "案 丘の上から", "丘は地面といっしょに最初からある。花は丘のてっぺんから、ふもとへ向かって、青い色が広がるように咲いていく。参考：ひたち海浜公園「みはらしの丘」が青くそまっていくようす"]]
S = [["花浜（花子・春）", "花子", "2000-04-10"], ["桜村（桜・春）", "桜", "2000-04-10"], ["春台（春香・春）", "春香", "2000-04-12"]]
idx = (H.parent / 'landing' / 'pk5' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>踊り場の先の終わり方：比べる</title>', '<title>ネモフィラの丘の出かた：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')

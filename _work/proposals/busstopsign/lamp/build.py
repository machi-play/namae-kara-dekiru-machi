#!/usr/bin/env python3
"""Build the test page busstopsign/lamp/page: v0 = main as it is, v1..v3 = main + fix_shelterlamp.py --variant N; each with the auto-build
snippet before </body>, plus index.html with the cards (the switcher of landing/pk/page/index.html)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
VARIANTS = [0, 1, 2, 3]

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for v in VARIANTS:
        subprocess.run([sys.executable, H / 'fix_shelterlamp.py', '--variant', str(v), '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "バス停の上屋と自転車置き場の屋根の下には、あかりがない。道の街灯は屋根より高く、屋根の前にある"],
     ["v1", "屋根の下のあかり", "上屋と自転車置き場の屋根の裏に、細い照明をつける。夕方と夜は、ベンチや自転車のまわりが明るくなる。参考：バス停の上屋やサイクルポートの屋根裏の照明"],
     ["v2", "低い歩道の街灯", "上屋のはしと自転車置き場の前のかどに、背の低い街灯を立てる。灯りは屋根のすぐ外にあって、ベンチや自転車の前を照らす。参考：歩道や公園の、背の低い歩道灯"],
     ["v3", "ソーラーのあかり", "屋根の上に小さな太陽光パネルをのせ、屋根の下に小さなあかりをつける。参考：いなかのバス停や小さな駐輪場の、ソーラー式の照明"]]
S = [["翔斗（夜）", "翔斗", "2000-11-01"], ["和希（冬の夜）", "和希", "2000-01-01"], ["一斗（夕方）", "一斗", "2000-11-01"], ["誠陽（昼）", "誠陽", "2000-05-01"]]
idx = (H.parent.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>バス停と自転車置き場のあかり：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')

#!/usr/bin/env python3
"""Build the test page pk3/page: v0 = 直しA as it is (main + fix_wallcap.py + fix_landing.py --variant 1 --fill A),
v1..v3 = the same with --end wing / pier / flush given to both scripts; each with the auto-build snippet before </body>,
plus index.html with the cards (starts on 井郎, where the wall's end beside the lower plot shows at the flight's foot)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
ENDS = [None, 'wing', 'pier', 'flush']

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, e in enumerate(ENDS):
        x = ['--end', e] if e else []
        subprocess.run([sys.executable, L / 'fix_wallcap.py', *x, '--src', MAIN, '-o', T / 'w.html'], check=True, capture_output=True)
        subprocess.run([sys.executable, L / 'fix_landing.py', '--variant', '1', '--fill', 'A', *x, '--src', T / 'w.html', '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', e, len(t))

C = [["v0", "0 現在", "直しAのまま。階段の下の端で、擁壁の笠石が箱のように止まり、となりの低い土地の側の土手のふちが、その横で低く先まで出ている"],
     ["v1", "案1 袖壁", "擁壁が角で折れて、土手のふちに沿って少しだけ横へ続く。笠石も角で回る。参考：道ぞいの擁壁が、となりの低い土地との境で横に折れて続く「袖壁」"],
     ["v2", "案2 親柱", "擁壁の端に、笠石より少し高い四角い石の柱を立てて、笠石と土手のふちの端をまとめておさめる。参考：石塀や階段の端に立つ親柱・門柱"],
     ["v3", "案3 端をそろえる", "擁壁と笠石を、土手のふちの線まで少しのばして、端を土手の角にそろえる。参考：土手の肩で切りそろえて止めた、石積みの土どめ"]]
S = [["井郎（緑のドアの家）", "井郎", "2000-01-01"], ["奈一（アパート）", "奈一", "2000-12-01"], ["三真（家・踊り場の先）", "三真", "2000-12-01"]]
idx = (L / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>擁壁の端のつながり：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')

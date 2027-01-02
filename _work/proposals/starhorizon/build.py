#!/usr/bin/env python3
"""Build the test page starhorizon/page: v0 = main as it is, v1 = 案A 地平線まで星 (fix_starhorizon.py --variant a),
v2 = 案B 島のまわりにも星 (--variant b); each with the auto-build snippet before </body>, plus index.html (cards and towns) from landing/pk's page."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    o = pathlib.Path(T) / 'v.html'
    for k, v in enumerate([None, 'a', 'b']):
        if v:
            subprocess.run([sys.executable, H / 'fix_starhorizon.py', '--variant', v, '--src', MAIN, '-o', o], check=True, capture_output=True)
            t = o.read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', v, len(t))
C = [["v0", "0 現在", "星は目の高さの地平線より少し上までしか出ない。下から見上げると、星空と街のあいだに星のない帯ができる。月は上から見ると地平線より下に見えることがある"],
     ["v1", "案A 地平線まで星", "島を上から見下ろすときは、目の高さの地平線より下に星は出ない。下から見上げるほど、星が街の地平線（島の向こうのふちの高さ）までなめらかに下りてくる。地平線に近いほど星は少なく暗くなる。月はいつも地平線より上に出る。参考：地平線近くまで星が見える夜空"],
     ["v2", "案B 島のまわりにも星", "星が地平線の下にも続き、島のまわりも画面の下まで星でいっぱい。島が星空に浮かんでいるように見える。月はいつも地平線より上に出る。参考：星空に浮かぶ島の絵"]]
S = [["星（満天の星）", "星", "2000-08-01"], ["星月（満天の星と月）", "星月", "2000-08-01"], ["斗（北斗七星の夜）", "斗", "2000-01-01"],
     ["雪宵（雪の夜と三日月）", "雪宵", "2000-01-01"], ["月（月の夜）", "月", "2000-01-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>地平線まで星：比べる</title>'), ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')

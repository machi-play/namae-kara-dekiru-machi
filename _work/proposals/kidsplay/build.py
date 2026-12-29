#!/usr/bin/env python3
"""Test page for the playing children (kidsplay/page): v0 = main + fix_park.py --variant 1 (公園案1) + fix_lmpeople.py; v1 = that + fix_kidsplay.py;
each with the auto-build snippet before </body>; index.html from landing/pk/page with plain cards."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, capture_output=True)
    run(P / 'lotscale' / 'park' / 'fix_park.py', '--variant', '1', '--src', MAIN, '-o', T / 'p1.html')
    run(P / 'lmpeople' / 'fix_lmpeople.py', '--src', T / 'p1.html', '-o', T / 'v0.html')
    run(H / 'fix_kidsplay.py', '--src', T / 'v0.html', '-o', T / 'v1.html')
    for k in range(2):
        t = (T / f'v{k}.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "公園の遊具を新しくし、名所の人が動くようにした町。児童公園にはまだだれもいない"],
     ["v1", "遊ぶ", "子どもがブランコをこいで高くゆれ、ときどき止めて休む。もう一人の子はすべり台のはしごを手すりを持ってのぼり、すわってすべり、立ってまた走ってはしごへもどる。親はベンチにすわって見ている。夜と雪の日はだれもいない。冬は上着と毛糸の帽子。参考：近所の児童公園でブランコと小さなすべり台で遊ぶ子どもと、ベンチで見守る親"]]
S = [["都子", "都子", "2000-05-01"], ["港（7月）", "港", "2000-07-10"], ["健健（7月）", "健健", "2000-07-10"], ["陽翔", "陽翔", "2000-05-01"], ["鯨（冬）", "鯨", "2000-01-01"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>家の前の踊り場 案1：比べる</title>', '<title>児童公園で遊ぶ子ども：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')

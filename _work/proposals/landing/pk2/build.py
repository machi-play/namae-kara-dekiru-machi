#!/usr/bin/env python3
"""Build the test page pk2/page: v0 = main, v1 = main + fix_landing.py --variant 1 (the earlier 案1),
v2 / v3 = main + fix_wallcap.py + fix_landing.py --variant 1 --fill A / B; each with the auto-build snippet before </body>,
plus index.html with the cards (starts on 案1 前の形 in 三真, winter, where the gap beyond the porch shows)."""
import json, pathlib, subprocess, sys, tempfile
D = pathlib.Path(__file__).parent / 'page'
L = pathlib.Path(__file__).parent.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)


def run(*a):
    subprocess.run([sys.executable, *map(str, a)], check=True, capture_output=True)


with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    run(L / 'fix_landing.py', '--variant', 1, '--src', MAIN, '-o', T / 'v1.html')
    run(L / 'fix_wallcap.py', '--src', MAIN, '-o', T / 'w.html')
    for f, k in (('A', 'v2'), ('B', 'v3')):
        run(L / 'fix_landing.py', '--variant', 1, '--fill', f, '--src', T / 'w.html', '-o', T / (k + '.html'))
    src = {'v0': pathlib.Path(MAIN), 'v1': T / 'v1.html', 'v2': T / 'v2.html', 'v3': T / 'v3.html'}
    for k, p in src.items():
        t = p.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / (k + '.html')).write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(k, len(t))

C = [["v0", "0 現在", "坂の町の家で、ドアの前の踊り場がドアを通りこして、となりの壁まで続く"],
     ["v1", "案1 前の形", "踊り場は家の角のすぐ先で終わる。その先は、擁壁をえぐった所が空いたままで、穴のように見える"],
     ["v2", "直しA 擁壁の線までうめる", "踊り場の先のえぐれをうめて、擁壁がいつもの線までもどる。上は庭と同じ高さで、ふちに笠石。階段と踊り場は、擁壁に切りこんだくぼみに入る形。となりの家の擁壁の角の細いすき間（ちらつき）もふさいだ。参考：道路ぞいの擁壁に階段を切りこんだ、高台の家の玄関まわり"],
     ["v3", "直しB 踊り場の面にそろえる", "踊り場の先のえぐれを、踊り場の前の面にそろえてうめる。階段、踊り場、その先の壁が一つの面に見える。擁壁の角のすき間もふさいだ。参考：玄関ポーチの前の面のまま続く、低い塀や花だんの立ち上がり"]]
S = [["三真（家）", "三真", "2000-12-01"], ["奈一（アパート）", "奈一", "2000-12-01"], ["井郎（家・角のすき間）", "井郎", "2000-01-01"]]
idx = (pathlib.Path(__file__).parent.parent / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>家の前の踊り場 案1の先：比べる</title>'),):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')

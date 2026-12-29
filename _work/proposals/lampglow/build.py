#!/usr/bin/env python3
"""Build the test page lampglow/page: v0 = the app as it is (main), v1 = main + fix_lampglow.py, each with the auto-build snippet
before </body>, plus index.html with the cards and the towns (dusk and night towns with street lamps and lamps on posts)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in (0, 1):
        if k:
            subprocess.run([sys.executable, H / 'fix_lampglow.py', '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))
C = [["v0", "0 現在", "夕方と夜、街灯のまわりの光が、柱や地面やうしろの木のところで、まっすぐ切れて見える。柱にはななめのさかい目ができて、上は明るく下は暗い。うしろの木の三角の形が光の中に浮き、光のはしが台の上で線のように切れる"],
     ["v1", "案1 光をやわらかく", "光を、見ている人のほうへ少し前に出して、柱や地面やうしろの木で切れないようにした。柱は明かりの近くがふんわり明るくなるだけで、ななめのさかい目はない。光はまわりへなめらかに消えていく。町の街灯のほか、橋の柱の明かり、公園や広場の明かり、灯籠など、柱の上の明かりはみな同じ。参考：夜の公園の街灯"]]
S = json.loads((H / 'towns.json').read_text(encoding='utf8'))
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>街灯のまわりの光：比べる</title>'), ('k=C.some(c=>c[0]===a)?a:C[1][0]', 'k=C.some(c=>c[0]===a)?a:C[0][0]')):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')

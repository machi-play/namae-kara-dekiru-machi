#!/usr/bin/env python3
"""Build the test page shelfhide/page: v0 = the app unchanged, v1 = 段をなくして深さで色 (main proposal), v2 = 深さで色（段はそのまま）,
each with the auto-build snippet before </body>, plus index.html with the cards (opens on 港).
  python3 build.py [--base combo]   combo: on top of shoreline 案B + calmsea 案D1 (for the compatibility check; writes page_combo/)"""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
combo = '--base' in sys.argv and sys.argv[sys.argv.index('--base') + 1] == 'combo'
D = H / ('page_combo' if combo else 'page')
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    src = MAIN
    if combo:
        subprocess.run([sys.executable, P / 'shoreline' / 'fix_shoreline.py', '--variant', '1', '--src', MAIN, '-o', T / 'b.html'], check=True, capture_output=True)
        subprocess.run([sys.executable, P / 'calmsea' / 'fix_calmsea.py', '--variant', '1', '--src', T / 'b.html', '-o', T / 'bd.html'], check=True, capture_output=True)
        src = T / 'bd.html'
    for k in (0, 1, 2):
        subprocess.run([sys.executable, H / 'fix_shelfhide.py', '--variant', str(k), '--src', src, '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "浅瀬の段のふちが、水の中に茶色い帯になって見える"],
     ["v1", "案1 段をなくして、深さで色", "浅瀬の段をなくして海の底までなだらかにし、深くなるほど砂が水の色にとけていく。砂が見えるのは浜のすぐそばだけで、ふちも帯も見えない。参考：沖縄の遠浅の海の、浜から沖への色のグラデーション"],
     ["v2", "案2 深さで色をそろえる", "浅瀬の段はそのまま、深くなるほど砂が水の色にとけていく。段の上も下も同じ水の色になるので、ふちが見えない。参考：透明な海で、深いところほど青く見える色の変わり方"]]
S = [["港（7月）", "港", "2000-07-10"], ["美波（7月）", "美波", "2000-07-10"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>海の浅瀬のふち：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok', D)

#!/usr/bin/env python3
"""Build the test page swimmers/page: v0 = the app unchanged, v1 = 案1 ほどよく, v2 = 案2 にぎやか, each with the auto-build snippet
before </body>, plus index.html with the cards (opens on 0 現在)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).resolve().parent
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D = H / 'page'
D.mkdir(exist_ok=True)

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k in (0, 1, 2):
        if k:
            subprocess.run([sys.executable, H / 'fix_swimmers.py', '--variant', '2', '--stroke', ('crawl', 'breast')[k - 1], '--src', MAIN, '-o', T / 'v.html'], check=True, capture_output=True)
            t = (T / 'v.html').read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', len(t))

C = [["v0", "0 現在", "夏の砂浜には、ビーチパラソルが立っているだけで、人はだれもいない。"],
     ["v1", "案1 クロール", "岸にそって泳ぐ人は、体を水面にまっすぐのばし、顔を水につけてクロールで泳ぐ。うでを交互に水の上で大きくまわし、ときどき顔を横に向けて息をつぐ。足はばたばたとけって、手の入るところと足もとに白い水しぶき。浮き輪の人や立ち泳ぎの人は、いままでどおり頭を出してゆられる。参考：上から見たクロールの泳ぎ（競泳や海の遠泳）"],
     ["v2", "案2 平泳ぎ", "岸にそって泳ぐ人は、平泳ぎで泳ぐ。うでを水の中で大きく横にひらいてかくと頭と肩が水から上がって息をつぎ、うでを前にのばして足でかえる足のようにけると、頭が水にもぐってすうっと進む。頭がもぐるところに白い水しぶき。浮き輪の人や立ち泳ぎの人は、いままでどおり頭を出してゆられる。参考：上から見た平泳ぎの泳ぎ（海水浴場でよく見るゆったりした平泳ぎ）"]]
S = [["朝海（夏の朝）", "朝海", "2000-07-10"], ["陽浜（夏の昼）", "陽浜", "2000-07-10"], ["夕浜（夏の夕方）", "夕浜", "2000-07-10"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>海水浴の人の泳ぎかた：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok', D)

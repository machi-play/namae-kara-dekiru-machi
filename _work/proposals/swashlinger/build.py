#!/usr/bin/env python3
"""Build the test page swashlinger/page: every page has the sea floor fix (fix_shelfhide.py --variant 1, 海の中の段) applied first;
v0 = that alone (the swash as it is), v1..v3 = + fix_swashlinger.py --variant 1..3; each with the auto-build snippet before </body>,
plus index.html with the cards (two beach towns)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    subprocess.run([sys.executable, H.parent / 'shelfhide' / 'fix_shelfhide.py', '--variant', '1', '--src', MAIN, '-o', T / 'b.html'], check=True, capture_output=True)
    for v in range(4):
        subprocess.run([sys.executable, H / 'fix_swashlinger.py', '--variant', str(v), '--src', T / 'b.html', '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "波が引いたあと、波打ち際の帯が少しのあいだ止まって残る。水ぎわの砂の上に、うすい線と帯がずっと残る。どの案にも「海の中の段」の直しを入れてあり、海の中の砂は上から見えない。"],
     ["v1", "案1 引き波についていく", "上がった波は止まらずにすぐ引きはじめ、水と白いふちが引き波といっしょに下がっていく。水が引いたあとの砂は濃くぬれていて、数秒かけてゆっくりかわいていく。水ぎわの砂の上に止まって残る線や帯はなく、波のあいだも水のふちが少し寄せては返す。砂浜のすぐ先から水の色になり、下の砂の茶色は見えない。参考：砂浜の引き波。どの案にも「海の中の段」の直しを入れてあり、海の中の砂は上から見えない。"],
     ["v2", "案2 ぬれた砂だけ残る", "案1と同じ動きで、白い泡のふちは波がいちばん上まで来たらすぐ消える。あとにはぬれた濃い砂だけが残り、ゆっくりかわく。水ぎわの砂の上に止まって残る線や帯はなく、波のあいだも水のふちが少し寄せては返す。砂浜のすぐ先から水の色になり、下の砂の茶色は見えない。参考：引き波のあとに残るぬれた砂浜。どの案にも「海の中の段」の直しを入れてあり、海の中の砂は上から見えない。"],
     ["v3", "案3 ぬれた砂なし", "案1と同じ動きで、砂がぬれて濃くなる色をなくす。いちばん簡単。水ぎわの砂の上に止まって残る線や帯はなく、波のあいだも水のふちが少し寄せては返す。砂浜のすぐ先から水の色になり、下の砂の茶色は見えない。参考：かわいた細かい砂の浜。どの案にも「海の中の段」の直しを入れてあり、海の中の砂は上から見えない。"]]
S = [["港（7月）", "港", "2000-07-10"], ["美波（7月）", "美波", "2000-07-10"]]
idx = pathlib.Path('/home/user/proposals/landing/pk/page/index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o = idx[idx.index('<title>'):idx.index('</title>') + 8]
idx = idx.replace(o, '<title>波が引いたあとの波打ち際：比べる</title>')
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')

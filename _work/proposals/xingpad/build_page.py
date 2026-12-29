#!/usr/bin/env python3
"""Build the test page xingpad/page: v0 = the app unchanged (0 現在), v1 = fix_xingpad.py (直し), each with the auto-build snippet
before </body>, plus index.html with the cards (opens on 0 現在)."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).resolve().parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D = H / 'page'
D.mkdir(exist_ok=True)
subprocess.run([sys.executable, H / 'fix_xingpad.py', '--src', MAIN, '-o', D / 'v1.html'], check=True, capture_output=True)
for k, src in (('v0', pathlib.Path(MAIN)), ('v1', D / 'v1.html')):
    t = src.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
    print(k, len(t))

C = [["v0", "0 現在", "踏切で、線路のわきの歩くところが緑色。警報機と遮断機は二つだけで、ななめに向かい合う角にある。人は踏切をわたらず、手前で引き返す。"],
     ["v1", "直し", "線路のわきの歩くところを、歩道と同じ白っぽい色にした。冬は歩道と同じように雪が白くつもる。"
            "警報機と遮断機を四つの角ぜんぶに立て、四本のさおはいっしょに下りて、いっしょに上がる。踏切から出ていく車がさおの下にいるときだけ、そのさおは車が出てから下りる。"
            "人も歩道を通って踏切をわたる。警報が鳴っているあいだとさおが下りているあいだは、さおの手前で待ち、上がったらわたる。電車が来る前にわたりきれるときだけわたりはじめる。"
            "参考：駅の近くの、歩道のある道路をわたる日本の踏切（歩道の白っぽいしきつめが線路のきわまで続き、道の両がわと線路の両がわの四つの角に警報機と遮断機が立つ）"]]
S = [["旅（夏）", "旅", "2000-07-01"], ["軌子（冬）", "軌子", "2000-02-01"], ["優駅（春）", "優駅", "2000-03-01"], ["駅真（夏）", "駅真", "2000-06-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>踏切の歩くところ・四つの角の遮断機・人のわたりかた：比べる</title>'),
             ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok', D)

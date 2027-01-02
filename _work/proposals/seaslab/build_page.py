#!/usr/bin/env python3
"""Builds the private test page sea.html for the four sea proposals from a frozen copy of the app (index_orig.html):
fix_seaslab.py (段差), fix_shoreline.py (海岸線), fix_swashcol.py (波の色), fix_calmsea.py (凪). The app itself is never touched.
The page holds the app once plus each card's replacements; on load it applies the card named by the hash (#v0 = the app
unchanged) and opens the result in place. A small panel picks the card, a seaside town, the season and the time of day."""
import hashlib, json, sys
D = '/home/user/proposals/'
for p in ('seaslab', 'shoreline', 'swashcol', 'calmsea'):
    sys.path.insert(0, D + p)
import fix_seaslab, fix_shoreline, fix_swashcol, fix_calmsea
ORIG = open(D + 'seaslab/index_orig.html', encoding='utf-8').read()
MD5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
print('source md5', MD5)
CARDS = [  # [hash, group, name, what changes, real-world reference, script, variant]
    ['v0', '', '0 現在', 'いまのアプリのまま', '', None, 0],
    ['v1', '海の中の段差', '段差1 面の向き', '浅瀬の段はそのまま、段の面をいつも海側に向けて砂と同じ明るさに', '浅瀬の砂の段（色の段差が出ない）', fix_seaslab, 1],
    ['v2', '海の中の段差', '段差2 駆け下がり', '段をなくし、浅瀬の端は海底までなだらかに下る', '砂州の縁の駆け上がり（なだらかな斜面）', fix_seaslab, 2],
    ['v3', '海岸線', '海岸線1 まっすぐ', '海のはじまりを一列にそろえ、波打ち際・砂浜・芝生の境がまっすぐ', '九十九里浜のような長い砂浜', fix_shoreline, 1],
    ['v4', '波の色', '波の色1 一枚の水', '海と浅瀬の水を一枚に。浜に上がった波は先ほど薄く、ぬれた砂が透け、白い泡のふち', '打ち上げ波（スウォッシュ）の薄い水膜', fix_swashcol, 1],
    ['v5', '凪の海', '凪1 静かな寄せ波', '凪の町だけ、寄せ波がゆっくり（13秒ごと）で、白波は細くかすか', '朝凪・夕凪の遠いうねりの寄せ', fix_calmsea, 1],
    ['v6', '凪の海', '凪2 鏡のような沖', '凪1に加えて、沖がつるりと空を映し、ゆっくり動くさざ波の陰', '凪の海面の映り込みと風紋（キャッツポー）', fix_calmsea, 2],
]
TOWNS = [['港', '港町'], ['海', '海町'], ['帆', '帆町'], ['凪', '凪港']]
SEAS = [['春', '2000-04-10'], ['夏', '2000-07-10'], ['秋', '2000-10-10'], ['冬', '2000-01-10']]
TIMES = ['朝', '昼', '夕方', '夜']

t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a)); t = t.replace(a, b)
# the page's season and time for the town being built
rep("town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);const T=town;",
    "town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);if(window.__pgS)town.season=window.__pgS;if(window.__pgT)town.time=window.__pgT;town.lay=layout(town);const T=town;")
# the page opens straight on the town: no opening film, no how-to over the 3D view (as on the catalog page)
rep("}else play()};introPlay(IH);", "}else play()};")
rep("\nintroDemo();\n", "\n")
rep("{const W0=$('opw'),vp=$('op'),", "if(0){const W0=$('opw'),vp=$('op'),")
L = t.split('\n'); i = [k for k, l in enumerate(L) if l.startswith('<div id="opw" class="opw">')]
assert len(i) == 1; del L[i[0]]; t = '\n'.join(L)
rep('<div class="fig pre" id="fig">', '<div class="fig" id="fig">')
rep('<div id="intro" class="intro">', '<div id="intro" class="intro" hidden>')
PANEL = open(D + 'seaslab/src/panel.js', encoding='utf-8').read()
CFG = {'cards': [c[:5] for c in CARDS], 'towns': TOWNS, 'seas': SEAS, 'times': TIMES}
rep("renderSaved();setMode('one');\n", "renderSaved();setMode('one');\nwindow.__SEACFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + PANEL + "\n")
rep("<title>名前からできるまち</title>", "<title>海の4件（試験ページ）</title>")
CSS = open(D + 'seaslab/src/panel.css', encoding='utf-8').read()
rep("</head>", "<style>\n" + CSS + "\n</style>\n</head>")
# every card's replacements, checked against the page's copy (each exact-once there too)
diffs = {}
for h, _, _, _, _, mod, v in CARDS:
    reps = mod.edits(v) if mod else []
    for a, b in reps:
        assert t.count(a) == 1, (h, a[:80], t.count(a))
    diffs[h] = reps
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
page = ('<!DOCTYPE html>\n<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>海の4件（試験ページ）</title>\n'
        '<meta name="claude:search" content="A private test page for a small 3D town toy that compares fixes for its seaside: the shallow shelf under the water, '
        'a straight shoreline, the colour of waves running up the sand, and a calm windless sea. Pick a card to rebuild the town with that fix, then a seaside town, a season and a time of day, and orbit the 3D view.">'
        '</head><body style="margin:0;font:16px sans-serif;background:#f4efe6;color:#2b2620"><p id="ld" style="padding:24px">読み込み中…</p>\n'
        '<script>{const B=' + js(t) + ',V=' + js(diffs) + ';\n'
        'const h=(location.hash||"#v0").slice(1),R=V[h]||V.v0;let s=B;for(const [a,b] of R)s=s.split(a).join(b);\n'
        'addEventListener("load",()=>{document.open();document.write(s);document.close()})}</script></body></html>\n')
open(D + 'seaslab/sea.html', 'w', encoding='utf-8').write(page)
print('ok', len(page), 'app', MD5[:8])

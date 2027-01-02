#!/usr/bin/env python3
"""[palettes] 街並みの色: make each of the 13 town palettes read as its own town at a glance.

  python3 fix_palettes.py --variant N -o OUT [--src index.html]   write the patched app to OUT (never to main)
  python3 fix_palettes.py --check [--src index.html]              only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在)
  --variant 1  深い色: every palette's walls clearly tinted in its own hue, roofs kept deep (soften at most 10%, none for 港の白壁 / 黒壁),
               a brick wall surface for れんが通り, dark trim for 港の白壁, warm wood trim for 黒壁
  --variant 2  実在の街並み: wall/roof sets taken from real townscapes (横浜赤レンガ倉庫, 函館元町・神戸北野, 長浜黒壁・倉敷, ...),
               with brick, lap-board (下見板) and vertical-board (焼杉・板壁) wall surfaces where the town is built that way
  --variant 3  一軒に一つの色: 案2, but each house keeps to ONE accent colour, its roof's: the door is the roof colour a little deeper (every town),
               and where the town has coloured trim (港の白壁, 黒壁の町) the window frames and the door surround are the roof colour deeper too
               (港の白壁: green roof → green frames and door, blue-grey roof → navy frames and door). 黒壁の町: every wall dark (焼杉 boards or
               黒漆喰), no white house; frames and surround dark grey after the roof, door charcoal (no more brown frames, no random green door)
  --variant 4  町で色をそろえる: 案3, and each town's roofs are one hue in three close shades (港の白壁 all green as 函館元町・神戸北野 and the
               white New England houses, れんが通り all slate, the 瓦 towns all grey, the tile towns all terracotta), so the street reads as one scheme
  (3, 4)       れんが通り: all brick (no cream front, so no white blocks), roofs that go with brick (charcoal-brown, grey shingle, brown tile; no green),
               dark brown frames and wood door, or white frames under the grey shingle (4: all charcoal-brown with dark brown trim)
  (3, 4)       パステル横丁 and ピンクの町: a house's roof is its own wall colour, deeper (rof: wall → roof; blue over blue, yellow over yellow);
               in 4 パステル横丁 keeps only its yellow and blue houses. Flat-roofed blocks are untouched.

What washed the colours out (main): the walls were near-white pastels; soften() mixed every roof darker than luminance .6 up to 30% toward white;
the bright day look (ACES tone mapping at exposure 1.18, hemisphere 1.2 + sun 3) pushes pale walls to white; window frames and the door surround
are near-white whatever the wall. The patch keeps lighting as it is (it is shared by the whole scene) and fixes the colours and the softening.

Every replacement is exact-once. No random draws are added or removed (wall and roof are still one pick each), so every town lays out as before.
"""
import argparse, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')

def pal_js(rows):
    out = []
    for r in rows:
        s = "{n:'%s',w:[%s],r:[%s]" % (r['n'], ','.join("'%s'" % c for c in r['w']), ','.join("'%s'" % c for c in r['r']))
        if 'sf' in r: s += ',sf:%s' % r['sf']
        if 'tr' in r: s += ",tr:'%s'" % r['tr']
        for k in ('af', 'ad'):
            if k in r: s += ',%s:%s' % (k, r[k])
        if 'ac' in r: s += ',ac:{%s}' % ','.join("'%s':['%s','%s']" % (k, f, d) for k, (f, d) in r['ac'].items())
        if 'rof' in r: s += ',rof:{%s}' % ','.join("'%s':'%s'" % kv for kv in r['rof'].items())
        if 'tx' in r: s += ',tx:{%s}' % ','.join("'%s':%d" % kv for kv in r['tx'].items())
        out.append(s + '}')
    return 'const PAL=[' + ',\n  '.join(out) + '];'

B, L, V = 1, 2, 3  # wall surface: brick, lap boards (下見板), vertical boards (板壁・焼杉)

V1 = [
 {'n': 'れんが通り', 'w': ['#b4553d', '#c8704f', '#9c4634', '#e3c9a4'], 'r': ['#5a5f66', '#7a3a2c', '#3f5f52'], 'tx': {'#b4553d': B, '#c8704f': B, '#9c4634': B}},
 {'n': '港の白壁', 'w': ['#fbfaf6', '#eef1f2', '#f6f0e4', '#e4ecea'], 'r': ['#2f6a4c', '#4f6478', '#a33a30'], 'sf': 0, 'tr': '#3f5a50'},
 {'n': 'パステル横丁', 'w': ['#ffdf86', '#ffb08a', '#a6dba0', '#a6cdee'], 'r': ['#e0507a', '#2a8fb0', '#e89a30']},
 {'n': '石畳の旧市街', 'w': ['#d9c9ae', '#c4a885', '#b9b2a4', '#d2bf9e'], 'r': ['#9a4430', '#5e5a58', '#7a4a3a']},
 {'n': '藍染めの町', 'w': ['#b9c9e6', '#93aad6', '#f1eee5', '#7690c6'], 'r': ['#2a3f6e', '#3a4a60', '#24345e']},
 {'n': '朱塗りの町', 'w': ['#f0b39b', '#e7957b', '#f6e5d4', '#da7458'], 'r': ['#c8341f', '#a82a1f', '#d9502a']},
 {'n': '黄色の町', 'w': ['#f7d561', '#f1c443', '#fbe8a6', '#e6b43a'], 'r': ['#b86e1a', '#7a5a26', '#a85a24']},
 {'n': '緑の町', 'w': ['#b5d9a5', '#95c696', '#e5eed6', '#84bc9c'], 'r': ['#2a6e44', '#3f8a5a', '#1f5040']},
 {'n': '紫の町', 'w': ['#d6c1eb', '#bea6df', '#eee5f5', '#a78ecf'], 'r': ['#5a3f94', '#7a50b0', '#40306a']},
 {'n': '黒壁の町', 'w': ['#2e2622', '#3b2f27', '#f1ece2', '#2a221e'], 'r': ['#46494e', '#3a3d42', '#52555a'], 'sf': 0, 'tr': '#7a5232'},
 {'n': '茶色の町', 'w': ['#c39868', '#a7784e', '#e4cfb2', '#93683f'], 'r': ['#5a3624', '#4a3020', '#6a4430']},
 {'n': 'オレンジの町', 'w': ['#ffc387', '#ffa65e', '#ffe1bd', '#f39046'], 'r': ['#d0601e', '#b84e18', '#8a3a14']},
 {'n': 'ピンクの町', 'w': ['#ffc3d3', '#f7a6be', '#ffe3eb', '#ef8fae'], 'r': ['#c8406c', '#a83a60', '#e0608c']},
]

V2 = [
 # 横浜赤レンガ倉庫・門司港: brick-red warehouses, one cream stone front, slate and copper-green roofs
 {'n': 'れんが通り', 'w': ['#a84f39', '#b9634a', '#8f4331', '#dcc7a5'], 'r': ['#4d5257', '#6b3a2e', '#3f5a4f'], 'sf': 0, 'tx': {'#a84f39': B, '#b9634a': B, '#8f4331': B}},
 # 函館元町・神戸北野: white and cream clapboard, green, slate-blue and deep red roofs, dark green trim
 {'n': '港の白壁', 'w': ['#fbfaf6', '#f4efe2', '#e9eff0', '#f7f2e8'], 'r': ['#2f6a4c', '#55667a', '#9c2f2a'], 'sf': 0, 'tr': '#355347',
  'tx': {'#fbfaf6': L, '#f4efe2': L, '#e9eff0': L, '#f7f2e8': L}},
 # コペンハーゲン・ニューハウン: yellow, coral, teal and blue fronts under red tile and slate
 {'n': 'パステル横丁', 'w': ['#f3c64c', '#e8836b', '#7fb7a6', '#8fb0d6'], 'r': ['#a8482e', '#5a5e66', '#b85a3a']},
 # プラハ・タリン旧市街: sandstone and ochre plaster under red clay tile
 {'n': '石畳の旧市街', 'w': ['#e4d3b0', '#d2b587', '#c6bfae', '#dfc6a3'], 'r': ['#a84a2e', '#8a3a28', '#66625d']},
 # 郡上八幡・脇町: indigo-dyed timber and white plaster under grey 瓦
 {'n': '藍染めの町', 'w': ['#34446c', '#e9e5d9', '#43557e', '#d9dde5'], 'r': ['#4a4e56', '#3c4048', '#2c3650'], 'sf': 0, 'tx': {'#34446c': V, '#43557e': V}},
 # 宮島・日光: vermilion with white plaster, grey 瓦 and copper-green roofs
 {'n': '朱塗りの町', 'w': ['#d6512f', '#f4ece0', '#c4452b', '#eadccb'], 'r': ['#3f4247', '#2f5a4a', '#4a4d52'], 'sf': 0},
 # 倉吉の土蔵・南仏の黄土壁: ochre earth walls under terracotta and grey
 {'n': '黄色の町', 'w': ['#d9a85a', '#c8924a', '#e7c37c', '#b9853f'], 'r': ['#8a4a2a', '#5a5048', '#a85a32']},
 # 東京下町の看板建築: copper-green fronts with plaster, dark copper and tile roofs
 {'n': '緑の町', 'w': ['#6f9b79', '#8db18b', '#e8e4d4', '#5f8b6d'], 'r': ['#3a5a48', '#2f4a3c', '#6a4a34'], 'sf': 0},
 # ブラーノ島: violet and lilac fronts under clay tile and slate
 {'n': '紫の町', 'w': ['#8b6ba8', '#a689c0', '#efe8f2', '#75599a'], 'r': ['#4a3a5a', '#7a3e34', '#5a5560'], 'sf': 0},
 # 長浜黒壁・倉敷・川越: warm 焼杉 black-brown and white 漆喰 under dark grey 瓦, wood lattice trim
 {'n': '黒壁の町', 'w': ['#3b2c23', '#4a372a', '#f2eee4', '#433126'], 'r': ['#45484d', '#383b40', '#505357'], 'sf': 0, 'tr': '#8a5e38',
  'tx': {'#3b2c23': V, '#4a372a': V, '#433126': V}},
 # 飛騨高山・妻籠: brown timber and plaster under grey 瓦 and wood shingle
 {'n': '茶色の町', 'w': ['#7a5234', '#8f6541', '#e8dcc4', '#6a4630'], 'r': ['#3e4044', '#5a4434', '#4a4c50'], 'sf': 0, 'tx': {'#7a5234': V, '#8f6541': V, '#6a4630': V}},
 # チンクエ・テッレ: orange and apricot plaster under terracotta
 {'n': 'オレンジの町', 'w': ['#e8904a', '#f0a862', '#f6d8b0', '#d87a3a'], 'r': ['#a8482a', '#8a3a22', '#c05a30']},
 # ジャイプル・ブラーノ: rose and pink plaster under terracotta and plum
 {'n': 'ピンクの町', 'w': ['#e68aa0', '#f0a8b8', '#f8e2e6', '#d87890'], 'r': ['#9a4a3a', '#a83a5a', '#6a4a48']},
]
assert [r['n'] for r in V1] == [r['n'] for r in V2]

# 案3: accents follow the roof (af: frames and door surround, ad: door; >0 deeper toward black, <0 lighter toward white)
import copy
V3 = copy.deepcopy(V2)
for r in V3:
    r['ad'] = .2
V3[1].update(af=.3, ad=.12)  # 港の白壁
# れんが通り (赤レンガの洋館・レンガタイルの家): every wall brick (the cream stone front, which made white blocks, becomes a warm tile brick),
# roofs that sit with brick, no green: charcoal-brown, weathered grey shingle, brown tile; ac: roof → [frames and surround, door]:
# dark brown frames and a dark wood door under the charcoal-brown and the tile roofs, white frames under the grey shingle
V3[0].update(w=['#a84f39', '#b9634a', '#8f4331', '#b8603e'], r=['#4a4240', '#5a5856', '#7e4630'],
             tx={'#a84f39': B, '#b9634a': B, '#8f4331': B, '#b8603e': B},
             ac={'#4a4240': ('#3b2a22', '#4a3022'), '#5a5856': ('#efebe4', '#5a3a26'), '#7e4630': ('#3b2a22', '#53321f')})
# パステル横丁 (ニューハウン): each house's roof is its own wall colour, deeper (blue over blue, yellow over yellow); rof: wall → roof
V3[2]['rof'] = {'#f3c64c': '#c08a24', '#e8836b': '#b4533c', '#7fb7a6': '#3f7f6e', '#8fb0d6': '#3f6a9c'}
# ピンクの町: rose walls under deep rose roofs (no terracotta or brown over pink)
V3[12]['rof'] = {'#e68aa0': '#a83a5a', '#f0a8b8': '#b44a68', '#f8e2e6': '#a83a5a', '#d87890': '#94304e'}
# 黒壁の町 (長浜黒壁スクエア・倉敷): no white house; 焼杉 boards and one smooth 黒漆喰, frames and surround dark grey, door charcoal
V3[9].update(w=['#3b2c23', '#4a372a', '#2e2c2c', '#433126'], af=-.12, ad=.3, tx={'#3b2c23': V, '#4a372a': V, '#433126': V})
# 案4: one roof hue per town, three close shades (same count, so the same pick lands on the same slot)
R4 = {
 'れんが通り': ['#4a4240', '#544a46', '#423a38'],    # charcoal-brown (赤レンガの洋館), dark brown frames, dark wood door
 '港の白壁': ['#2f6a4c', '#3a7658', '#285c43'],      # green (函館元町・神戸北野, New England)
 'パステル横丁': ['#a8482e', '#b85a3a', '#984030'],  # red tile (ニューハウン)
 '石畳の旧市街': ['#a84a2e', '#94402a', '#b4583a'],  # red clay tile (プラハ)
 '藍染めの町': ['#4a4e56', '#3e424a', '#454952'],    # grey 瓦
 '朱塗りの町': ['#3f4247', '#4a4d52', '#45484d'],    # grey 瓦 (宮島)
 '黄色の町': ['#8a4a2a', '#a05830', '#94502c'],      # terracotta
 '緑の町': ['#3a5a48', '#2f4c3d', '#44644f'],        # copper green
 '紫の町': ['#4a3a5a', '#56456a', '#40324e'],        # plum slate
 '黒壁の町': ['#3f4246', '#45484d', '#4c4f53'],      # dark grey 瓦
 '茶色の町': ['#3e4044', '#4a4c50', '#444649'],      # grey 瓦 (飛騨高山)
 'オレンジの町': ['#a8482a', '#b85434', '#983f24'],  # terracotta (チンクエ・テッレ)
 'ピンクの町': ['#9a4a3a', '#a8553f', '#8c4334'],    # terracotta
}
R4['パステル横丁'] = ['#c08a24', '#3f6a9c', '#b07c20']
R4['ピンクの町'] = ['#a83a5a', '#b44a68', '#94304e']
V4 = copy.deepcopy(V3)
for r in V4:
    assert len(R4[r['n']]) == len(r['r'])
    r['r'] = R4[r['n']]
V4[0]['ac'] = {c: ('#3b2a22', '#4a3022') for c in V4[0]['r']}
# パステル横丁 in 案4: only the two families that read well, yellow and blue, each under its own deeper roof
V4[2].update(w=['#f3c64c', '#8fb0d6', '#f6d98a', '#a9c4e2'],
             rof={'#f3c64c': '#c08a24', '#8fb0d6': '#3f6a9c', '#f6d98a': '#b07c20', '#a9c4e2': '#4a78a8'})
for r in V3 + V4:
    assert set(r.get('rof', {})) <= set(r['w']), r['n']
    assert set(r.get('ac', {})) <= set(r['r']), r['n']

# ---- anchors (main) ----
A_PAL_HEAD, A_PAL_TAIL = "const PAL=[{n:'れんが通り',", "{n:'ピンクの町',w:['#ffe8ef','#ffd1df','#fff4f7','#f9c0d2'],r:['#e05a85','#c94a75','#f07aa0']}];"
A_SOFT = ("/* deep roof colours are softened toward pastel, the darker the more, so the town reads light and gentle rather than heavy (the walls are already light) */\n"
          "const soften=p=>({...p,r0:p.r[0],r:p.r.map(c=>{const h=hex(c),l=(.299*h[0]+.587*h[1]+.114*h[2])/255;return l<.6?mix(c,'#ffffff',Math.min(.3,(.6-l)*.6+.06)):c})});")
N_SOFT = ("/* only very dark roofs are lifted a little toward white, at most the palette's sf (default .1), so each town keeps its own roof colour */\n"
          "const soften=p=>({...p,r:p.r.map(c=>{const h=hex(c),l=(.299*h[0]+.587*h[1]+.114*h[2])/255;return l<.35?mix(c,'#ffffff',Math.min(p.sf??.1,(.35-l)*.4)):c})});")
A_MAT = "const {gnd:gk,...oo}=o||{};m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);"
N_MAT = "const {gnd:gk,wtx,...oo}=o||{};m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);if(wtx)wallTx(m,wtx);"
A_GND_END = "    m.customProgramCacheKey=()=>ok.call(m)+'|gnd'+k};\n"
N_WALLTX = (A_GND_END +
  "  /* [palettes] a house wall's surface, drawn in its own colour from the island coordinates on the upright faces: 1 brick (courses with lighter mortar, each brick a shade apart),\n"
  "     2 lap boards (下見板: a soft shadow under each board), 3 vertical boards (板壁・焼杉: dark joints, each board a shade apart) */\n"
  "  const wallTx=(m,k)=>{const ok=m.customProgramCacheKey;\n"
  "    m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vWTp;\\nvarying vec3 vWTn;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvWTp=transformed;vWTn=objectNormal;');\n"
  "      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vWTp;\\nvarying vec3 vWTn;\\nfloat wtH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}')\n"
  "        .replace('#include <color_fragment>','#include <color_fragment>\\nif(abs(vWTn.y)<.5){float u=abs(vWTn.x)>.5?vWTp.z:vWTp.x,y=vWTp.y;'+[\n"
  "          'float r=floor(y/.03),v=u/.075+.5*mod(r,2.),b=floor(v),j=max(step(fract(y/.03),.16),step(fract(v),.07));diffuseColor.rgb=mix(diffuseColor.rgb*(.93+.14*wtH(vec2(r,b))),vec3(.86,.82,.76),j*.55);',\n"
  "          'diffuseColor.rgb*=.86+.14*smoothstep(0.,.8,fract(y/.026));',\n"
  "          'float b=floor(u/.042);diffuseColor.rgb*=(.94+.1*wtH(vec2(b,7.)))*(1.-.35*step(fract(u/.042),.08));'][k-1]+'}')};\n"
  "    m.customProgramCacheKey=()=>ok.call(m)+'|wtx'+k};\n")
A_WALL = "box(w,h,d,x0,y0,z0,o.wall);"
N_WALL = "box(w,h,d,x0,y0,z0,o.wall,T.pal.tx?.[o.wall]?{wtx:T.pal.tx[o.wall]}:undefined);"
A_FC = "fc=al?'#c9ccd0':'#f4f1ea'"
N_FC = "fc=al?'#c9ccd0':T.pal.tr||'#f4f1ea'"
A_TRIM = "trim=mix(o.wall,'#ffffff',.6)"
N_TRIM = "trim=T.pal.tr||mix(o.wall,'#ffffff',.6)"
# 案3/4: the accents follow the house's roof (soften also moves nothing here: every accent is taken from the softened roof the house has)
N_SOFT3 = ("/* only very dark roofs are lifted a little toward white, at most the palette's sf (default .1), so each town keeps its own roof colour;\n"
           "   [palettes] a palette's rof (wall → roof: the house's roof is its wall colour, deeper) is lifted the same way */\n"
           "const soften=p=>{const f=c=>{const h=hex(c),l=(.299*h[0]+.587*h[1]+.114*h[2])/255;return l<.35?mix(c,'#ffffff',Math.min(p.sf??.1,(.35-l)*.4)):c};"
           "return {...p,r:p.r.map(f),...(p.rof?{rof:Object.fromEntries(Object.entries(p.rof).map(([k,v])=>[k,f(v)]))}:{}),...(p.ac?{ac:Object.fromEntries(Object.entries(p.ac).map(([k,v])=>[f(k),v]))}:{})}};") + ("\n/* [palettes] a house's accent from its own roof: k>0 deeper toward black, k<0 lighter toward white, none: the town's usual colour */\n"
          "const palAc=(c,k)=>k==null?null:k<0?mix(c,'#ffffff',-k):mix(c,'#000000',k);")
N_FC3 = "fc=al?'#c9ccd0':T.pal.ac?.[o.roof]?.[0]||palAc(o.roof,T.pal.af)||T.pal.tr||'#f4f1ea'"
N_TRIM3 = "trim=T.pal.ac?.[o.roof]?.[0]||palAc(o.roof,T.pal.af)||T.pal.tr||mix(o.wall,'#ffffff',.6)"
A_ROOF = "wall:pick(R,T.pal.w),roof:pick(R,T.pal.r)"
# the same two draws in the same order; a palette's rof only replaces the roof's result
N_ROOF3 = "...(w=>({wall:w,roof:(q=>T.pal.rof?.[w]||q)(pick(R,T.pal.r))}))(pick(R,T.pal.w))"
A_DC = "dc=['#6b3f2a','#2f4f6f','#7a2b2b','#3f5f3a','#4a4a52','#8a5a35'][Math.floor(r()*6)]"
N_DC3 = "dc=(q=>T.pal.ac?.[o.roof]?.[1]||palAc(o.roof,T.pal.ad)||q)(['#6b3f2a','#2f4f6f','#7a2b2b','#3f5f3a','#4a4a52','#8a5a35'][Math.floor(r()*6)])"


def once(h, a, b):
    n = h.count(a)
    if n != 1:
        sys.exit(f'anchor x{n}: {a[:80]!r}')
    return h.replace(a, b)


def patch(h, v):
    i, j = h.find(A_PAL_HEAD), h.find(A_PAL_TAIL)
    for a in (A_PAL_HEAD, A_PAL_TAIL, A_SOFT, A_MAT, A_GND_END, A_WALL, A_FC, A_TRIM, A_DC, A_ROOF):
        if h.count(a) != 1:
            sys.exit(f'anchor x{h.count(a)}: {a[:80]!r}')
    for s in ('wallTx', 'vWTp', 'vWTn', 'wtH', '|wtx', 'palAc', 'pal.af', 'pal.ad', 'pal.rof'):
        if s in h:
            sys.exit(f'name already in use: {s}')
    if not (0 <= i < j):
        sys.exit('PAL anchors out of order')
    if v == 0:
        return h
    h = h[:i] + pal_js({1: V1, 2: V2, 3: V3, 4: V4}[v]) + h[j + len(A_PAL_TAIL):]
    h = once(h, A_SOFT, N_SOFT3 if v >= 3 else N_SOFT)
    h = once(h, A_MAT, N_MAT)
    h = once(h, A_GND_END, N_WALLTX)
    h = once(h, A_WALL, N_WALL)
    h = once(h, A_FC, N_FC3 if v >= 3 else N_FC)
    h = once(h, A_TRIM, N_TRIM3 if v >= 3 else N_TRIM)
    if v >= 3:
        # the r() draw for the door colour stays (it is the house's own stream), only its result is replaced
        h = once(h, A_DC, N_DC3)
        h = once(h, A_ROOF, N_ROOF3)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    ap.add_argument('--variant', type=int, choices=[0, 1, 2, 3, 4])
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    h = open(a.src, encoding='utf-8').read()
    if a.check:
        patch(h, 0)
        print('check ok: every anchor found exactly once')
        return
    if a.variant is None or not a.o:
        sys.exit('need --variant N and -o OUT (or --check)')
    if os.path.realpath(a.o) == MAIN or os.path.realpath(a.o).startswith(os.path.dirname(MAIN) + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    open(a.o, 'w', encoding='utf-8').write(patch(h, a.variant))
    print(f'wrote {a.o} (variant {a.variant})')


if __name__ == '__main__':
    main()

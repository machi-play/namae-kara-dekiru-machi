#!/usr/bin/env python3
"""[palettes2] 街並みの色, thought again (see diagnosis.md next to this file).

  python3 fix_palettes2.py --variant A|B|C -o OUT [--src index.html]   write the patched app to OUT (never under /home/user/name-town)
  python3 fix_palettes2.py --check [--src index.html]                  only verify that every anchor is found exactly once

  --variant A  一本の通りだけ: a town whose name gives it a street colour (匠 → れんが, 真 → 白壁, 黒 → 黒壁, ...) is an ordinary town
               (the same colours as any town without one), and only the houses on its main street (大通り, both sides) take the concept,
               in the calm colours of B: brick (銀座煉瓦街・門司港), white lap boards (横浜山手本通り), black plaster and boards (川越一番街), ...
  --variant B  町ぜんぶを落ち着いた色に: the whole town takes the concept, reworked: one wall family and one roof family per town, the roof one
               step darker than the walls but never black (black-walled towns: the roof lighter than the walls, as grey 瓦 in the sun),
               muted colours that sit with the app's soft look, frames and door surround close to the wall (no second accent),
               one door colour per town (or the roof's, deeper), a quieter brick (mortar a lighter brick, not near-white lines)
  --variant C  今の色の気になる所だけ直す: main's palettes stay, only what was pointed out is fixed: れんが通り gets bricks (pale brick walls,
               no blue roof), 港の白壁 loses its pink wall and orange roof, パステル横丁's roof follows its wall (blue over blue, yellow over yellow),
               黒壁の町 gets warm black walls (no white house) under grey roofs lighter than the walls, with frames that do not glare

  --variant D  決定: C, and 匠 → 赤れんが (whole town), 真 → 白壁に緑青の屋根, 黒 → 黒壁通り (the main street only, no shops there, doors to the street)

  A and B: towns without a street colour keep main's four ordinary palettes exactly (PAL0), so changing れんが通り etc. no longer
  changes a quarter of ordinary towns. C changes PAL[0..3] in place, so ordinary towns that draw them change too (on purpose: the fixes
  are fixes for them as well).

Every replacement is exact-once. No random draws are added or removed (wall, roof and door colour are still one draw each, in the same
order), so every town lays out as before.
"""
import argparse, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')
BRICK, LAP, BOARD = 1, 2, 3  # wall surface


def pal_js(rows, name='PAL'):
    out = []
    for r in rows:
        s = "{n:'%s',w:[%s],r:[%s]" % (r['n'], ','.join("'%s'" % c for c in r['w']), ','.join("'%s'" % c for c in r['r']))
        if r.get('raw'): s += ',raw:1'
        if r.get('st1'): s += ',st1:1'
        for k in ('tr', 'dc'):
            if k in r: s += ",%s:'%s'" % (k, r[k])
        if 'dk' in r: s += ',dk:%s' % r['dk']
        if 'rof' in r: s += ',rof:{%s}' % ','.join("'%s':'%s'" % kv for kv in r['rof'].items())
        if 'tx' in r: s += ',tx:{%s}' % ','.join("'%s':%d" % kv for kv in r['tx'].items())
        out.append(s + '}')
    return 'const %s=[' % name + ',\n  '.join(out) + '];'


def tx(ws, k):
    return {c: k for c in ws}


# ---- B (and A's streets): calm, one wall family and one roof family per town; raw: no softening (the values are meant as drawn)
# tr: window frames and door surround; dc: one door colour for the town; dk: the door is the house's roof, this much deeper
W0 = ['#b5674f', '#bf7357', '#a95f4a', '#b96c51']
W9 = ['#3e3632', '#47403b', '#38312e', '#4a423c']
B = [
 # 銀座煉瓦街・門司港レトロ: soft red brick, warm grey-brown roofs (not black), cream frames, dark wood doors
 {'n': 'れんが通り', 'w': W0, 'r': ['#6e5a52', '#76625a', '#66534c'], 'raw': 1, 'tr': '#ece3d2', 'dc': '#5a3d2e', 'tx': tx(W0, BRICK)},
 # 横浜山手本通り・函館元町: white and cream lap boards, one slate blue-grey roof family, frames a shade off the wall, door the roof deeper
 {'n': '港の白壁', 'w': ['#fbfaf6', '#f4f0e6', '#f7f5ef', '#eeeae0'], 'r': ['#66788a', '#6f8193', '#5f7183'], 'raw': 1, 'tr': '#e4e1d8', 'dk': .3,
  'tx': tx(['#fbfaf6', '#f4f0e6', '#f7f5ef', '#eeeae0'], LAP)},
 # ニューハウン: yellow and blue fronts (the two the user liked), each under its own colour deeper
 {'n': 'パステル横丁', 'w': ['#f5d77e', '#a8c6e6', '#f8e3a6', '#bcd3ec'], 'r': ['#c9962e', '#4f7fb0', '#bf8c2a'], 'raw': 1, 'tr': '#fbf8f0', 'dk': .25,
  'rof': {'#f5d77e': '#c9962e', '#a8c6e6': '#4f7fb0', '#f8e3a6': '#bf8c2a', '#bcd3ec': '#5a88b6'}},
 # プラハ旧市街: sand and ochre plaster under terracotta
 {'n': '石畳の旧市街', 'w': ['#e8d8b8', '#dcc49c', '#e4d6c0', '#d5bb92'], 'r': ['#b0583c', '#a24f36', '#b8654a'], 'raw': 1, 'tr': '#f4eee2', 'dk': .35},
 # 郡上八幡: pale blue-grey plaster under indigo-slate
 {'n': '藍染めの町', 'w': ['#e9ecf0', '#c9d3e3', '#f3f1ea', '#b5c3da'], 'r': ['#4d5d7d', '#56678a', '#46557a'], 'raw': 1, 'tr': '#f2f3f4', 'dk': .25},
 {'n': '朱塗りの町', 'w': ['#f3e1d3', '#efcdb8', '#f7ece2', '#e8b9a0'], 'r': ['#c4553a', '#b84c34', '#cc6043'], 'raw': 1, 'tr': '#f8f1ea', 'dk': .3},
 {'n': '黄色の町', 'w': ['#f7e3a0', '#f2d57e', '#f9edc6', '#ecca6a'], 'r': ['#b37a3a', '#a86f33', '#bd8545'], 'raw': 1, 'tr': '#fbf6e6', 'dk': .3},
 {'n': '緑の町', 'w': ['#d9e8d0', '#c3dcc0', '#eef2e6', '#b3d1b8'], 'r': ['#4f7f62', '#5a8b6c', '#467458'], 'raw': 1, 'tr': '#f3f6ef', 'dk': .25},
 {'n': '紫の町', 'w': ['#e6dcf0', '#d6c8e8', '#f2edf6', '#c8b6e0'], 'r': ['#6f5b93', '#7a66a0', '#655288'], 'raw': 1, 'tr': '#f6f2f8', 'dk': .25},
 # 川越一番街・長浜黒壁: warm black plaster and boards under grey 瓦 that reads lighter than the walls, frames a little lighter than the wall, wood doors
 {'n': '黒壁の町', 'w': W9, 'r': ['#707176', '#7a7b80', '#68696e'], 'raw': 1, 'tr': '#5e5650', 'dc': '#6a4a34', 'tx': {W9[0]: BOARD, W9[2]: BOARD}},
 # 飛騨高山さんまち: brown timber and plaster under dark brown
 {'n': '茶色の町', 'w': ['#d4b48e', '#c49f78', '#e6d5bd', '#b88f68'], 'r': ['#6f5040', '#7a5a48', '#664a3c'], 'raw': 1, 'tr': '#efe4d4', 'dc': '#5a3d2e'},
 {'n': 'オレンジの町', 'w': ['#f9d2a8', '#f5bf8a', '#fbe3c8', '#f0b07a'], 'r': ['#c0683a', '#b45f34', '#ca7444'], 'raw': 1, 'tr': '#fcf1e4', 'dk': .3},
 {'n': 'ピンクの町', 'w': ['#f6c9d4', '#f0b6c6', '#fae0e7', '#eaa7ba'], 'r': ['#b8607a', '#ad566f', '#c26b84'], 'raw': 1, 'tr': '#fcf2f5', 'dk': .3},
]

# ---- C: main's palettes, only the pointed-out problems fixed (main's softening stays, so roofs keep the app's pastel look)
WC0 = ['#e3b39a', '#d99f84', '#e8c2a8', '#cf9478']
C_FIX = {
 'れんが通り': {'w': WC0, 'r': ['#9a5a44', '#7d6f6a', '#8a5a40'], 'tx': tx(WC0, BRICK)},
 '港の白壁': {'w': ['#ffffff', '#e9eef4', '#f6f2ea', '#e3ece6'], 'r': ['#4f74a6', '#3f7a88', '#5a6f8a']},
 'パステル横丁': {'rof': {'#fff4d6': '#e0b040', '#ffd6a5': '#e08a5a', '#cdeac0': '#5fa878', '#bde0fe': '#4f8cc8'}},
 '黒壁の町': {'w': ['#4a403a', '#564b44', '#3f3632', '#5a4f47'], 'r': ['#6e6f74', '#7a7b80', '#66676c'], 'tr': '#7a716a'},
}

# ---- D (決定): C, then what was decided on the test pages (next_week.md A12)
def _mix(a, b, t):
    A, Bc = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join('%02x' % round(v + (w - v) * t) for v, w in zip(A, Bc))


def _roof(c):
    """a roof family from one colour, as the colour-choosing page made it"""
    return [c, _mix(c, '#ffffff', .06), _mix(c, '#1a1430', .06)]


WD0 = ['#a9533d', '#b45f47', '#9d4c38', '#b0583f']
WD1 = ['#fbfaf6', '#f4f1e8', '#f7f5ef', '#efece2']
D_FIX = {
 # 匠町（れんが通り）: the whole town, 屋根 赤茶・壁 赤れんが・窓わく クリーム
 'れんが通り': {'w': WD0, 'r': _roof('#8a4f3c'), 'raw': 1, 'tr': '#eadfc8', 'tx': tx(WD0, BRICK)},
 # 真野（港の白壁）: 屋根 緑青・壁 白・窓わく 白
 '港の白壁': {'w': WD1, 'r': _roof('#5f8f7e'), 'raw': 1, 'tr': '#f4f1ea'},
 # 黒壁: 一本の通りだけ (the houses on the main street; the rest of the town is an ordinary town), no shops on that street, its doors face it
 '黒壁の町': dict(B[9], st1=1),
}

# ---- anchors (main)
A_PAL_HEAD = "const PAL=[{n:'れんが通り',"
A_PAL_TAIL = "{n:'ピンクの町',w:['#ffe8ef','#ffd1df','#fff4f7','#f9c0d2'],r:['#e05a85','#c94a75','#f07aa0']}];"
A_PICK = "const pal=pick(r,PAL.slice(0,4))"
A_TPAL = "pal:soften(palI!==undefined?PAL[palI]:pal)"
N_TPAL_A = "pal:palI!==undefined?{...soften(pal),n:PAL[palI].n,st:soften(PAL[palI])}:soften(pal)"
A_SOFT = "const soften=p=>({...p,r0:p.r[0],"
N_SOFT = "const soften=p=>p.raw?{...p,r0:p.r[0]}:({...p,r0:p.r[0],"
A_MIX = "const mix=(a,b,t)=>{const A=hex(a),B=hex(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*t).toString(16).padStart(2,'0')).join('')};"
# a house's palette (A: a main-street house takes its street's), and its wall surface as a material option
PALH = {'A': "const palH=(T,o)=>o.st?T.pal.st:T.pal", 'D': "const palH=(T,o)=>o.st?T.pal.st:T.pal",
        'B': "const palH=T=>T.pal", 'C': "const palH=T=>T.pal"}
N_HELP = ("\n/* [palettes2] the palette a house is drawn from, and its wall surface (tx: 1 brick, 2 lap boards, 3 vertical boards) as a material option */\n"
          "%s,wallO=(T,o)=>{const t=palH(T,o).tx?.[o.wall];return t?{wtx:t}:undefined};")
A_MAT = "const {gnd:gk,...oo}=o||{};m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);"
N_MAT = "const {gnd:gk,wtx,...oo}=o||{};m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);if(wtx)wallTx(m,wtx);"
A_GND_END = "    m.customProgramCacheKey=()=>ok.call(m)+'|gnd'+k};\n"
N_WALLTX = (A_GND_END +
  "  /* [palettes2] a house wall's surface in its own colour, from the island coordinates on the upright faces: 1 brick (courses, each brick a shade apart,\n"
  "     the mortar a lighter brick, so the wall reads as one soft colour from afar), 2 lap boards (下見板: a soft shadow under each board), 3 vertical boards (板壁: dark joints) */\n"
  "  const wallTx=(m,k)=>{const ok=m.customProgramCacheKey;\n"
  "    m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vWTp;\\nvarying vec3 vWTn;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvWTp=transformed;vWTn=objectNormal;');\n"
  "      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vWTp;\\nvarying vec3 vWTn;\\nfloat wtH(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}')\n"
  "        .replace('#include <color_fragment>','#include <color_fragment>\\nif(abs(vWTn.y)<.5){float u=abs(vWTn.x)>.5?vWTp.z:vWTp.x,y=vWTp.y;'+[\n"
  "          'float r=floor(y/.03),v=u/.075+.5*mod(r,2.),b=floor(v),j=max(step(fract(y/.03),.14),step(fract(v),.06));diffuseColor.rgb=mix(diffuseColor.rgb*(.95+.1*wtH(vec2(r,b))),min(diffuseColor.rgb*1.22+.06,vec3(1.)),j*.6);',\n"
  "          'diffuseColor.rgb*=.88+.12*smoothstep(0.,.8,fract(y/.026));',\n"
  "          'float b=floor(u/.042);diffuseColor.rgb*=(.95+.08*wtH(vec2(b,7.)))*(1.-.3*step(fract(u/.042),.08));'][k-1]+'}')};\n"
  "    m.customProgramCacheKey=()=>ok.call(m)+'|wtx'+k};\n")
WALLS = [("box(n[0]?bd:bw,RH,n[0]?bw:bd,px,y0,pz,o.wall)", "box(n[0]?bd:bw,RH,n[0]?bw:bd,px,y0,pz,o.wall,wallO(T,o))"),
         ("box(w,h-RH,d,x0,y0+RH,z0,o.wall);", "box(w,h-RH,d,x0,y0+RH,z0,o.wall,wallO(T,o));"),
         ("else box(w,h,d,x0,y0,z0,o.wall);", "else box(w,h,d,x0,y0,z0,o.wall,wallO(T,o));")]
A_FC = "fc=al?'#c9ccd0':'#f4f1ea'"
N_FC = "fc=al?'#c9ccd0':palH(T,o).tr||'#f4f1ea'"
A_TRIM = "trim=mix(o.wall,'#ffffff',.6)"
N_TRIM = "trim=palH(T,o).tr||mix(o.wall,'#ffffff',.6)"
A_DC = "dc=['#6b3f2a','#2f4f6f','#7a2b2b','#3f5f3a','#4a4a52','#8a5a35'][Math.floor(r()*6)]"
# the r() draw for the door stays (it is the house's own stream); a palette with dc or dk only replaces its result
N_DC = "dc=(q=>palH(T,o).dc||(palH(T,o).dk!=null?mix(o.roof,'#000000',palH(T,o).dk):q))(['#6b3f2a','#2f4f6f','#7a2b2b','#3f5f3a','#4a4a52','#8a5a35'][Math.floor(r()*6)])"
A_ROOF = "wall:pick(R,T.pal.w),roof:pick(R,T.pal.r)"
# the same two draws in the same order; a palette's rof (wall → roof) only replaces the roof's result
N_ROOF = "...(w=>({wall:w,roof:(q=>T.pal.rof?.[w]||q)(pick(R,T.pal.r))}))(pick(R,T.pal.w))"
A_OEND = "aw:pick(R,['#ff5a3c','#2b8a6e','#2b6fff','#e8a33b'])};"
# A: a house on the main street (row r0, at its level) takes the street's palette, chosen from its own seed (no new draw)
N_OEND_A = (A_OEND + "\n      /* [palettes2] 一本の通り: a town with a street colour has it on its main street only, on the houses that face it at its level */"
            "if(T.pal.st&&(c.j===r0-1||c.j===r0+1)&&C[c.i][r0].t==='road'&&C[c.i][r0].e===c.e){const S=T.pal.st,w=S.w[c.o.ws%S.w.length];c.o.st=1;c.o.wall=w;c.o.roof=S.rof?.[w]||S.r[Math.floor(c.o.ws/7)%S.r.length]}")
A_SW = 'style="background:${T.pal.w[1]}"></span><span class="sw" style="background:${T.pal.r[0]}">'
N_TPAL_D = "pal:palI!==undefined?(PAL[palI].st1?{...soften(pal),n:PAL[palI].n,st:soften(PAL[palI])}:soften(PAL[palI])):soften(pal)"
N_OEND_D = N_OEND_A.replace("c.o.st=1;", "c.o.st=1;c.o.shop=false;c.o.sd=[0,r0-c.j];")
A_DOOR = "const doorOf=c=>{if(c.door)return c.door.d;"
N_DOOR = A_DOOR + "/* [palettes2] a house of the one coloured street faces it */if(c.o&&c.o.sd)return c.o.sd;"
A_LABEL, N_LABEL = "'黒壁の街並み'", "'黒壁通り'"
N_SW = 'style="background:${(T.pal.st||T.pal).w[1]}"></span><span class="sw" style="background:${(T.pal.st||T.pal).r[0]}">'

ANCHORS = (A_PAL_HEAD, A_PAL_TAIL, A_PICK, A_TPAL, A_SOFT, A_MIX, A_MAT, A_GND_END, A_FC, A_TRIM, A_DC, A_ROOF, A_OEND, A_SW) + tuple(a for a, _ in WALLS)
NEW_NAMES = ('PAL0', 'c.o.sd', '黒壁通り', 'palH', 'wallO', 'wallTx', 'vWTp', 'vWTn', 'wtH', '|wtx', 'pal.st', 'c.o.st=', 'p.raw')


def c_pal(main_rows):
    out = []
    for r in main_rows:
        r = dict(r)
        r.update(C_FIX.get(r['n'], {}))
        out.append(r)
    return out


def main_pal(h):
    """main's PAL as rows (n, w, r), read from the app itself"""
    import re
    i, j = h.find(A_PAL_HEAD), h.find(A_PAL_TAIL) + len(A_PAL_TAIL)
    rows = [{'n': n, 'w': re.findall(r"#[0-9a-f]{6}", w), 'r': re.findall(r"#[0-9a-f]{6}", rr)}
            for n, w, rr in re.findall(r"\{n:'([^']+)',w:\[([^\]]*)\],r:\[([^\]]*)\]\}", h[i:j])]
    if [r['n'] for r in rows] != [r['n'] for r in B]:
        sys.exit('main PAL is not the 13 palettes this patch expects')
    return rows


def once(h, a, b):
    n = h.count(a)
    if n != 1:
        sys.exit(f'anchor x{n}: {a[:80]!r}')
    return h.replace(a, b)


def check(h):
    for a in ANCHORS:
        if h.count(a) != 1:
            sys.exit(f'anchor x{h.count(a)}: {a[:80]!r}')
    for s in NEW_NAMES:
        if s in h:
            sys.exit(f'name already in use: {s}')
    if not 0 <= h.find(A_PAL_HEAD) < h.find(A_PAL_TAIL):
        sys.exit('PAL anchors out of order')
    return main_pal(h)


def patch(h, v):
    rows = check(h)
    i, j = h.find(A_PAL_HEAD), h.find(A_PAL_TAIL) + len(A_PAL_TAIL)
    if v == 'C':
        h = h[:i] + pal_js(c_pal(rows)) + h[j:]
    elif v == 'D':
        # a town without a street colour draws C's four (as decided: 案C); the towns of 匠・真・黒 take the decided ones
        cr = c_pal(rows)
        h = h[:i] + pal_js([dict(r, **D_FIX.get(r['n'], {})) for r in cr]) + '\n' + pal_js(cr[:4], 'PAL0') + h[j:]
        h = once(h, A_PICK, "const pal=pick(r,PAL0)")
        h = once(h, A_SOFT, N_SOFT)
        h = once(h, A_TPAL, N_TPAL_D)
        h = once(h, A_OEND, N_OEND_D)
        h = once(h, A_SW, N_SW)
        h = once(h, A_DOOR, N_DOOR)
        if h.count(A_LABEL) != 3:
            sys.exit('label x%d' % h.count(A_LABEL))
        h = h.replace(A_LABEL, N_LABEL)
    else:
        # the four palettes an ordinary town draws stay main's own
        h = h[:i] + pal_js(B) + '\n' + pal_js(rows[:4], 'PAL0') + h[j:]
        h = once(h, A_PICK, "const pal=pick(r,PAL0)")
        h = once(h, A_SOFT, N_SOFT)
    if v == 'A':
        h = once(h, A_TPAL, N_TPAL_A)
        h = once(h, A_OEND, N_OEND_A)
        h = once(h, A_SW, N_SW)
    h = once(h, A_MIX, A_MIX + N_HELP % PALH[v])
    h = once(h, A_MAT, N_MAT)
    h = once(h, A_GND_END, N_WALLTX)
    for a, b in WALLS:
        h = once(h, a, b)
    h = once(h, A_FC, N_FC)
    h = once(h, A_TRIM, N_TRIM)
    h = once(h, A_DC, N_DC)
    h = once(h, A_ROOF, N_ROOF)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    ap.add_argument('--variant', choices=['A', 'B', 'C', 'D'])
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    h = open(a.src, encoding='utf-8').read()
    if a.check:
        check(h)
        print('check ok: every anchor found exactly once')
        return
    if a.variant is None or not a.o:
        sys.exit('need --variant A|B|C and -o OUT (or --check)')
    out = os.path.realpath(a.o)
    if out == MAIN or out.startswith(os.path.dirname(MAIN) + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf-8').write(patch(h, a.variant))
    print(f'wrote {a.o} (variant {a.variant})')


if __name__ == '__main__':
    main()

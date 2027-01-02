#!/usr/bin/env python3
"""Build the catalog page (index.html) from a copy of main (index_orig.html) + cat.css + cat_body.html + items.js + cat.js.
Every replacement must match exactly once."""
import hashlib, pathlib, datetime, sys
D = pathlib.Path(__file__).parent
src = (D / 'index_orig.html').read_text()
md5 = hashlib.md5(src.encode()).hexdigest()
h = src

def rep(a, b):
    global h
    n = h.count(a)
    if n != 1:
        sys.exit(f'anchor x{n}: {a[:70]}')
    h = h.replace(a, b)

# --- renderer hooks (inside the three.js closure) ---
# landmark positions of the town being built
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;",
    "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;R3.lms.push([k,x,y,z,face,S]);")
rep("R3.buildGen=function*(T){WT.yc=0;", "R3.buildGen=function*(T){R3.lms=[];WT.yc=0;")
# a catalog view keeps its own target height (the app lowers the target toward the town when zoomed in)
rep("    {const dy=eyeY(camera.position.distanceTo(controls.target),",
    "    if(!R3.catOn){const dy=eyeY(camera.position.distanceTo(controls.target),")
# build a town at once (no reveal, no curtain), then cut straight to the given framing
rep("R3.resetView=()=>{firstFit=true};",
    "R3.resetView=()=>{firstFit=true};"
    "R3.cat=(T,F)=>{R3.rvStop();R3.catOn=false;firstFit=true;const g=R3.buildGen(T);R3.busy=g;try{for(const _ of g);}finally{R3.busy=null}"
    "anim.forEach(f=>{try{f(performance.now())}catch(e){}});R3.catFrame(T,F);draw(performance.now())};"
    # the framing of a card, also used when the town on show is made again with its letting-down
    "R3.catFrame=(T,F)=>{controls.autoRotate=false;rotLeft=0;zoomTo=null;zf=null;controls.minDistance=Math.min(controls.minDistance,.45);"
    "const P=F&&F(T,R3.lms,world,N);"
    "if(P&&P.sky){const o=camera.position.clone().sub(controls.target),az=Math.atan2(o.x,o.z),d=o.length()*P.k,t=controls.target.clone();t.y+=P.dy*N;const el=P.el;controls.target.copy(t);camera.position.set(t.x+d*Math.cos(el)*Math.sin(az),t.y+d*Math.sin(el),t.z+d*Math.cos(el)*Math.cos(az));camera.lookAt(t);R3.catOn=true}"
    "else if(P){world.updateMatrixWorld(true);const t=world.localToWorld(new THREE.Vector3(P.x,P.y,P.z)),el=P.el,d=P.d,az=P.az;"
    "controls.target.copy(t);camera.position.set(t.x+d*Math.cos(el)*Math.sin(az),t.y+d*Math.sin(el),t.z+d*Math.cos(el)*Math.cos(az));camera.lookAt(t);R3.catOn=true}"
    "controls.update()};"
    "R3.home=()=>{R3.catOn=false};")
rep("car.userData.nosnow=1;car.userData.rvCar=1;car.rotation.order='YXZ'","car.userData.nosnow=1;car.userData.rvCar=1;car.userData.km=km;car.rotation.order='YXZ'")
# taps on the 3D view open the app's own cards and reactions here too: the guide's start without its tour (tgo) is handed out
rep("return {go,stop,place:tplace,tick,list,glides:", "return {go,stop,tgo,place:tplace,tick,list,glides:")
# --- the app's opening, demo and how-to are not used here ---
rep("}else play()};introPlay(IH);", "}else play()};")
rep("\nintroDemo();\n", "\n")
rep("{const W0=$('opw'),vp=$('op'),", "if(0){const W0=$('opw'),vp=$('op'),")
lines = h.split('\n')
i = [k for k, l in enumerate(lines) if l.startswith('<div id="opw" class="opw">')]
assert len(i) == 1
del lines[i[0]]
h = '\n'.join(lines)
rep('<div class="fig pre" id="fig">', '<div class="fig" id="fig">')
rep('<div id="intro" class="intro">', '<div id="intro" class="intro" hidden>')
# title line: the page's own
today = datetime.date.today().isoformat()
rep('<h1><span class="tac">名前</span>からできる<span class="tcm">、</span>世界に<span class="tac">一つのまち</span></h1>',
    f'<h1><span class="tac">名前からできるまち</span>：今の全部の要素</h1><p class="ver">アプリ版 {md5[:8]}・{today}</p>')
rep('<title>名前からできる、世界に一つのまち</title>', '<title>名前からできるまち：今の全部の要素</title><meta name="claude:search" content="A catalog of every element the 3D town app can show: landmarks, houses, lot uses, trees, flowers, fields, water, vehicles, sky, seasons and times, palettes and people. Pick a card in the grouped list and the 3D view beside it shows a town that has that element, close up, ready to orbit and zoom.">')
# --- the cards whose text changes with the town (read from the app's own card table) ---
import html, re, json
def card_variants(src):
    i = src.index('const CARD={'); out = []; data = {}
    COND = {'lit': '夕方と夜', '!lit': '朝と昼', 'night': '夜', '!night': '夜でないとき', 'dusk': '夕方', '!dusk': '夕方でないとき', 'noon': '昼', 'tw': '朝と夕方', '!tw': '昼と夜',
            'sea': '海辺のまち', '!sea': '海辺でないまち', 'water': '海か川のあるまち', '!water': '海も川もないまち', 'whale': '鯨のいる海', '!whale': '鯨のいない海', 'calm': '凪の海', '!calm': '凪でない海',
            'xing': '踏切のあるまち', 'small': '小さな村', 'big': '大きな町', 'edgefall': '島のふちから落ちる滝', 'ring': 'うきわの人がいる浜',
            'gull': '鳥がカモメ', 'swallow': '鳥がツバメ', 'sparrow': '鳥がスズメ', 'muku': '鳥がムクドリ',
            'fr_mikan': 'みかん畑', 'fr_yuzu': 'ゆず畑', 'fr_biwa': 'びわ畑', 'fr_anzu': 'あんず畑', 'fr_sumomo': 'すもも畑', 'fr_kurumi': 'くるみ畑', 'fr_nashi': '梨畑'}
    pal = re.findall(r"\{n:'([^']+)',w:\[", src[src.index('const PAL=['):src.index('const PAL=[') + 6000])
    def cond(c):
        def one(x):
            if x in COND: return COND[x]
            neg = x.startswith('!'); y = x[1:] if neg else x
            if y.startswith('pal_'): t = '街並みが「%s」' % pal[int(y[4:])]
            elif y in COND: t = COND[y]
            else: t = y
            return t + ('でない' if neg else '')
        return ' かつ '.join(one(x) for x in c.split('&'))
    for m in re.finditer(r"\n      ([a-zA-Z_0-9]+):\{(?:t:'([^']*)'|get t\(\)\{[^}]*\}),l:\[", src[i:i + 200000]):
        k, title = m.group(1), m.group(2) or m.group(1); j = i + m.end(); d = 1; e = j
        while d:
            ch = src[e]
            if ch == "'":
                e = src.index("'", e + 1)
            elif ch == '[': d += 1
            elif ch == ']': d -= 1
            e += 1
        body = src[j:e - 1]; rows = []; pos = 0
        for it in re.finditer(r"\['([^']+)','([^']*)'\]|'([^']*)'", body):
            rows.append((it.group(1), it.group(2)) if it.group(1) else (None, it.group(3)))
        if not any(c for c, _ in rows): continue
        txt = lambda x: html.escape(x.replace('\\n', ''))
        data[k] = [[None if c is None else cond(c), x.replace('\\n', '')] for c, x in rows]
        li = ''.join('<li><b class="%s">%s</b>%s</li>' % ('cva' if c is None else 'cvc', 'いつも' if c is None else html.escape(cond(c)), txt(x)) for c, x in rows)
        out.append('<details><summary>%s<small>文が%dとおり</small></summary><ul>%s</ul></details>' % (html.escape(title), sum(1 for c, _ in rows if c), li))
    return '<div class="sec" id="s-cvar"><h2>カードの文が変わるもの<small>%d</small></h2><p class="note">まちの時間・季節・場所などで、説明カードの文が変わるものです。「いつも」はどのまちでも出る文、色つきの条件はそのときだけ出る文です。</p>%s</div>' % (len(out), ''.join(out)), data
CVAR, CVDATA = card_variants(src)
# catalog list after the 3D view
rep('\n<div class="grid">\n', '\n' + (D / 'cat_body.html').read_text().replace('<div id="secs"></div>', '<div id="secs"></div>' + CVAR) + '\n<div class="grid">\n')
rep('</head>', '<style>\n' + (D / 'cat.css').read_text() + '\n</style>\n</head>')
rep("renderSaved();setMode('one');\n",
    "renderSaved();setMode('one');\nconst CAT_CVAR=" + json.dumps(CVDATA, ensure_ascii=False) + ";\n" + (D / 'items.js').read_text() + '\n' + (D / 'cat.js').read_text() + '\n')
(D / 'index.html').write_text(h)
print('ok', md5, len(h))

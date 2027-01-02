#!/usr/bin/env python3
# builds the private test page carstuck.html: the user's walkers build (main + fix_walkers.py --variant 4, where the gridlock was seen)
# + fix_carstuck.py with its rule switched by window.__CSV (#v0 = as now, #v1 = 交差点の先詰まり禁止), plus a small panel:
# variant cards, two towns where the gridlock forms, and a fast-forward (x1 / x8) so it can be seen within a minute.
import hashlib, os, subprocess, sys, tempfile
D = '/home/user/proposals/carstuck/'
sys.path.insert(0, D)
import fix_carstuck as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('main md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
tmp = tempfile.mktemp(suffix='.html', dir=D + 'work')
subprocess.run([sys.executable, '/home/user/proposals/walkers/fix_walkers.py', '--variant', '4', '--src', D + 'index_orig.html', '-o', tmp], check=True, stdout=subprocess.DEVNULL)
t = open(tmp, encoding='utf-8').read(); os.remove(tmp)
print('walkers build md5', hashlib.md5(t.encode('utf-8')).hexdigest())
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(1):
    rep(a, b.replace("if(c.s<sg.len-.3&&!csRoom(", "if(window.__CSV&&c.s<sg.len-.3&&!csRoom("))
# page hooks: variant from the hash before anything is built; fast-forward (sub-steps of the frame's animations, each at most 50 ms); open a given town
rep("<script type=\"module\">", "<script>window.__CSV=+((location.hash.match(/^#v(\\d)$/)||[0,1])[1]);window.__CSF=1;addEventListener('hashchange',()=>location.reload());</script>\n<script type=\"module\">")
rep("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;draw(t)}",
    "let csVT=null,csLT=null;function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;/* [carstuck page] fast-forward */const f=window.__CSF||1;if(csVT===null){csVT=t;csLT=t}const e=Math.min(100,t-csLT)*f;csLT=t;const n=Math.ceil(e/50);for(let k=1;k<n;k++)anim.forEach(g=>g(csVT+e*k/n));csVT+=e;draw(csVT)}")
rep("renderSaved();setMode('one');", "renderSaved();setMode('one');window.__csGo=(n,b)=>{setMode('one');$('n1').value=n;$('b1').value=b;update();go()};")
CARDS = [(0, '現在', '空きがなくても交差点に入り、箱の中で止まる'), (1, '先詰まり禁止', '先に止まれる場所がある時だけ交差点に入る（道路交通法 第50条）')]
TOWNS = [('勇町', '2000-06-24'), ('直桜', '2000-07-18')]
css = ("#csp{position:fixed;right:8px;bottom:8px;z-index:50;font:13px/1.35 system-ui,sans-serif;color:#2e2a24;display:flex;flex-direction:column;gap:6px;max-width:250px}"
       "#csp .c{background:#fbf6ec;border:2px solid #d9cdb6;border-radius:8px;padding:6px 8px;cursor:pointer}#csp .c.on{border-color:#c0512b;background:#fff1e6}"
       "#csp .c b{display:block}#csp .r{display:flex;gap:4px;flex-wrap:wrap}#csp button{font:inherit;background:#fbf6ec;border:1px solid #cbbd9f;border-radius:6px;padding:3px 7px;cursor:pointer;color:#2e2a24}"
       "#csp button.on{background:#c0512b;color:#fff;border-color:#c0512b}")
cards = ''.join('<div class="c" data-v="%d"><b>%d %s</b>%s</div>' % (v, v, n, d) for v, n, d in CARDS)
towns = ''.join('<button data-n="%s" data-b="%s">%s</button>' % (n, b, n) for n, b in TOWNS)
panel = ('<style>' + css + '</style><div id="csp">' + cards + '<div class="r">' + towns + '</div><div class="r"><button data-f="1">×1</button><button data-f="8">×8</button></div></div>'
         "<script>{const P=document.getElementById('csp');P.querySelectorAll('.c').forEach(e=>{e.classList.toggle('on',+e.dataset.v===window.__CSV);e.onclick=()=>{location.hash='#v'+e.dataset.v}});"
         "const fb=[...P.querySelectorAll('[data-f]')],sf=()=>fb.forEach(b=>b.classList.toggle('on',+b.dataset.f===window.__CSF));fb.forEach(b=>b.onclick=()=>{window.__CSF=+b.dataset.f;sf()});sf();"
         "P.querySelectorAll('[data-n]').forEach(b=>b.onclick=()=>{const f=()=>window.__csGo?window.__csGo(b.dataset.n,b.dataset.b):setTimeout(f,200);f()})}</script>")
rep("</body>", panel + "\n</body>")
rep("<title>名前からできるまち</title>", "<title>車が止まったまま動かない（交差点の先詰まり）</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy: cars gridlocked between two signalled crossroads, compared with a fix where a car enters a crossroads only if there is room for it beyond (交差点の先詰まり禁止).\">")
open(D + 'carstuck.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))

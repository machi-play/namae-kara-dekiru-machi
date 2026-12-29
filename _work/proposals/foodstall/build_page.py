#!/usr/bin/env python3
"""Builds the private test page page/ (index.html switcher + v0..v3.html) from the frozen copy index_orig.html:
v0 = the app unchanged, vN = fix_foodstall.py --variant N. Each vN.html is the catalog page (work/cat) opened on 野外ステージ.
Hash of vN.html: #<time>-<view>, time day|eve|night (or 昼|夕方|夜), view far (the catalog's view) | near (close to the stall)."""
import hashlib, pathlib, subprocess, sys
D = pathlib.Path('/home/user/proposals/foodstall')
SRC = D / 'index_orig.html'
print('source md5', hashlib.md5(SRC.read_bytes()).hexdigest())
(D / 'page').mkdir(exist_ok=True)
HOOK = ("<script>{/* [test page] open on 野外ステージ at the time and view in the hash, and follow later hash changes */let k=-1;"
        "const ap=()=>{let [t,w]=decodeURIComponent(location.hash.slice(1)).split('-');t={day:'昼',eve:'夕方',night:'夜'}[t]||t||'昼';"
        "CAT_ITEMS_ALL[k].f=w==='near'?window.__nearF:window.__farF;const b=document.querySelector(`#stbar button[data-t=\"${t}\"]`);window.__catK=k;b.setAttribute('aria-pressed','false');b.click()};"
        "const go=()=>{if(window.__catK!==0||!window.CAT_ITEMS_ALL){setTimeout(go,300);return}k=CAT_ITEMS_ALL.findIndex(i=>i.n==='野外ステージ');"
        "window.__farF=CAT_ITEMS_ALL[k].f;window.__nearF={obj:'o.userData.fstall',abs:1,dy:-.17,el:18,d:1.4,get az(){return window.__stF*180/Math.PI-20}};"
        "ap();addEventListener('hashchange',ap)};go()}</script></body>")
for v in range(4):
    w = D / 'work' / f'main_v{v}.html'
    if v:
        subprocess.run([sys.executable, str(D / 'fix_foodstall.py'), '--variant', str(v), '--src', str(SRC), '-o', str(w)], check=True)
    else:
        w.write_text(SRC.read_text())
    out = D / 'page' / f'v{v}.html'
    subprocess.run([sys.executable, str(D / 'work/cat/build_page.py'), str(w), str(out)], check=True)
    h = out.read_text()
    # page-only hooks: mark the stall's roof and keep the stage's facing, so the close view can find the stall and look at its front
    a = 'aw.rotation.x=.1;'
    assert h.count(a) == 1
    h = h.replace(a, a + 'aw.userData.fstall=1;')
    a = 'function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();'
    assert h.count(a) == 1
    h = h.replace(a, a + "if(k==='stage')window.__stF=face;")
    assert h.count('</body>') == 1
    h = h.replace('</body>', HOOK)
    out.write_text(h)
print('ok')

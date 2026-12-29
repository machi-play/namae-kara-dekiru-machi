#!/usr/bin/env python3
"""Builds the two private test pages from the frozen copy index_orig.html (main, md5 recorded below):
  page_stall/  v0 = the app unchanged, vN = fix_foodstall.py --variant N + fix_stallkeeper.py --variant N  (catalog page opened on 野外ステージ)
  page_arcade/ v0 = the app unchanged, vN = fix_arcadestaff.py --variant N                              (catalog page opened on 商店街)
Each vN.html is the catalog page (work/cat_sk1/build_page.py, with two test-only camera hooks: a close view may stay low and off-centre).
Hash of vN.html: #<season>-<time>-<view>; view far (the catalog's view) | near (close to the keeper / along the lane)."""
import hashlib, pathlib, re, subprocess, sys
D = pathlib.Path('/home/user/proposals/staff')
SRC = D / 'index_orig.html'
md5 = hashlib.md5(SRC.read_bytes()).hexdigest()
print('source md5', md5)
PY = sys.executable
CAT = D / 'work/catsrc/build_page.py'

# page-only: open the item at the season, time and view in the hash (and follow later hash changes); the near view keeps its low eye
HOOK = ("<script>{/* [test page] open on %(item)s at the season, time and view in the hash */let k=-1;"
        "const ap=()=>{let [s,t,w]=decodeURIComponent(location.hash.slice(1)).split('-');const it=CAT_ITEMS_ALL[k];"
        "it.o=Object.assign({},it.o||{},{season:s||'春',time:t||'昼'});window.__nolift=w==='near';window.__n=0;"
        "it.f=w==='near'?%(near)s:window.__farF;window.__catShow(k)};"
        "const go=()=>{if(window.__catK!==0||!window.CAT_ITEMS_ALL){setTimeout(go,300);return}k=CAT_ITEMS_ALL.findIndex(i=>i.n==='%(item)s');window.__pk=k;"
        "window.__farF=CAT_ITEMS_ALL[k].f;ap();addEventListener('hashchange',ap)};go()}</script></body>")
# the near views: in front of the stall, a little to the side; along the lane, from the gate end toward the greengrocer
NEAR_STALL = ("{obj:'o.userData.fstall&&(()=>{let q=o;while(q&&q.userData.S===undefined)q=q.parent;CAT_ITEMS_ALL[window.__pk].f.az=(q?q.rotation.y:0)*180/Math.PI+12;return true})()',"
              "abs:1,az:12,el:24,d:1.2,dy:-.24}")
NEAR_ARC = ("{obj:'o.userData.arcgate&&(()=>{let q=o;while(q&&q.userData.S===undefined)q=q.parent;CAT_ITEMS_ALL[window.__pk].f.az=(q?q.rotation.y:0)*180/Math.PI+22;return true})()',"
            "abs:1,az:22,el:22,d:1.9,dy:-.1}")


def page(name, item, near, outs, mark):
    P = D / name
    P.mkdir(exist_ok=True)
    for v, w in outs.items():
        out = P / f'v{v}.html'
        subprocess.run([PY, str(CAT), str(w), str(out)], check=True)
        h = mark(out.read_text())
        assert h.count('</body>') == 1
        h = h.replace('</body>', HOOK % {'item': item, 'near': near})
        out.write_text(h)


def mark_stall(h):
    # page-only: mark the FOOD board, so the near view can find the stall and look at its front
    n = len(re.findall(r"sign\('FOOD','#ff5a3c','#ffffff',\.3,\.065,\.66,\.(33|39),\.772\);", h))
    assert n == 1, n
    return re.sub(r"(sign\('FOOD','#ff5a3c','#ffffff',\.3,\.065,\.66,\.(?:33|39),\.772\));", r"\1.userData.fstall=1;", h)


def mark_arc(h):
    # page-only: mark the arcade's lane paving, so the near view can find the arcade
    a = "pl.position.set(0,.036,0);pl.receiveShadow=true;g.add(pl)}"
    assert h.count(a) == 1
    return h.replace(a, "pl.position.set(0,.036,0);pl.receiveShadow=true;pl.userData.arcgate=1;g.add(pl)}")


W = D / 'work'
for v in (1, 2, 3):
    subprocess.run([PY, '/home/user/proposals/foodstall/fix_foodstall.py', '--variant', str(v), '--src', str(SRC), '-o', str(W / f'fs_v{v}.html')], check=True)
    subprocess.run([PY, str(D / 'fix_stallkeeper.py'), '--variant', str(v), '--src', str(W / f'fs_v{v}.html'), '-o', str(W / f'sk_v{v}.html')], check=True)
for v in (1, 2):
    subprocess.run([PY, str(D / 'fix_arcadestaff.py'), '--variant', str(v), '--src', str(SRC), '-o', str(W / f'ar_v{v}.html')], check=True)
page('page_stall', '野外ステージ', NEAR_STALL, {0: SRC, 1: W / 'sk_v1.html', 2: W / 'sk_v2.html', 3: W / 'sk_v3.html'}, mark_stall)
page('page_arcade', '商店街', NEAR_ARC, {0: SRC, 1: W / 'ar_v1.html', 2: W / 'ar_v2.html'}, mark_arc)
print('ok')

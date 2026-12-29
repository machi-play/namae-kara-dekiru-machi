# builds the private test page (page/index.html + page/v0..v4.html) from the frozen copy of the app (index_orig.html) and fix_templeflicker.py; each copy makes 悟 (April) through the form
# and looks at the pagoda and the precinct. #v0 = the app unchanged, #v1..#v4 = the variants.
import hashlib, os, subprocess, sys
D = '/home/user/proposals/templeflicker/'
ORIG = D + 'index_orig.html'
print('source md5', hashlib.md5(open(ORIG, 'rb').read()).hexdigest())
os.makedirs(D + 'page', exist_ok=True)
AUTO = """<script>
/* [templeflicker page] make 悟 (April, one person: the temple) through the form, then look at the pagoda and the precinct from the west side (eye and target in the temple's local frame) */
(async()=>{const S=ms=>new Promise(r=>setTimeout(r,ms)),$=id=>document.getElementById(id);while(!(window.__THREE&&$('igo')))await S(200);await S(1000);
 $('igo').click();await S(800);$('m1').click();await S(300);$('n1').value='悟';$('n1').dispatchEvent(new Event('input',{bubbles:true}));const m=$('b1m');m.value=[...m.options].find(o=>/^4/.test(o.textContent)||o.value==='4'||o.value==='04').value;m.dispatchEvent(new Event('change',{bubbles:true}));
 await S(500);while($('go').classList.contains('wait'))await S(200);$('go').click();let L;while(!(L=(window.__lms||[]).find(l=>l[0]==='temple')))await S(300);while(!$('mk').hidden||!$('done').hidden)await S(300);await S(1500);
 const THREE=window.__THREE,[,x,y,z,f]=L,Wd=window.__world;Wd.updateMatrixWorld(true);
 const w=q=>Wd.localToWorld(new THREE.Vector3(...q).applyAxisAngle(new THREE.Vector3(0,1,0),f).add(new THREE.Vector3(x,y,z)));
 const c=window.__cam,ct=window.__ctl;c.position.copy(w([-1.75,0.55,0.35]));ct.target.copy(w([-0.66,0.45,-0.38]));ct.update()})();
</script>"""
HOOKS = [("const controls=new OrbitControls(camera,cvs);", "window.__THREE=THREE;window.__cam=camera;window.__ctl=controls;"),
         ("B=new Map();anim=[];fade=[];", "window.__world=world;"),
         ("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "(window.__lms=window.__lms||[]).push([k,x,y,z,face,S]);")]
for v in (0, 1, 2, 3, 4):
    out = D + 'work/page_v%d.html' % v
    subprocess.run([sys.executable, D + 'fix_templeflicker.py', '--variant', str(v), '--src', ORIG, '-o', out], check=True)
    t = open(out, encoding='utf-8').read()
    for a, b in HOOKS:
        assert t.count(a) == 1, a
        t = t.replace(a, a + b)
    assert t.count('</body>') == 1
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(t.replace('</body>', AUTO + '\n</body>'))
CARDS = [('v0', '0 現在', 'いまのお寺'), ('v1', '1 面戸板で閉じる', '屋根と桁のすき間を板でふさぐ・本堂正面の高欄を外す・鐘楼に四方の貫・松の枝は幹から（唐招提寺金堂の面戸板）'),
         ('v2', '2 境内を地面の高さに', '1＋石の基壇と石段をなくし、敷石をまわりの地面と同じ高さに（門まで段差なし）'),
         ('v3', '3 朱塗りの五重塔', '2＋組物・垂木・高欄・扉のある一続きの塔（浅草寺・日光東照宮の五重塔）'),
         ('v4', '4 素木の五重塔', '2＋同じ作りを古い木地と白壁で、逓減を強めに（東寺・法隆寺の五重塔）')]
cards = ''.join('<a class="c" href="#%s" data-v="%s"><b>%s</b><span>%s</span></a>' % (k, k, n, d) for k, n, d in CARDS)
open(D + 'page/index.html', 'w', encoding='utf-8').write("""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><title>お寺の軒・境内・五重塔</title><meta name="claude:search" content="A test page comparing variants of the temple in a low-poly 3D town: the current temple, closed eave gaps, a precinct level with the ground, and two five-storey pagoda designs. Cards along the top switch the variant shown in the 3D view below.">
<style>body{margin:0;font-family:sans-serif;background:#f4efe6;color:#2b2620;display:flex;flex-direction:column;height:100vh}
#bar{display:flex;gap:8px;padding:8px}.c{flex:1;padding:8px 10px;border:2px solid #d8cfc0;border-radius:10px;background:#fff;color:inherit;text-decoration:none;display:flex;flex-direction:column;gap:2px}
.c.on{border-color:#c8402a;background:#fff6ef}.c span{font-size:12px;color:#6b5f52}iframe{flex:1;border:0;width:100%}</style></head>
<body><div id="bar">""" + cards + """</div><iframe id="f"></iframe>
<script>const f=document.getElementById('f');const go=()=>{const v=(location.hash.slice(1)||'v0');document.querySelectorAll('.c').forEach(c=>c.classList.toggle('on',c.dataset.v===v));f.src=v+'.html'};addEventListener('hashchange',go);go()</script>
</body></html>
""")
print('ok')

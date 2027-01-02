# builds the private test page (page/index.html + page/v0.html .. v4.html) from the frozen copy of the app (index_orig.html) and fix_pinesnow.py.
# Each app copy gets three page hooks (THREE, camera, controls, world, landmark spots) and on load makes 悟 (temple; born in January, so winter)
# with the camera on the temple's pine. #v0 = the app unchanged, #v1..#v4 = the variants.
import hashlib, os, subprocess, sys
D = '/home/user/proposals/pinesnow/'
ORIG = D + 'index_orig.html'
print('source md5', hashlib.md5(open(ORIG, 'rb').read()).hexdigest())
os.makedirs(D + 'page', exist_ok=True)
AUTO = """<script>
/* [pinesnow page] make 悟 (January, one person: the temple, in snow) through the form, then look at the temple's pine (eye and target in the temple's local frame) */
(async()=>{const S=ms=>new Promise(r=>setTimeout(r,ms)),$=id=>document.getElementById(id);while(!(window.__THREE&&$('igo')))await S(200);await S(1000);
 $('igo').click();await S(800);$('m1').click();await S(300);$('n1').value='悟';$('n1').dispatchEvent(new Event('input',{bubbles:true}));const m=$('b1m');m.value=[...m.options].find(o=>/^1月?$/.test(o.textContent.trim())||o.value==='1'||o.value==='01').value;m.dispatchEvent(new Event('change',{bubbles:true}));
 await S(500);while($('go').classList.contains('wait'))await S(200);window.__lms=[];$('go').click();let L;while(!(L=(window.__lms||[]).find(l=>l[0]==='temple')))await S(300);while(!$('mk').hidden||!$('done').hidden)await S(300);await S(1500);
 const THREE=window.__THREE,[,x,y,z,f]=L,Wd=window.__world;Wd.updateMatrixWorld(true);
 const w=q=>Wd.localToWorld(new THREE.Vector3(...q).applyAxisAngle(new THREE.Vector3(0,1,0),f).add(new THREE.Vector3(x,y,z)));
 const c=window.__cam,ct=window.__ctl;ct.minDistance=Math.min(ct.minDistance,.5);/* let the camera come close to the tree */c.position.copy(w([-0.05,1.35,1.9]));ct.target.copy(w([-0.62,0.56,0.38]));ct.update()})();
</script>"""
HOOKS = [("const controls=new OrbitControls(camera,cvs);", "window.__THREE=THREE;window.__cam=camera;window.__ctl=controls;"),
         ("B=new Map();anim=[];fade=[];", "window.__world=world;"),
         ("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "(window.__lms=window.__lms||[]).push([k,x,y,z,face,S]);")]
for v in range(5):
    out = D + 'work/page_v%d.html' % v
    subprocess.run([sys.executable, D + 'fix_pinesnow.py', '--variant', str(v), '--src', ORIG, '-o', out], check=True)
    t = open(out, encoding='utf-8').read()
    for a, b in HOOKS:
        assert t.count(a) == 1, a
        t = t.replace(a, a + b)
    assert t.count('</body>') == 1
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(t.replace('</body>', AUTO + '\n</body>'))
CARDS = [('v0', '0 現在', 'いまの冬の松: 葉の玉ぜんぶが灰白色'),
         ('v1', '1 綿帽子', '葉の玉は緑のまま、上に厚く丸い雪がのり少し張り出す (庭木の綿帽子)'),
         ('v2', '2 薄雪', '上の面だけにまだらな薄い雪、緑がすけて見える (初雪の朝の松)'),
         ('v3', '3 雪の塊', '緑の上にぽってりした雪のかたまり (円山応挙「雪松図屏風」)'),
         ('v4', '4 雪吊り', '1 に、幹の上へ柱を立て縄を円すい形に張る (兼六園 唐崎松)')]
cards = ''.join('<a class="c" href="#%s" data-v="%s"><b>%s</b><span>%s</span></a>' % (k, k, n, d) for k, n, d in CARDS)
open(D + 'page/index.html', 'w', encoding='utf-8').write("""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>お寺の松の雪</title>
<meta name="claude:search" content="A test page comparing ways to show snow on a cloud-pruned Japanese black pine in a small low-poly 3D town. Cards switch between the current look and four variants: a thick snow cap, a light powdering, snow clumps, and rope supports (yukitsuri). Each card loads the town in winter with the camera on the temple pine.">
<style>body{margin:0;font-family:sans-serif;background:#f4efe6;color:#2b2620;display:flex;flex-direction:column;height:100vh}
#bar{display:flex;flex-wrap:wrap;gap:8px;padding:8px}.c{flex:1 1 150px;padding:8px 10px;border:2px solid #d8cfc0;border-radius:10px;background:#fff;color:inherit;text-decoration:none;display:flex;flex-direction:column;gap:2px}
.c.on{border-color:#c8402a;background:#fff6ef}.c span{font-size:13px;color:#6b5f52}iframe{flex:1;border:0;width:100%}</style></head>
<body><div id="bar">""" + cards + """</div><iframe id="f" title="town"></iframe>
<script>const f=document.getElementById('f');const go=()=>{const v=(location.hash.slice(1)||'v1');document.querySelectorAll('.c').forEach(c=>c.classList.toggle('on',c.dataset.v===v));f.src=v+'.html'};addEventListener('hashchange',go);go()</script>
</body></html>
""")
print('ok')

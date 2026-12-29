# builds the private test page (page/index.html + page/v0.html, v1.html) from the frozen copy of the app (index_orig.html) and fix_cloudfade.py;
# each copy makes 空 (May: a seaside town with clouds) through the form and turns the town slowly (自動回転), so clouds pass in front of the town and come back.
# #v0 = the app unchanged, #v1 = the fix.
import hashlib, os, subprocess, sys
D = '/home/user/proposals/cloudfade/'
ORIG = D + 'index_orig.html'
print('source md5', hashlib.md5(open(ORIG, 'rb').read()).hexdigest())
os.makedirs(D + 'page', exist_ok=True)
AUTO = """<script>
/* [cloudfade page] make 空 (May) through the form, then let the town turn slowly so the clouds cross in front of it and come back */
(async()=>{const S=ms=>new Promise(r=>setTimeout(r,ms)),$=id=>document.getElementById(id);while(!$('igo'))await S(200);await S(1000);
 $('igo').click();await S(800);$('m1').click();await S(300);$('n1').value='空';$('n1').dispatchEvent(new Event('input',{bubbles:true}));const m=$('b1m');m.value='5';m.dispatchEvent(new Event('change',{bubbles:true}));
 await S(500);while($('go').classList.contains('wait'))await S(200);$('go').click();await S(800);while(!$('mk').hidden||!$('done').hidden)await S(300);await S(2500);
 if($('rotA').getAttribute('aria-pressed')!=='true')$('rotA').click()})();
</script>"""
for v in (0, 1):
    out = D + 'work/page_v%d.html' % v
    subprocess.run([sys.executable, D + 'fix_cloudfade.py', '--variant', str(v), '--src', ORIG, '-o', out], check=True)
    t = open(out, encoding='utf-8').read()
    assert t.count('</body>') == 1
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(t.replace('</body>', AUTO + '\n</body>'))
CARDS = [('v0', '0 現在', 'いまの雲（もどってくるとき、丸い玉が透けて重なって見え、そのあと急に形が変わる）'),
         ('v1', '1 ひとつの雲のまま薄く', '雲がひとかたまりのまま薄くなり、また濃くなる。形はずっと同じ。町の端ぎりぎりでちらつかない（アニメの雲を一枚の絵として薄くするやり方）')]
cards = ''.join('<a class="c" href="#%s" data-v="%s"><b>%s</b><span>%s</span></a>' % (k, k, n, d) for k, n, d in CARDS)
open(D + 'page/index.html', 'w', encoding='utf-8').write("""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><title>雲が消えて、また現れるとき</title><meta name="claude:search" content="A test page comparing how clouds in a low-poly 3D town fade out in front of the town and come back: the current clouds, and clouds that fade as one piece and keep their shape. Cards along the top switch the version shown in the 3D view below.">
<style>body{margin:0;font-family:sans-serif;background:#f4efe6;color:#2b2620;display:flex;flex-direction:column;height:100vh}
#bar{display:flex;gap:8px;padding:8px}.c{flex:1;padding:8px 10px;border:2px solid #d8cfc0;border-radius:10px;background:#fff;color:inherit;text-decoration:none;display:flex;flex-direction:column;gap:2px}
.c.on{border-color:#c8402a;background:#fff6ef}.c span{font-size:12px;color:#6b5f52}iframe{flex:1;border:0;width:100%}</style></head>
<body><div id="bar">""" + cards + """</div><iframe id="f"></iframe>
<script>const f=document.getElementById('f');const go=()=>{const v=(location.hash.slice(1)||'v0');document.querySelectorAll('.c').forEach(c=>c.classList.toggle('on',c.dataset.v===v));f.src=v+'.html'};addEventListener('hashchange',go);go()</script>
</body></html>
""")
print('ok')

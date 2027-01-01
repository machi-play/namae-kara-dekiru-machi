#!/usr/bin/env python3
"""Build a compare test page: one app page per variant (each made from SRC by running the given fix commands in order), the auto-build snippet before </body>,
and the index from tools/page/template_index.html.
usage: mkpage.py SPEC.json OUTDIR
SPEC: {"title": "…：比べる", "search": "two to four plain English sentences for the page's claude:search tag", "src": "/abs/app.html", "first": 1,
       "variants": [["0 現在", "what it is", []], ["案1 …", "what it is", [["relative/or/abs/fix_x.py", "--variant", "1"], …]], …],
       "towns": [["label", "name", "2000-05-01"], …], "intro": true (optional: keep the making screen and the tour)}
A fix command gets --src and -o added. Paths of fix scripts are relative to _work/proposals."""
import json, pathlib, re, subprocess, sys
T = pathlib.Path(__file__).resolve().parent
P = T.parent / 'proposals'
spec = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf8')); D = pathlib.Path(sys.argv[2]); D.mkdir(parents=True, exist_ok=True)
# unless the spec says "intro": true (pages about the opening itself), the making screen and the tour are skipped: the town is simply there
SKIP = "const mk=document.getElementById('mk'),ev=()=>dispatchEvent(new KeyboardEvent('keydown',{key:'Shift'}));mk.style.display='none';let q=0;const u=setInterval(()=>{if(++q>150)clearInterval(u);if(mk.hidden||mk.classList.contains('out')){ev();if(!mk.dataset.z)mk.dataset.z=q;else if(q-mk.dataset.z>25)clearInterval(u)}else if(mk.classList.contains('can'))ev()},200)"
SNIP = (T / 'autogo.html').read_text(encoding='utf8').replace('/*SKIP*/', '' if spec.get('intro') else SKIP); C = []
for k, (label, desc, cmds) in enumerate(spec['variants']):
    cur = pathlib.Path(spec['src'])
    for n, c in enumerate(cmds):
        out = D / f'tmp{n}.html'
        r = subprocess.run([sys.executable, str(P / c[0])] + c[1:] + ['--src', str(cur), '-o', str(out)], capture_output=True, text=True)
        if r.returncode or not out.exists():
            sys.exit('variant %d, %s: %s' % (k, c[0], (r.stderr or r.stdout)[-300:]))
        cur = out
    t = cur.read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body>')
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8'); C.append([f'v{k}', label, desc])
    for f in D.glob('tmp*.html'): f.unlink()
idx = (T / 'page' / 'template_index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(spec['towns'], ensure_ascii=False) + idx[b:]
m = re.search(r'<title>[^<]*</title>', idx)
idx = idx.replace(m.group(0), '<title>%s</title><meta name="claude:search" content="%s">' % (spec['title'], spec['search'].replace('"', '&quot;')))
o = "k=C.some(c=>c[0]===a)?a:C[1][0]"
if idx.count(o) != 1:
    sys.exit('anchor')
(D / 'index.html').write_text(idx.replace(o, "k=C.some(c=>c[0]===a)?a:C[%d][0]" % spec.get('first', 1)), encoding='utf8')
print('ok', [c[0] for c in C])

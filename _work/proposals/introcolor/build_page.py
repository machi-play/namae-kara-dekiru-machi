#!/usr/bin/env python3
# builds the private test page introcolor.html from the frozen copy of the app (index_orig.html) + fix_introcolor.py.
# Every variant's changed CSS rules are taken from the script's own output and scoped to :where(html[data-icv="N"]) (no added specificity,
# so the cascade is the same as in the script's standalone output);
# #v0 and #v6 … #v10 in the URL pick one (#v0 = the app unchanged; the 1st-round variants 1-5 stay in the script but are left off the page). Page hooks: the opening animation can be closed from the panel
# (?op keeps it), and 「ひとり／ふたり」 switch the demo. The app itself is never touched.
import hashlib, html, json, re, sys
D = '/home/user/proposals/introcolor/'
sys.path.insert(0, D)
import fix_introcolor as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())


def rule_at(t, i):
    """the whole 'selector{body}' rule around index i (the rules edited are flat, one-level)"""
    a = max(t.rfind('}', 0, i), t.rfind('\n', 0, i)) + 1
    b = t.index('}', i) + 1
    return t[a:b]


def rules(s):
    return [(m.group(1).strip(), [d for d in m.group(2).split(';') if d]) for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', s)]


css = []
SHOW = [11, 14, 15, 8, 12, 13, 6, 7, 9, 10]
for n in SHOW:
    t = F.apply(ORIG, n)
    for old, new in F.edits(n):
        o = rules(rule_at(ORIG, ORIG.index(old)) if not old.startswith('.') else old)
        w = rules(rule_at(t, t.index(new)) if not new.startswith('.') else new)
        od = {s: d for s, d in o}
        for sel, decl in w:
            prev = od.get(sel, [])
            props = {d.split(':')[0] for d in decl}
            # a declaration the script removes (6-10 drop the labels' opacity:.6) is reset to its initial value
            ch = [d for d in decl if d not in prev] + [d.split(':')[0] + ':initial' for d in prev if d.split(':')[0] not in props]
            if ch:  # only the changed declarations are scoped, so the app's own media rules still apply
                css.append(','.join(':where(html[data-icv="%d"]) %s' % (n, s.strip()) for s in sel.split(',')) + '{' + ';'.join(ch) + '}')
STYLE = '<style id="icvcss">\n' + '\n'.join(css) + '\n</style>'

PANEL = '''<nav id="icvp" aria-label="比較">
<style>
#icvp{font:13px/1.45 "Zen Maru Gothic","Hiragino Maru Gothic ProN",sans-serif;color:#26231e;background:#faf7f2;border-bottom:1px solid #e8e3da;padding:10px 12px}
#icvp h2{margin:0 0 6px;font-size:14px}#icvp .row{display:flex;gap:6px;overflow-x:auto;padding-bottom:4px}
#icvp a{flex:0 0 200px;display:block;padding:7px 9px;border-radius:10px;border:1.5px solid #e2d9cc;background:#fff;color:inherit;text-decoration:none}
#icvp a[aria-current=true]{border-color:#26231e;box-shadow:0 0 0 1px #26231e}#icvp a b{display:block;font-size:13px}#icvp a small{display:block;color:#6b6459;font-size:11px}
#icvp .sw{display:inline-block;width:56px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:6px;border:1px solid rgba(0,0,0,.08)}
#icvp .ctl{display:flex;gap:6px;margin-top:6px}#icvp button{font:inherit;padding:4px 12px;border-radius:999px;border:1.5px solid #26231e;background:#fff;cursor:pointer}
#icvp button[aria-pressed=true]{background:#26231e;color:#fff}
</style>
<h2>はじめの説明画面の色（比較用・水色）</h2><div class="row">%s</div>
<div class="ctl"><button type="button" id="icv1" aria-pressed="true">ひとり</button><button type="button" id="icv2" aria-pressed="false">ふたり</button></div>
</nav>'''
cards = []
for n in [0] + SHOW:
    name, ref, blue = F.INFO[n]
    bg = 'linear-gradient(180deg,#e3f3ff,#fff7ea)' if n == 0 else F.SKY[n]['bg']
    cards.append('<a href="#v%d"><b><span class="sw" style="background:%s"></span>%d %s</b><small>%s</small></a>'
                 % (n, html.escape(bg, quote=True), n, html.escape(name), html.escape(ref)))
PANEL = PANEL % ''.join(cards)

JS = '''
/* [introcolor] comparison page: #vN picks a colour scheme, the opening animation is closed unless ?op */
{const set=()=>{const m=/^#v(\\d+)$/.exec(location.hash),n=m?m[1]:'0';document.documentElement.dataset.icv=n;
  document.querySelectorAll('#icvp a').forEach(a=>a.setAttribute('aria-current',a.getAttribute('href')==='#v'+n))};
  addEventListener('hashchange',set);set();
  const md=m=>{$(m==='two'?'m2':'m1').click();$('icv1').setAttribute('aria-pressed',m!=='two');$('icv2').setAttribute('aria-pressed',m==='two')};
  $('icv1').onclick=()=>md('one');$('icv2').onclick=()=>md('two');window.__icvMode=md;
  if(!/[?&]op\\b/.test(location.search)&&window.__opClose)window.__opClose(false)}
'''

t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a)); t = t.replace(a, b)

rep('</head>', STYLE + '\n</head>')
rep('<header>\n  <h1>', PANEL + '\n<header>\n  <h1>')
rep("  const close=byHand=>{clearTimeout(auto);", "  const close=window.__opClose=byHand=>{clearTimeout(auto);")
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + JS + "}\n</script>")
rep('<title>名前からできるまち</title>', '<title>はじめの説明画面の色（比較）</title>\n<meta name="claude:search" content="A private test page for a small 3D town toy that compares colour schemes for its opening explanation screen: '
    'five sky-blue schemes (sora-iro, summer cumulus, tissue-paper collage sky, ukiyo-e top-band bokashi, Seto Inland Sea calm), against the current sky-blue-to-cream gradient. Also called はじめの説明画面の色.">')
open(D + 'introcolor.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'scoped rules', len(css))

# builds the private test page openperf.html from a frozen copy of the app (index_orig.html) + the proposal (fix_openperf.py): every variant in one file,
# chosen when the page loads by #v0..#v4 (window.__OPV; a new hash reloads the page, so the opening plays again from the start). The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/openperf/'
sys.path.insert(0, D)
import fix_openperf as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
DEF = int(sys.argv[1]) if len(sys.argv) > 1 else 4
t = ORIG


def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


# every edit of the proposal, each switched on by the variant picked at load
rep(F.A_SLICE, F.N_SLICE)  # only adds an optional budget (default 12 ms: the same as before)
OPM = "  const opMoves=()=>{const o=$('op');return !!o&&o.isConnected&&!o.classList.contains('end')}"
b1 = F.N_BUILD1.replace(OPM + ";\n", "")
b2 = F.N_BUILD2.replace(OPM + ",\n    warmGen=", "  const warmGen=")
assert b1 != F.N_BUILD1 and b2 != F.N_BUILD2
rep(F.A_BUILD, F.A_BUILD + "\n" + OPM + ";\n  if(window.__OPV===1){\n" + b1 + "}\n  if(window.__OPV>=2){\n" + b2 + "}")
_d = F.N_DRAW.replace("if(!$('opw')?.isConnected||", "if(!(window.__OPV>=1)||!$('opw')?.isConnected||")
assert _d != F.N_DRAW
rep(F.A_DRAW, _d)
pre = F.N_MAP[len(F.A_MAP):].strip()
hrefs = [h.split('"')[0] for h in pre.split('href="')[1:]]
rep(F.A_MAP, F.A_MAP + "<script>/* [openperf] 3: three.js and its add-ons fetched while the page is read */if(window.__OPV>=3)" + json.dumps(hrefs) +
    ".forEach(h=>{const l=document.createElement('link');l.rel='modulepreload';l.href=h;document.head.appendChild(l)})</script>\n")
rep(F.A_INIT1, F.N_INIT1.replace("await breath();", "if(window.__OPV>=4)await breath();"))
rep(F.A_INIT2, F.N_INIT2.replace("  await breath();", "  if(window.__OPV>=4)await breath();"))

CARDS = [[0, '現在', 'いまのまま', ''],
         [1, '分けて建てる', 'オープニングが動いている間は下のまちを少しずつ建てて描かず、止まった最後の場面で1回だけ描く', 'three.js の R3.make と同じ分割（12 ms ずつ）'],
         [2, 'シェーダーも小分け', '1に加えて、最初の描画の前にシェーダーを数個ずつ用意する', 'three.js compileAsync / KHR_parallel_shader_compile'],
         [3, '先読み', '2に加えて、three.js をページを読んでいる間に取りに行く', 'web.dev「modulepreload」'],
         [4, '3D準備も小分け', '3に加えて、3Dの準備の途中でオープニングに1コマゆずる', 'web.dev「長いタスクを分ける」']]
HEAD = ("<script>/* [openperf] the variant is picked when the page loads (#v0..#v4); a new hash reloads it so the opening plays again */"
        f"window.__OPV=+((location.hash.match(/^#v([0-4])$/)||[])[1]??{DEF});addEventListener('hashchange',()=>location.reload())</script>\n")
rep('<meta name="viewport" content="width=device-width,initial-scale=1">\n', '<meta name="viewport" content="width=device-width,initial-scale=1">\n' + HEAD)
PANEL = """
/* [openperf] comparison cards (this page only) */
{const C=%s,css=document.createElement('style');css.textContent=`
  .opp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .opp h2{margin:0 0 6px;font-size:14px;font-weight:900}
  .opp nav{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px}
  .opp a{display:block;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:10px;padding:6px 8px;text-decoration:none}
  .opp a[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .opp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .opp b{font-weight:900;display:block}.opp small{display:block;font-size:11px;opacity:.92;margin-top:2px}.opp i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.opp nav{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:520px){.opp nav{grid-template-columns:1fr}}`;
  document.head.appendChild(css);const bx=document.createElement('section');bx.className='opp';bx.setAttribute('aria-label','オープニングの出だしをなめらかに');
  bx.innerHTML='<h2>オープニングの出だしをなめらかに</h2><nav aria-label="案">'+C.map(([v,n,d,r])=>`<a href="#v${v}"${v===window.__OPV?' aria-current="true"':''}><b>${v} ${n}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')+'</nav>';
  document.querySelector('.wrap').prepend(bx)}
""" % json.dumps(CARDS, ensure_ascii=False)
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + PANEL + "}\n</script>")
rep("<title>名前からできるまち</title>", "<title>オープニングの出だしをなめらかに</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways to keep the first seconds of its opening animation smooth on phones: building the demo town in slices, compiling shaders a few at a time, preloading three.js. Also called オープニングの出だし.\">")
open(D + 'openperf.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'default', DEF)

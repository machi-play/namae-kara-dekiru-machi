# builds the private test page opadapt.html from a frozen copy of the app (index_orig.html) + the proposal (fix_opadapt.py): every variant in one file,
# chosen when the page loads by #v0..#v5 (window.__OPV); "-slow" / "-veryslow" after it (#v2-slow) adds a fixed busy time to every frame while the
# opening is open, so a fast phone plays it like a slow one. A new hash reloads the page, so the opening plays again. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/opadapt/'
sys.path.insert(0, D)
import fix_opadapt as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
DEF = int(sys.argv[1]) if len(sys.argv) > 1 else 5
t = ORIG


def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a))
    t = t.replace(a, b)


FL = '[' + ','.join('{}' if F.FLAGS[v] is None else '{' + F.FLAGS[v] + '}' for v in sorted(F.FLAGS)) + '][window.__OPV]'
for a, b in F.edits('%s'):
    rep(a, b.replace('const OPA={%s}', 'const OPA=' + FL) if b.startswith(F.N_STATE[:20]) else b)
assert 'const OPA=[{}' in t

CARDS = [[0, '現在', 'いまのまま（タップでスキップ）', ''],
         [1, '自動で軽く', '最初の1秒のコマの速さを測り、35コマ/秒より遅ければ、同じお話のまま絵のきめを下げて軽く描く（最後の場面はくっきり）', 'ゲームの自動画質・ダイナミック解像度'],
         [2, '自動で短く', '1に加えて、10コマ/秒より遅ければ、すぐ最後の場面（タイトルと「まちをつくる」）にふわっと切りかえる', 'OSの「視差効果を減らす」、YouTube「スキップ」'],
         [3, 'スキップボタン', '1に加えて、遅いときは右上の小さな文字が「スキップ」ボタンになる', 'Netflix「イントロをスキップ」'],
         [4, '2回目は短く', '一度とじたあとは、家が建つところから（約4秒）', 'アプリの起動画面（全部見せるのは初回だけ）'],
         [5, 'まとめ', '1＋2＋3＋4', '']]
HEAD = ("<script>/* [opadapt] the variant is picked when the page loads (#v0..#v5); -slow / -veryslow adds busy time to every frame while the opening is open */"
        f"{{const m=location.hash.match(/^#v([0-5])(-slow|-veryslow)?$/)||[];window.__OPV=+(m[1]??{DEF});window.__OPSLOW=m[2]==='-veryslow'?140:m[2]==='-slow'?45:0;"
        "addEventListener('hashchange',()=>location.reload());"
        "if(__OPSLOW){const f=()=>{const e=performance.now()+__OPSLOW;while(performance.now()<e);if(!document.body||document.getElementById('opw'))requestAnimationFrame(f)};requestAnimationFrame(f)}}</script>\n")
rep('<meta name="viewport" content="width=device-width,initial-scale=1">\n', '<meta name="viewport" content="width=device-width,initial-scale=1">\n' + HEAD)
PANEL = """
/* [opadapt] comparison cards (this page only) */
{const C=%s,S=[['','ふつう'],['-slow','遅い端末のまね'],['-veryslow','とても遅い端末のまね']],sl=(location.hash.match(/-(very)?slow$/)||[''])[0],css=document.createElement('style');css.textContent=`
  .opp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .opp h2{margin:0 0 6px;font-size:14px;font-weight:900}
  .opp nav{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}
  .opp a{display:block;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:10px;padding:6px 8px;text-decoration:none}
  .opp a[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .opp a:focus-visible,.opp button:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .opp b{font-weight:900;display:block}.opp small{display:block;font-size:11px;opacity:.92;margin-top:2px}.opp i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .opp .sp{display:flex;flex-wrap:wrap;gap:5px;margin-top:7px}.opp .sp a,.opp .sp button{display:inline-block;padding:4px 10px;border-radius:999px;font:inherit;font-size:12px;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;cursor:pointer}
  @media (max-width:900px){.opp nav{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:520px){.opp nav{grid-template-columns:1fr}}`;
  document.head.appendChild(css);const bx=document.createElement('section');bx.className='opp';bx.setAttribute('aria-label','オープニングを端末の速さに合わせる');
  bx.innerHTML='<h2>オープニングを端末の速さに合わせる</h2><nav aria-label="案">'+C.map(([v,n,d,r])=>`<a href="#v${v}${sl}"${v===window.__OPV?' aria-current="true"':''}><b>${v} ${n}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')+'</nav>'
    +'<div class="sp">'+S.map(([k,n])=>`<a href="#v${window.__OPV}${k}"${k===sl?' aria-current="true"':''}>${n}</a>`).join('')+'<button type="button" id="oppfirst">はじめての訪問にもどす</button></div>';
  document.querySelector('.wrap').prepend(bx);$('oppfirst').addEventListener('click',()=>{try{localStorage.removeItem('name-town-op')}catch(e){}location.reload()})}
""" % json.dumps(CARDS, ensure_ascii=False)
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + PANEL + "}\n</script>")
rep("<title>名前からできるまち</title>", "<title>オープニングを端末の速さに合わせる</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways for its opening animation to adapt to slow phones: drawing it lighter, going straight to the title, a skip button, and a short version on a second visit. Also called オープニングの自動スキップ.\">")
open(D + 'opadapt.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'default', DEF)

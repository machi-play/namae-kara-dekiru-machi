# builds the private test page demohold.html from a frozen copy of the app (index_orig.html) + fix_demohold.py (every variant in one file,
# chosen by window.__DHV from the URL hash #v0..#v4) + a small comparison panel under the app. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/ophold/'
sys.path.insert(0, D)
import fix_demohold as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = F.apply(ORIG, F.edits(None, page=True))
CARDS = [[0, '現在', 'オープニングが閉じた瞬間、空のカードから入力・チップ・絵が順に出る（13.5秒ごとにくり返す）', ''],
         [1, '完成形で2秒', '全部出たカードのまま2秒、0.35秒でそっと消えてから説明が始まる', '動画のポスター画像（最初の1コマを見せてから再生）'],
         [2, '完成形で3秒', '同じく3秒止めてから始まる', '店頭サイネージの「静止画→動き」の切り替え'],
         [3, '完成形で4秒', '同じく4秒止めてから始まる', '絵本・紙芝居の「まず全体を見せてから読み始める」'],
         [4, '3秒＋毎回長め', '最初に3秒止める。くり返しのたびに完成形を3.5秒長く見せる（1周17秒）', 'アプリ紹介のアトラクトループ（見終わりを長めに保つ）'],
         [5, '翔のチップだけ', '動きは現在のまま。ふたりの説明カードに「翔 → 空をわたる鳥」を足して4つ（陽・翔・七・海）にする。1〜4にも入っている', '実際のふたりのまち（陽翔＋七海）の「名前の意味」の並び']]
HEAD = ("<script>window.__DHV=+((location.hash.match(/^#v([0-5])$/)||[])[1]||0);document.documentElement.classList.toggle('dhk',window.__DHV>0);"
        "addEventListener('hashchange',()=>location.reload())</script>\n")
PANEL = """
<section class="dhp" aria-label="比較">
<h2>説明カードの出だし（比較用）</h2>
<div class="dhc">%s</div>
<p class="dhn">番号を押すとページが読み込み直され、オープニングから始まります。止めている間から説明へは、入力・チップ・絵だけを0.35秒で薄くしてから始めるので、並びは動きません。</p>
</section>
<a class="dht" href="#dhp-top" onclick="document.querySelector('.dhp').scrollIntoView({behavior:'smooth'});return false">%s</a>
<style>
.dhp{max-width:940px;margin:0 auto 28px;padding:10px 14px 12px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;font:13px/1.5 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
.dhp h2{margin:0 0 8px;font-size:15px;font-weight:900}.dhc{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:8px}
.dhc a{display:block;padding:8px 10px;border-radius:10px;background:#fff;border:1.5px solid #e2d9cc;color:inherit;text-decoration:none}.dhc a.on{border-color:#d9573b;background:#fff4ee}
.dhc b{font-size:14px}.dhc small{display:block;color:#7a6f60;margin-top:3px}.dhn{margin:8px 0 0;font-size:12px;color:#6f6558}
.dht{position:fixed;right:8px;bottom:8px;z-index:7;font:700 11px/1 sans-serif;background:rgba(255,253,249,.9);color:#6f6558;border:1px solid #d9d2c3;border-radius:999px;padding:5px 9px;text-decoration:none}
</style>
"""
v = None
cards = ''.join('<a href="#v%d" data-v="%d"><b>%d %s</b><br>%s%s</a>' % (c[0], c[0], c[0], c[1], c[2], ('<small>' + c[3] + '</small>') if c[3] else '') for c in CARDS)
# the active card and the corner tag are set at load from the hash
JS = ("<script>{const v=window.__DHV,C=%s;document.querySelectorAll('.dhc a').forEach(a=>a.classList.toggle('on',+a.dataset.v===v));"
      "document.querySelector('.dht').textContent='v'+v+' '+C[v];document.title='説明カードの出だし #v'+v+' '+C[v]}</script>\n") % json.dumps({c[0]: c[1] for c in CARDS}, ensure_ascii=False)
def rep(a, b):
    global t
    assert t.count(a) == 1, a; t = t.replace(a, b)
rep("<title>名前からできるまち</title>", "<title>説明カードの出だし</title>\n" + HEAD +
    "<meta name=\"claude:search\" content=\"A private comparison page for a name-to-town toy: the how-to demo card first stands fully shown for a few seconds before its typing demo plays. Also called 説明カードの出だし.\">")
rep("</body>", PANEL % (cards, 'v') + JS + "</body>")
open(D + 'demohold.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))

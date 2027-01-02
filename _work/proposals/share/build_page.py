#!/usr/bin/env python3
# builds work/out_v1..5.html (the app + fix_share.py) and the test page folder page/ (v0 = the app unchanged). The app itself is only read.
import subprocess, sys, os, json
D = '/home/user/proposals/share/'
SRC = D + 'index_orig.html'
GO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
NV = 5
for v in range(1, NV + 1):
    subprocess.run([sys.executable, D + 'fix_share.py', '--src', SRC, '-o', D + 'work/out_v%d.html' % v, '--variant', str(v)], check=True)
os.makedirs(D + 'page', exist_ok=True)
for v in range(NV + 1):
    h = open(SRC if v == 0 else D + 'work/out_v%d.html' % v, encoding='utf-8').read()
    assert h.count('</body>') == 1
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(h.replace('</body>', GO + '</body>'))
TOWNS = [['翔', '2000-05-01', '翔（5月）'], ['陽', '2000-08-01', '陽（8月）'], ['雪', '2000-01-10', '雪（1月）'],
         ['陽翔|2000-05-01|結愛', '2000-07-01', 'ふたり：陽翔と結愛']]
CARDS = [('0 現在', '送る機能はありません（いまのアプリのまま）。ふたりのまちは、このページでは1人目のまちになります。', ''),
         ('案1 診断結果カード', '「このまちを残す」の横に「まちを送る」。大きなまちの絵の下に、まちの名前と「翔 → 空をわたる鳥」のような字のチップが並ぶ画像。横長・正方形・縦長。',
          '参考：診断メーカーや性格診断の結果画像（大きな絵、結果のタイトル、理由が少し）'),
         ('案2 まちのパスポート', 'まちの名前の札に赤い丸ボタン。赤い帯の身分証のようなカードに、まちの写真、名前、字のチップ、まちのデータ（地形・季節・名物・人口・町の鳥など）。データは外せます。',
          '参考：あつまれ どうぶつの森のパスポートや、ゲームのプロフィールカードの共有画像'),
         ('案3 ストーリー', '画面右下のボタン列のいちばん左に赤い「送る」。季節の色の上に大きな字で「名前の字が、まちになった」、番号つきの字と意味、まちの絵。縦長が基本。',
          '参考：音楽アプリの年まとめなど、縦長のストーリー用まとめカード'),
         ('案4 ピンと数字', 'プロフィールの「紹介文をコピー」の横に「画像で送る」。まち全体の絵に、字がつくったものの場所へ番号のピン。下の帯に番号つきのチップと、季節・時間・地形・人口（外せます）。',
          '参考：ランニングアプリの記録共有（地図や写真の上に数字を並べる画像）'),
         ('案5 ループ動画', '「このまちを残す」の横に赤い「動画で送る」。はじめに名前と字が出て、幕が上がるとまちが組み上がり、そのあと鳥が飛ぶなか少しずつ回って字のチップが一つずつ出る、なめらかな短い動画（正方形・縦長）。横長は最後の場面の画像。',
          '参考：ゲーム機の動画キャプチャ投稿や、スマホの短いループ動画')]
cards = ''.join('<a class="c" data-v="%d" href="v%d.html"><b>%s</b><p>%s</p>%s</a>' % (i, i, t, d, '<p class="r">%s</p>' % r if r else '') for i, (t, d, r) in enumerate(CARDS))
towns = ''.join('<button type="button" data-h="%s" aria-pressed="%s">%s</button>' % (n + '|' + b, 'true' if i == 0 else 'false', l) for i, (n, b, l) in enumerate(TOWNS))
open(D + 'page/index.html', 'w', encoding='utf-8').write('''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>まちを送る（SNS共有）の案</title>
<style>body{font-family:system-ui,sans-serif;background:#f6f4ef;color:#222;margin:0;padding:24px;line-height:1.6}h1{font-size:20px;margin:0 0 6px}.n{font-size:14px;color:#555;margin:0 0 12px}
.t{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}.t button{font:inherit;font-size:14px;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid #ccc;background:#fff;cursor:pointer}.t button[aria-pressed=true]{background:#cf3b1f;border-color:#cf3b1f;color:#fff}
.g{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}.c{display:block;background:#fff;border:1px solid #ddd;border-radius:10px;padding:14px;color:#222;text-decoration:none}
.c:hover{border-color:#999}.c b{font-size:16px}.c p{margin:6px 0 0;font-size:14px}.c .r{color:#666;font-size:13px}</style></head><body>
<h1>まちを送る（SNS共有）の案</h1><p class="n">まちを選んでから案を開きます。まちができたら、各案のボタンで送る画面が開きます。送ったリンクを開いた人には、同じまちがすぐにできます。</p>
<div class="t" id="t">%s</div>
<div class="g" id="g">%s</div>
<script>const T=document.getElementById('t'),set=h=>{document.querySelectorAll('#g a').forEach(a=>a.href='v'+a.dataset.v+'.html#'+encodeURIComponent(h))};
T.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;T.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));set(b.dataset.h)});set(T.querySelector('button').dataset.h)</script></body></html>''' % (towns, cards))
print('ok')

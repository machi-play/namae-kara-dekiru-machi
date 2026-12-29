#!/usr/bin/env python3
# builds pk5b/page/: v0 (the app unchanged), v5 (案5 as before), vNew (案5b, variant 7), each with the auto-start snippet, and index.html. The app itself is only read.
import subprocess, sys, os
D = '/home/user/proposals/share/'
P = D + 'pk5b/'
SRC = sys.argv[1] if len(sys.argv) > 1 else D + 'index_orig.html'
GO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
os.makedirs(P + 'page', exist_ok=True)
FS = D + 'fix_share.py'
USE = [sys.executable, FS] if "V[7]" in open(FS, encoding='utf-8').read() else [sys.executable, P + 'v7.py']
for v, name in ((5, 'v5'), (7, 'vNew')):
    subprocess.run(USE + ['--src', SRC, '-o', P + 'page/%s.tmp' % name, '--variant', str(v)], check=True)
for name in ('v0', 'v5', 'vNew'):
    f = P + 'page/%s.tmp' % name
    h = open(SRC if name == 'v0' else f, encoding='utf-8').read()
    assert h.count('</body>') == 1
    open(P + 'page/%s.html' % name, 'w', encoding='utf-8').write(h.replace('</body>', GO + '</body>'))
    if os.path.exists(f):
        os.remove(f)
TOWNS = [['翔', '2000-05-01', '翔（5月）'], ['陽翔|2000-05-01|結愛', '2000-07-01', 'ふたり：陽翔と結愛'], ['クリスティーナ', '2001-11-20', 'クリスティーナ（11月）']]
CARDS = [('v0', '0 現在', '送る機能はありません（いまのアプリのまま）。ふたりのまちは、このページでは1人目のまちになります。', ''),
         ('v5', '案5 ループ動画（前の版）', '「このまちを残す」の横に赤い「動画で送る」。はじめに名前と字が出て、幕が上がるとまちが組み上がり、少しずつ回って字のチップが一つずつ出る動画（6秒）。', ''),
         ('vNew', '案5b ループ動画（新しい版）',
          '同じ「動画で送る」ボタン。はじめに「名前からできるまち」と名前が出て、まちが組み上がります（前より近くで）。そのあと、まちのシンボル・名前の字がつくったもの・季節の花・地形などを、'
          '白いフラッシュでパッパッと切りかえて大きく見せます（ひとつ0.8秒、名前つき）。最後はまち全体に戻って、まちの名前が出ます。全体で約9秒。正方形・縦長は動画、横長は最後の場面の画像。',
          '参考：ショート動画の「ハイライト」（短いカットを白フラッシュでつなぐ）')]
cards = ''.join('<a class="c" data-v="%s" href="%s.html"><b>%s</b><p>%s</p>%s</a>' % (v, v, t, d, '<p class="r">%s</p>' % r if r else '') for v, t, d, r in CARDS)
towns = ''.join('<button type="button" data-h="%s" aria-pressed="%s">%s</button>' % (n + '|' + b, 'true' if i == 0 else 'false', l) for i, (n, b, l) in enumerate(TOWNS))
open(P + 'page/index.html', 'w', encoding='utf-8').write('''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>まちを送る：動画の案（5b）</title>
<style>body{font-family:system-ui,sans-serif;background:#f6f4ef;color:#222;margin:0;padding:24px;line-height:1.6}h1{font-size:20px;margin:0 0 6px}.n{font-size:14px;color:#555;margin:0 0 12px}
.t{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}.t button{font:inherit;font-size:14px;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid #ccc;background:#fff;cursor:pointer}.t button[aria-pressed=true]{background:#cf3b1f;border-color:#cf3b1f;color:#fff}
.g{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}.c{display:block;background:#fff;border:1px solid #ddd;border-radius:10px;padding:14px;color:#222;text-decoration:none}
.c:hover{border-color:#999}.c b{font-size:16px}.c p{margin:6px 0 0;font-size:14px}.c .r{color:#666;font-size:13px}</style></head><body>
<h1>まちを送る：動画の案（5b）</h1><p class="n">まちを選んでから案を開きます。まちができたら「動画で送る」を押すと、送る画面で動画ができあがります（少し時間がかかります）。送ったリンクを開いた人には、同じまちがすぐにできます。</p>
<div class="t" id="t">%s</div>
<div class="g" id="g">%s</div>
<script>const T=document.getElementById('t'),set=h=>{document.querySelectorAll('#g a').forEach(a=>a.href=a.dataset.v+'.html#'+encodeURIComponent(h))};
T.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;T.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));set(b.dataset.h)});set(T.querySelector('button').dataset.h)</script></body></html>''' % (towns, cards))
print('ok', SRC)

#!/usr/bin/env python3
# builds pk6/work/out_v6.html (the app + fix_share6.py --variant 6) and the test page pk6/page/ (v0 = the app as it is now, v6 = 案6). The app itself is only read.
import subprocess, sys, os
D = '/home/user/proposals/share/'
P = D + 'pk6/'
SRC = '/home/user/name-town/index.html'
GO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
os.makedirs(P + 'work', exist_ok=True)
os.makedirs(P + 'page', exist_ok=True)
subprocess.run([sys.executable, D + 'fix_share6.py', '--src', SRC, '-o', P + 'work/out_v6.html', '--variant', '6'], check=True)
for v, f in [(0, SRC), (6, P + 'work/out_v6.html')]:
    h = open(f, encoding='utf-8').read()
    assert h.count('</body>') == 1
    open(P + 'page/v%d.html' % v, 'w', encoding='utf-8').write(h.replace('</body>', GO + '</body>'))
TOWNS = [['翔', '2000-05-01', '翔（5月）'], ['結愛|2000-07-01|陽翔', '2000-05-01', 'ふたり：結愛と陽翔']]
CARDS = [(0, 'いまのアプリ', '送る機能はありません（いまのアプリのまま）。ふたりのまちは、このページでは1人目のまちになります。', ''),
         (6, '空にうかぶまち', '「このまちを残す」の横に「まちを送る」。水色の空に、まちの名前を大きく、その下に空にうかぶ島としてまちの絵。下のクリーム色のカードに、名前の字とその意味、誕生月と季節、季節・時間・地形・人口・シンボル・名物。縦長（4:5）の画像です。',
          '見本：いただいたイメージ画像（「翔村」のカード）')]
cards = ''.join('<a class="c" data-v="%d" href="v%d.html"><b>%s</b><p>%s</p>%s</a>' % (v, v, t, d, '<p class="r">%s</p>' % r if r else '') for v, t, d, r in CARDS)
towns = ''.join('<button type="button" data-h="%s" aria-pressed="%s">%s</button>' % (n + '|' + b, 'true' if i == 0 else 'false', l) for i, (n, b, l) in enumerate(TOWNS))
open(P + 'page/index.html', 'w', encoding='utf-8').write('''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>まちを送る：空にうかぶまち</title>
<style>body{font-family:system-ui,sans-serif;background:#f6f4ef;color:#222;margin:0;padding:24px;line-height:1.6}h1{font-size:20px;margin:0 0 6px}.n{font-size:14px;color:#555;margin:0 0 12px}
.t{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}.t button{font:inherit;font-size:14px;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid #ccc;background:#fff;cursor:pointer}.t button[aria-pressed=true]{background:#cf3b1f;border-color:#cf3b1f;color:#fff}
.g{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}.c{display:block;background:#fff;border:1px solid #ddd;border-radius:10px;padding:14px;color:#222;text-decoration:none}
.c:hover{border-color:#999}.c b{font-size:16px}.c p{margin:6px 0 0;font-size:14px}.c .r{color:#666;font-size:13px}</style></head><body>
<h1>まちを送る：空にうかぶまち</h1><p class="n">まちを選んでから開きます。まちができたら「まちを送る」で送る画面が開きます。送ったリンクを開いた人には、同じまちがすぐにできます。</p>
<div class="t" id="t">%s</div>
<div class="g" id="g">%s</div>
<script>const T=document.getElementById('t'),set=h=>{document.querySelectorAll('#g a').forEach(a=>a.href='v'+a.dataset.v+'.html#'+encodeURIComponent(h))};
T.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;T.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));set(b.dataset.h)});set(T.querySelector('button').dataset.h)</script></body></html>''' % (towns, cards))
print('ok')

#!/usr/bin/env python3
"""Builds the private test page in page/: index.html (cards, 「もう一度」, an iframe, the KANJIDIC2 credit; modelled on bridgefit/page2) and one whole app per card:
v0.html (the app unchanged), v2.html (bridgefit/fix_bridgefit.py --variant 2), v3.html and v4.html (bridgefit/fix_bridgefit2.py --variant 3/4), v5.html to v8.html
(fix_bridge3.py --variant 5..8), all from the frozen copy index_orig.html of the main app (never touched). Each app gets the same page-only hook as bridgefit's
pages: the opening is skipped, the town for two (陽翔 5月 + 結愛 8月) is built at once, the curtain is let go as soon as it can be, and a message 'again' from
index.html (the 「もう一度」 button) builds it again, so the bridge's show can be watched as often as wanted."""
import hashlib, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
BF = '/home/user/proposals/bridgefit/'
SRC = D + 'index_orig.html'
OUT = D + 'page/'
orig = open(SRC, encoding='utf-8').read()
print('source md5', hashlib.md5(orig.encode('utf-8')).hexdigest())
NAMES = ('陽翔', '2000-05-01', '結愛', '2000-08-01')
HOOK = """renderSaved();setMode('one');
/* test page only: the opening is skipped and the town for two is built at once; the curtain is let go as soon as it can be; a message 'again' from the page around it builds it again */
{const op=$('op');if(op){op.click();op.click()}
  new MutationObserver(()=>{const mk=$('mk');if(mk.classList.contains('can'))mk.dispatchEvent(new PointerEvent('pointerdown',{cancelable:true}))}).observe($('mk'),{attributes:true,attributeFilter:['class']});
  const again=()=>{$('m2').click();$('n1').value='%s';$('b1').value='%s';$('n2').value='%s';$('b2').value='%s';syncMD();update();go()};addEventListener('message',e=>{if(e.data==='again')again()});again()}""" % NAMES


def page(t):
    a = "renderSaved();setMode('one');"
    assert t.count(a) == 1
    return t.replace(a, HOOK)


os.makedirs(OUT, exist_ok=True)
open(OUT + 'v0.html', 'w', encoding='utf-8').write(page(orig))
for v, tool in ((2, BF + 'fix_bridgefit.py'), (3, BF + 'fix_bridgefit2.py'), (4, BF + 'fix_bridgefit2.py'),
                (5, D + 'fix_bridge3.py'), (6, D + 'fix_bridge3.py'), (7, D + 'fix_bridge3.py'), (8, D + 'fix_bridge3.py')):
    tmp = D + 'work/_v%d.html' % v
    subprocess.run([sys.executable, tool, '--variant', str(v), '--src', SRC, '-o', tmp], check=True)
    open(OUT + 'v%d.html' % v, 'w', encoding='utf-8').write(page(open(tmp, encoding='utf-8').read()))
    os.remove(tmp)
INDEX = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ふたりのまちの橋：かけ方を比べる</title>
<meta name="claude:search" content="3Dのまちで、ふたりの名前からできたまちの川に、まちができたあと橋ができあがる動きを見比べるテストページ。両岸からの張り出し、石のアーチ、旗振り、クレーン船、はね橋、船で運ぶ一括架設、空から落ちてくる案。">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f3ee,#1c1a17);--ink:light-dark(#2a2622,#f1ece4);--sub:light-dark(#6b625a,#bdb4a8);--card:light-dark(#fff,#2a2723);--ac:#d8572a}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Zen Maru Gothic",sans-serif;display:flex;flex-direction:column;height:100vh}
nav{display:flex;gap:8px;padding:10px;overflow-x:auto;flex:none}
button{flex:none;font:inherit;font-weight:700;min-height:44px;max-width:21em;padding:8px 14px;border-radius:12px;border:2px solid transparent;background:var(--card);color:var(--ink);cursor:pointer;text-align:start}
button small{display:block;font-weight:500;font-size:13px;color:var(--sub);white-space:normal}
button[aria-pressed=true]{border-color:var(--ac)}
button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}
#again{margin-left:auto;align-self:center;background:var(--ac);color:#fff}
iframe{flex:1;width:100%;border:0}
.foot{flex:none;margin:0;padding:6px 12px;font-size:12px;color:var(--sub)}
.foot a{color:inherit}
</style></head><body>
<nav><span id="n" style="display:contents"></span><button id="again" type="button">もう一度</button></nav>
<iframe id="f" title="ふたりのまち"></iframe>
<p class="foot">漢字データ：<a href="https://www.edrdg.org/wiki/index.php/KANJIDIC_Project" target="_blank" rel="noopener">KANJIDIC2</a>（EDRDG、CC BY-SA 4.0）</p>
<script>{
const V=[['v0','0 現在','橋は最初からかかっている'],
  ['v2','2 両岸から','両岸からのびて、真ん中でつながる。参考：張り出し架設の閉合'],
  ['v3','3 アーチの閉合','木の支保工に石を積み、要石で閉じる。参考：石造アーチの架設'],
  ['v4','4 閉合と開通','両岸からのび、旗で止めていた車をつながったら通す。参考：交通誘導員の旗振り'],
  ['v5','5 クレーン船で','川に浮かぶ二台のクレーンが、橋げたを一つずつつり込む。最後に真ん中。参考：起重機船による橋げたの架設'],
  ['v6','6 はね橋','立っていた二枚の橋げたが倒れてきて、真ん中でガチャン。参考：勝鬨橋の跳開、タワーブリッジ'],
  ['v7','7 船が運んでくる','クレーン船が橋げたをまるごと運んで据え、テープカットと紙ふぶき。参考：東京ゲートブリッジの大ブロック一括架設'],
  ['v8','8 空から落ちてくる','まちと同じ「ぽよん」で橋が落ちてきて、川に波の輪。参考：町ができるときの、ものが落ちてくる動き']];
const n=document.getElementById('n'),f=document.getElementById('f');
n.innerHTML=V.map(([k,t,s])=>`<button type="button" data-k="${k}">${t}<small>${s}</small></button>`).join('');
const cur=()=>{const k=location.hash.slice(1);return V.some(v=>v[0]===k)?k:'v5'};
const show=()=>{const k=cur();f.src=k+'.html';for(const b of n.children)b.setAttribute('aria-pressed',b.dataset.k===k)};
n.addEventListener('click',e=>{const b=e.target.closest('button');if(b)location.hash=b.dataset.k});
document.getElementById('again').addEventListener('click',()=>f.contentWindow.postMessage('again','*'));
addEventListener('hashchange',show);show();
}</script>
</body></html>
"""
open(OUT + 'index.html', 'w', encoding='utf-8').write(INDEX)
print('ok', sorted(os.listdir(OUT)))

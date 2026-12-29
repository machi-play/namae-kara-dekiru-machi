#!/usr/bin/env python3
# builds out_v1..3.html (the app + fix_meteor.py) and the test page folder page/ (v0 = the app unchanged). The app itself is only read.
import subprocess, sys, os
D = '/home/user/proposals/meteor/'
SRC = D + 'index_orig.html'
GO = open('/tmp/claude-0/s/053378638906/scratchpad/autogo.html', encoding='utf-8').read()
HASH = "<script>if(!location.hash)history.replaceState(null,'','#'+encodeURIComponent('星|2000-08-01'))</script>"
for v in (1, 2, 3):
    subprocess.run([sys.executable, D + 'fix_meteor.py', '--src', SRC, '-o', D + 'out_v%d.html' % v, '--variant', str(v)], check=True)
os.makedirs(D + 'page', exist_ok=True)
for v in range(4):
    h = open(SRC if v == 0 else D + 'out_v%d.html' % v, encoding='utf-8').read()
    assert h.count('</body>') == 1
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(h.replace('</body>', HASH + GO + '</body>'))
CARDS = [('0 現在', '流れ星はありません（いまのアプリのまま）。', ''),
         ('案1 細く速い流れ星', '細く白い光の線が一瞬で斜めに走り、尾がすっと消えます。', '参考：実際の流れ星の動画や写真に写る、細く速い光の筋'),
         ('案2 明るくゆっくりの流れ星', '少し長く明るい光が、ややゆっくり流れます。先頭がほんのり温かい白に光ります。', '参考：火球（とくに明るい流れ星）の映像'),
         ('案3 ときどき続けて', '案1と同じ流れ星が、ときどき二つ続けて、並ぶように流れます。', '参考：ペルセウス座流星群など、流星群の夜の映像')]
cards = ''.join('<a class="c" href="v%d.html#%s"><b>%s</b><p>%s</p>%s</a>' % (i, '%E6%98%9F%7C2000-08-01', t, d, '<p class="r">%s</p>' % r if r else '')
                for i, (t, d, r) in enumerate(CARDS))
open(D + 'page/index.html', 'w', encoding='utf-8').write('''<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>流れ星の案</title>
<style>body{font-family:system-ui,sans-serif;background:#f6f4ef;color:#222;margin:0;padding:24px;line-height:1.6}h1{font-size:20px;margin:0 0 6px}.n{font-size:14px;color:#555;margin:0 0 18px}
.g{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}.c{display:block;background:#fff;border:1px solid #ddd;border-radius:10px;padding:14px;color:#222;text-decoration:none}
.c:hover{border-color:#999}.c b{font-size:16px}.c p{margin:6px 0 0;font-size:14px}.c .r{color:#666;font-size:13px}</style></head><body>
<h1>満天の星の夜の流れ星</h1><p class="n">「星」の町（夏・夜）が開きます。町の案内が終わったら、町を下から上へドラッグして目線を低くし、空を見上げてください。流れ星はときどき（十秒から二十秒ほどに一つ）流れます。</p>
<div class="g">%s</div></body></html>''' % cards)
print('ok')

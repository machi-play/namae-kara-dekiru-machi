#!/usr/bin/env python3
"""builds the private test page (page/index.html + one app file per card and situation) from the frozen copy of the app (index_orig.html)
and fix_safari.py. The app itself is never touched.
  #v0 = the app unchanged (現在), #v1 = all parts of fix_safari.py; a situation can follow: #v1-noim, #v1-colors, #v1-nojs, #v1-normal
Situations are how this Chrome shows what an older Safari does (only for this page; they are not part of the proposal):
  noim    no import maps (Safari/iOS 16.3 and older): the import map is left out and HTMLScriptElement.supports('importmap') says no
  colors  no light-dark() (Safari/iOS 17.4 and older): light-dark( is renamed, so this browser drops those values as such a Safari does
  nojs    the page's script can't run at all (iOS 13 and older: a syntax error): the module script is not run
  normal  as it is"""
import hashlib, os, subprocess, sys, json
D = '/home/user/proposals/safari/'
ORIG = open(D + 'index_orig.html', encoding='utf8').read()
print('source md5', hashlib.md5(ORIG.encode('utf8')).hexdigest())
subprocess.run([sys.executable, D + 'fix_safari.py', '--src', D + 'index_orig.html', '--variant', '1', '-o', D + 'out/p_all.html'], check=True)
FIX = open(D + 'out/p_all.html', encoding='utf8').read()
IM = '<script type="importmap">'
def sit(h, s):
    def rep(a, b):
        assert h.count(a) >= 1, a
        return h.replace(a, b)
    if s == 'noim':
        i = h.index(IM); j = h.index('</script>', i) + len('</script>'); h = h[:i] + h[j:]
        h = rep('<head>\n', '<head>\n<script>{const s=HTMLScriptElement.supports;HTMLScriptElement.supports=t=>t===\'importmap\'?false:s.call(HTMLScriptElement,t)}</script>\n')
    elif s == 'colors':
        h = rep('light-dark(', 'old-safari-light-dark(')
    elif s == 'nojs':
        h = rep('<script type="module">', '<script type="text/x-not-run">')
    return h
SITS = [['normal', 'いつもの Chrome / 新しい Safari', 'iOS 17.5 以降・Chrome など。違いは出ません（ピクセル単位で同じ）'],
        ['noim', 'iOS 16.3 以前', 'import map が無いので 3D が読めない。WebKit: Safari 16.4 で import map 対応'],
        ['colors', 'iOS 16.4〜17.4', 'light-dark() が無いので、それを使った色が消える。WebKit: Safari 17.5 で light-dark() 対応'],
        ['nojs', 'iOS 13 以前', '?. などが読めずスクリプトが動かない。WebKit: Safari 13.1 で ?. と ?? 対応']]
CARDS = [[0, '現在', 'いまのまま'], [1, '修正後', 'fix_safari.py の全部（im・old・dark・zoom・vram・ctx）']]
os.makedirs(D + 'page', exist_ok=True)
for v, src in [(0, ORIG), (1, FIX)]:
    for s, _, _ in SITS:
        open(D + f'page/v{v}_{s}.html', 'w', encoding='utf8').write(sit(src, s))
html = open(D + 'page_shell.html', encoding='utf8').read().replace('/*DATA*/', 'const CARDS=' + json.dumps(CARDS, ensure_ascii=False) + ',SITS=' + json.dumps(SITS, ensure_ascii=False) + ';')
open(D + 'page/index.html', 'w', encoding='utf8').write(html)
print('wrote', D + 'page/', len(SITS) * 2 + 1, 'files')

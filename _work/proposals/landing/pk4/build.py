#!/usr/bin/env python3
"""Build the test page pk4/page: v0 = 直しA as it is (main + fix_wallcap.py + fix_landing.py --variant 1 --fill A),
v1..v3 = the same with fix_landing.py --tail slope / steps / hedge; each with the auto-build snippet before </body>,
plus index.html with the cards (starts on 三真, where the fill ends beside the lower plot past the landing)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
L = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
TAILS = [None, 'slope', 'steps', 'hedge']

with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    for k, e in enumerate(TAILS):
        x = ['--tail', e] if e else []
        subprocess.run([sys.executable, L / 'fix_wallcap.py', '--src', MAIN, '-o', T / 'w.html'], check=True, capture_output=True)
        subprocess.run([sys.executable, L / 'fix_landing.py', '--variant', '1', '--fill', 'A', *x, '--src', T / 'w.html', '-o', T / 'v.html'], check=True, capture_output=True)
        t = (T / 'v.html').read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{k}', e, len(t))

C = [["v0", "0 現在", "直しAのまま。踊り場の先が、となりの低い土地のきわまで、背の高い石の箱で終わっている"],
     ["v1", "案1 芝の斜面", "踊り場の先は、庭の高さから歩道の高さまで下がる芝の斜面にする。奥の擁壁は笠石ごと端まで見える。参考：道ぞいの家の、擁壁の前の芝の法面"],
     ["v2", "案2 段々の植え込み", "踊り場の先を、低い石の段二つにして、それぞれに植え込みをのせる。端に行くほど低くなる。参考：坂の家の玄関わきの、段々になった石積みの花だん"],
     ["v3", "案3 低い植え込み", "踊り場の先は、低い石の花だんに刈りこんだ生け垣を入れる。奥の擁壁の笠石より低くおさまる。参考：玄関アプローチのわきの植え込みと生け垣"]]
S = [["三真（家・踊り場の先）", "三真", "2000-12-01"], ["井郎（家・踊り場の先）", "井郎", "2000-01-01"]]
idx = (L / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o, n = '<title>家の前の踊り場 案1：比べる</title>', '<title>踊り場の先の終わり方：比べる</title>'
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
idx = idx.replace(o, n)
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok')

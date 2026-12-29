#!/usr/bin/env python3
"""Build the test page trainrun/page from main: v0 = main as it is, v1 = fix_trainrun.py --variant 1, v2 = --variant 2; each with the auto-build snippet
before </body>; index.html with the cards (towns with a station; 旅 and 駅遊（冬） have a crossing). Also the stacked check file work/stack.html:
fix_traintypes.py --nightface --types ltd (traintypes page2 v1, 「前の特急」), then fix_cabglow.py --variant 1, then fix_trainrun.py --variant 2."""
import json, pathlib, subprocess, sys
H = pathlib.Path(__file__).parent
D = H / 'page'
W = H / 'work'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
W.mkdir(exist_ok=True)
run = lambda *a: subprocess.run([sys.executable, *map(str, a)], check=True, capture_output=True)
for k in (1, 2):
    run(H / 'fix_trainrun.py', '--variant', k, '--src', MAIN, '-o', W / f'v{k}.html')
for k in range(3):
    t = (W / f'v{k}.html').read_text(encoding='utf8') if k else pathlib.Path(MAIN).read_text(encoding='utf8')
    if t.count('</body>') != 1:
        sys.exit('</body> x%d' % t.count('</body>'))
    (D / f'v{k}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
TT, CG = H.parent / 'traintypes' / 'fix_traintypes.py', H.parent / 'cabglow' / 'fix_cabglow.py'
run(TT, '--nightface', '--types', 'ltd', '--src', MAIN, '-o', W / 's1.html')
run(CG, '--variant', '1', '--src', W / 's1.html', '-o', W / 's2.html')
run(H / 'fix_trainrun.py', '--variant', '2', '--src', W / 's2.html', '-o', W / 'stack.html')
(W / 's1.html').unlink()
(W / 's2.html').unlink()
C = [["v0", "0 現在", "電車は、見えたときからもうブレーキをかけはじめていて、止まる直前にいちばん強くブレーキがかかる。そのため、ホームでガクンと止まる。出ていくときは、見えなくなるまでずっと速くなりつづける。"],
     ["v1", "案1 ふつうの電車らしく", "電車は、しばらく同じ速さで入ってきてから、むらなくブレーキをかけて速さを落とす。止まる少し前にブレーキをゆるめるので、ホームにそっと止まる。出ていくときは、ゆっくり動き出して、だんだん速くなり、最後は同じ速さで走っていく。とまっている時間やドアの開け閉め、踏切が鳴る時間の決まりは今と同じ。参考：運転士が止まる直前にブレーキをゆるめて、ショックなく止める駅での停車"],
     ["v2", "案2 案1＋ゆれ", "案1と同じ走り方に、車体のゆれをくわえた。ブレーキをかけると先頭が少し沈み、止まると元にもどる。動き出すときは、少しうしろにのけぞる。車両どうしはまっすぐつながったままで、車輪は線路からはなれない。参考：駅に止まるときの電車の車体の小さなゆれ"]]
S = [["駅子（昼）", "駅子", "2000-05-01"], ["旅（踏切）", "旅", "2000-07-01"], ["駅遊（冬・踏切）", "駅遊", "2000-01-01"], ["駅一（夕方）", "駅一", "2000-07-01"], ["駅夜（夜）", "駅夜", "2000-07-01"]]
idx = (H.parent / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in (('<title>家の前の踊り場 案1：比べる</title>', '<title>電車の走り方：比べる</title>'), ("k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]")):
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('ok')

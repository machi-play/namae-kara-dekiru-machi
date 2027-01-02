#!/usr/bin/env python3
"""Build the test page stageinst/page: v0 = the app as it is, v1/v2 = fix_stageinst.py --variant 1/2 (the roof posts fixed too),
each with the auto-build snippet before </body>; index.html with the cards (towns with the stage: 音 by day, 夕音 at dusk, 三音 at night)."""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
D = H / 'page'
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as T:
    for v in (0, 1, 2):
        o = pathlib.Path(T) / 'v.html'
        if v:
            subprocess.run([sys.executable, H / 'fix_stageinst.py', '--variant', str(v), '--src', MAIN, '-o', o], check=True, capture_output=True)
            t = o.read_text(encoding='utf8')
        else:
            t = pathlib.Path(MAIN).read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "ドラムとピアノが、箱を組み合わせただけの形"],
     ["v1", "ドラムセットとキーボード", "ドラムはバスドラム・スネア・タム・フロアタム・ハイハット・シンバルをそろえ、ドラマーはいすに座ってスティックでたたく。キーボードは二段のスタンドにのせ、両手でひく。屋根の柱も地面まで下ろす。参考：ライブハウスのドラムセットとキーボード"],
     ["v2", "グランドピアノ", "ドラムは左と同じ。キーボードのかわりに、ふたを開けた黒いグランドピアノを置き、ピアニストがいすに座ってひく。屋根の柱も地面まで下ろす。参考：野外ジャズフェスのステージ"]]
S = [["音浜（5月・昼）", "音", "2000-05-01"], ["夕音（5月・夕方）", "夕音", "2000-05-01"], ["三音（5月・夜）", "三音", "2000-05-01"]]
idx = pathlib.Path('/home/user/proposals/foodstall/pk/page/index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
for o, n in [('<title>野外ステージの屋台：本番で青いちらつきが出るか</title>', '<title>野外ステージのドラムとピアノ：比べる</title>')]:
    if idx.count(o) != 1:
        sys.exit('anchor ' + o)
    idx = idx.replace(o, n)
(D / 'index.html').write_text(idx, encoding='utf8')
print('index ok')

#!/usr/bin/env python3
"""Build the test page shorestep/page: v0 = the app unchanged (現在); v1 = swashcol 1 -> shelfhide 1 -> swashlinger 1 -> shorestep
(the chosen shore fixes plus the seam fix); v2/v3 = v1 + wavepace 案A/案B. Each page gets the auto-build snippet before </body>;
index.html has the cards.   python3 build.py [OUTDIR]  (default page/; the stacked builds are also left there as stack_v*.html for the checks)"""
import json, pathlib, subprocess, sys, tempfile
H = pathlib.Path(__file__).parent
P = H.parent
MAIN = '/home/user/name-town/index.html'
SNIP = pathlib.Path('/tmp/claude-0/s/053378638906/scratchpad/autogo.html').read_text(encoding='utf8')
D = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else H / 'page'
D.mkdir(exist_ok=True)


def run(*a):
    subprocess.run([sys.executable, *map(str, a)], check=True, capture_output=True)


with tempfile.TemporaryDirectory() as T:
    T = pathlib.Path(T)
    run(P / 'swashcol' / 'fix_swashcol.py', '--variant', '1', '--src', MAIN, '-o', T / 'a.html')
    run(P / 'shelfhide' / 'fix_shelfhide.py', '--variant', '1', '--src', T / 'a.html', '-o', T / 'b.html')
    run(P / 'swashlinger' / 'fix_swashlinger.py', '--variant', '1', '--src', T / 'b.html', '-o', T / 'c.html')
    run(H / 'fix_shorestep.py', '--src', T / 'c.html', '-o', T / 'v1.html')
    for v, w in ((2, 1), (3, 2)):
        run(H / 'fix_wavepace.py', '--variant', str(w), '--src', T / 'v1.html', '-o', T / f'v{v}.html')
    srcs = {0: pathlib.Path(MAIN), 1: T / 'v1.html', 2: T / 'v2.html', 3: T / 'v3.html'}
    for v, s in srcs.items():
        t = s.read_text(encoding='utf8')
        if t.count('</body>') != 1:
            sys.exit('</body> x%d' % t.count('</body>'))
        (D / f'v{v}.html').write_text(t.replace('</body>', SNIP + '</body>'), encoding='utf8')
        print(f'v{v}', len(t))

C = [["v0", "0 現在", "砂浜の波打ちぎわで、白い泡の線と水のふちが、あるところで急に横にずれて、まっすぐな切れ目ができることがある（Macなど、計算をはやく済ませる画面で出やすい）。"],
     ["v1", "案1 波打ちぎわをひと続きに", "白い泡の線と水のふちが、浜のどこでも切れ目なくひと続きになる。波の形や動きはそのままで、ゆらぎだけがなめらかにつながる。決まった引き波（案1）、波打ちぎわの色（案C）、海の中の段の直しも入れてある。参考：九十九里浜のような長い砂浜の、切れ目のない波打ちぎわ"],
     ["v2", "案2 波を少し早く", "案1に加えて、波が来る間かくを少し短くする。泡も、砂を上がる水も、ぬれた砂も、いっしょに少し早くなる。参考：おだやかな日の海水浴場の、少し速めの寄せ波"],
     ["v3", "案3 波を早く", "案1に加えて、波が来る間かくをもっと短くする。泡も、砂を上がる水も、ぬれた砂も、いっしょに早くなる。参考：風のある日の砂浜の、次々に寄せる波"]]
S = [["港（7月）", "港", "2000-07-10"], ["太（7月）", "太", "2000-07-10"], ["汀（4月）", "汀", "2003-04-20"]]
idx = (P / 'landing' / 'pk' / 'page' / 'index.html').read_text(encoding='utf8')
a = idx.index('const C='); b = idx.index(';\nconst v=')
idx = idx[:a] + 'const C=' + json.dumps(C, ensure_ascii=False) + ',S=' + json.dumps(S, ensure_ascii=False) + idx[b:]
o = idx[idx.index('<title>'):idx.index('</title>') + 8]
idx = idx.replace(o, '<title>波打ちぎわの切れ目と波のペース：比べる</title>')
o, n = "k=C.some(c=>c[0]===a)?a:C[1][0]", "k=C.some(c=>c[0]===a)?a:C[0][0]"
if idx.count(o) != 1:
    sys.exit('anchor ' + o)
(D / 'index.html').write_text(idx.replace(o, n), encoding='utf8')
print('index ok', D)

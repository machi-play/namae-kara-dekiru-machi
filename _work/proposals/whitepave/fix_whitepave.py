#!/usr/bin/env python3
"""[whitepave] 「歩道が白の時は何も感じてなかったけど、ここって白の方がいいかも 石畳でも」: in the cobbled town (石畳の旧市街) the pavements
were drawn as granite kerb stones and slabs by the shader (COBP). They go back to the plain light pavement every other town has; the
carriageway keeps its granite pavers (COBR). The pavement half of the shader, COBP and pvO are removed with it.
--tone N: the cobbled town's pavements a greyer white, toward the stone's grey (0 the plain white of every town, 1 .12, 2 .22, 3 .32, 4 .45 of the way to #8f8b82); not in winter (snow).
usage: fix_whitepave.py (--check | -o OUT) --src IN [--tone N]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--tone', type=int, default=0, choices=[0, 1, 2, 3, 4])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
K = [0, .12, .22, .32, .45][a.tone]
PC = (lambda c: "pvC(%s)" % c) if K else (lambda c: c)
def once(s):
    if t.count(s) != 1: sys.exit('anchor x%d: %s' % (t.count(s), s[:70]))
    return t.index(s)
A, B = "+(pv?/* the pavement:", ":/* the carriageway:"
i, j = once(A), once(B)
if not i < j: sys.exit('order')
t = t[:i] + "+(/* the carriageway:" + t[j + len(B):]
E = [("cobSh=pv=>sh=>{", "cobSh=sh=>{"),
     ("COBR={name:'cobR',onBeforeCompile:cobSh(0),customProgramCacheKey:()=>'cobR'},COBP={name:'cobP',onBeforeCompile:cobSh(1),customProgramCacheKey:()=>'cobP'};", "COBR={name:'cobR',onBeforeCompile:cobSh,customProgramCacheKey:()=>'cobR'};"),
     ("the streets' granite blocks and the pavements' slabs, drawn in the shader of the road top (COBR) and of the pavement (COBP)", "the streets' granite blocks, drawn in the shader of the road top (COBR; [whitepave] the pavements are plain, as in every town)"),
     ("cobAt=c=>!!c&&COB&&c.t==='road',pvO=c=>COB&&!winter?COBP:{},", "cobAt=c=>!!c&&COB&&c.t==='road'," + ("pvC=c=>COB&&!winter?mix(c,'#8f8b82',%s):c/* [whitepave] the cobbled town's pavements: a greyer white, toward the stone's grey */," % K if K else "")),
     ("x0+(al?m:s*.435),ty,z0+(al?s*.435:m),col,pvO(c),0,false)", "x0+(al?m:s*.435),ty,z0+(al?s*.435:m)," + PC("col") + ",{},0,false)"),
     ("box(a?.13:FW,.035,a?FW:.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',pvO(c),0,false)", "box(a?.13:FW,.035,a?FW:.13,x0+a*.435,ty,z0+b*.435," + PC("'#dcdcd8'") + ",{},0,false)"),
     ("box(.13,.035,.13,x0+a*.435,ty,z0+b*.435,'#dcdcd8',pvO(c),0,false)", "box(.13,.035,.13,x0+a*.435,ty,z0+b*.435," + PC("'#dcdcd8'") + ",{},0,false)")]
for old, new in E:
    once(old); t = t.replace(old, new)
for w in ('pvO', 'COBP'):
    if w in t: sys.exit('left over: ' + w)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

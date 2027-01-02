#!/usr/bin/env python3
"""Opening: a tap (or Enter/Space) anywhere but the button closes the opening at once, at any moment, instead of only jumping to the last scene."""
import argparse,sys
R=[
("const key=e=>{if((e.key==='Enter'||e.key===' ')&&e.target!==cta){e.preventDefault();skip()}};\n  vp.addEventListener('click',skip);",
 "const key=e=>{if((e.key==='Enter'||e.key===' ')&&e.target!==cta){e.preventDefault();close(false)}};\n  /* a tap anywhere but the button skips the whole opening, at any moment */vp.addEventListener('click',()=>close(false));"),
("const skip=()=>{cancelAnimationFrame(raf);raf=0;show(DUR)};\n",""),
('aria-label="オープニング（タップで最後の場面へ）"','aria-label="オープニング（タップでスキップ）"'),
]
ap=argparse.ArgumentParser();ap.add_argument('src',nargs='?',default='/home/user/name-town/index.html');ap.add_argument('--check',action='store_true');ap.add_argument('-o');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read();bad=0
for o,n in R:
    c=s.count(o)
    if c!=1:print('anchor count',c,repr(o[:70]));bad=1
    else:s=s.replace(o,n)
if bad:sys.exit(1)
if 'skip()' in s.split('const W0=$(\'opw\')')[1].split('Promise.race')[0]:print('skip still used');sys.exit(1)
print('OK',len(R),'replacements')
if not a.check:open(a.o or a.src,'w',encoding='utf-8').write(s)

#!/usr/bin/env python3
"""newtowndark: at dusk/night the new district's two finished towers and the tower under construction are dark (no lit windows, lobbies or crowns);
the podium of shops in front keeps its lights as today (user: 「建設中のビルと新しいビルの光は消して　その前にある施設は今のままでいい」).
Unlit glass at night takes the colour the town uses for a window with its light off. The crane is unchanged.
Usage: fix_newtowndark.py --src IN -o OUT  |  fix_newtowndark.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
E = [("const glass=lit?winLit:'#78c0ea',glass2=lit?winLit:'#93d0ef',go=lit?emis:{roughness:.5,metalness:0},frm='#e8edf2',dark='#3b4350';",
      "const glass=lit?winLit:'#78c0ea',glass2=lit?winLit:'#93d0ef',go=lit?emis:{roughness:.5,metalness:0},frm='#e8edf2',dark='#3b4350',"
      "tG=lit?'#2f3640':'#78c0ea',tG2=lit?'#2f3640':'#93d0ef',tgo=lit?{roughness:.25}:go;/* [newtowndark] the towers' glass: dark at dusk and night (no one is in yet); the shops keep glass/go */"),
     ("B(w-.04,.13,.012,glass,px,.03,pz+d/2+.006,go,false);B(w,h,d,gl,px,.2,pz,go);", "B(w-.04,.13,.012,tG,px,.03,pz+d/2+.006,tgo,false);B(w,h,d,gl,px,.2,pz,tgo);"),
     ("B(w*.7,.16,d*.7,gl,px,.2+h,pz,go);", "B(w*.7,.16,d*.7,gl,px,.2+h,pz,tgo);"),
     ("tower(-.5,-.5,.48,.44,1.35,glass,'#ffffff');tower(-.02,-.62,.34,.32,.95,glass2,'#ffffff');", "tower(-.5,-.5,.48,.44,1.35,tG,'#ffffff');tower(-.02,-.62,.34,.32,.95,tG2,'#ffffff');"),
     ("for(let f=0;f<3;f++){B(.46,fh-.02,.012,glass,bx,.2+f*fh+.13,bz+.21,go,false);B(.012,fh-.02,.42,glass,bx+.23,.2+f*fh+.13,bz,go,false)}",
      "for(let f=0;f<3;f++){B(.46,fh-.02,.012,tG,bx,.2+f*fh+.13,bz+.21,tgo,false);B(.012,fh-.02,.42,tG,bx+.23,.2+f*fh+.13,bz,tgo,false)}")]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read()
for A, B in E:
    n = s.count(A)
    if n != 1: sys.exit(f'anchor x{n}: {A[:60]}')
    s = s.replace(A, B)
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s); print('wrote', a.o)

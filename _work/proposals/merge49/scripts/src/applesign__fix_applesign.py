"""りんご園の看板のちらつき: the two posts ran up to exactly the board's top (GY+.2), so each post's top face lay in the
board's top face and flickered there. The posts now stop 5 mm under the top, inside the board.
The posts (radius 6 mm) also reached exactly the board's faces (half its 12 mm depth), so a post's edge lay in each face; the board is now 14 mm deep
(the posts 1 mm inside both faces) and its lettering stands 1.5 mm proud of the face as before.
python3 fix_applesign.py [--check] [--src IN] -o OUT"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
E=[("post(gx+dx,GY,gz+dz,.2,.006,.006,'#7a5a3a',5)","post(gx+dx,GY,gz+dz,.195,.006,.006,'#7a5a3a',5)"),
   ("box(.17,.07,.012,gx,GY+.13,gz,'#f4ead8',{},RYA)","box(.17,.07,.014,gx,GY+.13,gz,'#f4ead8',{},RYA)"),
   ("const [fx,fz]=DW(0,-.0075);m.position.set(gx+fx,GY+.165,gz+fz)","const [fx,fz]=DW(0,-.0085);m.position.set(gx+fx,GY+.165,gz+fz)")]
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
for o,n in E:
  c=s.count(o)
  if c!=1:sys.exit(f'anchor count {c}: {o[:60]}')
  s=s.replace(o,n)
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o).startswith('/home/user/name-town'):sys.exit('refusing to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)

# python3 jdiff.py dir : per pair, count pixels changed by > 60 (sum of channels) that are not on an edge of the first frame; write a sheet of the worst
import sys,glob,os
from PIL import Image,ImageChops,ImageFilter
D=sys.argv[1];R=[]
for f in sorted(glob.glob(D+'/*_0.png')):
  a=Image.open(f).convert('RGB');b=Image.open(f[:-6]+'_1.png').convert('RGB')
  d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>25 else 0)
  edge=a.convert('L').filter(ImageFilter.FIND_EDGES).point(lambda v:255 if v>12 else 0).filter(ImageFilter.MaxFilter(5))
  m=ImageChops.subtract(d,edge);n=sum(1 for v in m.getdata() if v);R.append((n,os.path.basename(f)[:-6]))
  m.save(f[:-6]+'_d.png')
R.sort(reverse=True)
for n,t in R[:12]:print(n,t)
print('pairs',len(R),'total',sum(n for n,_ in R))

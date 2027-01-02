# python3 diff.py : (1) pixels that differ between two draws of the same pose (check/*_a.png vs *_b.png), counted in the middle of the view
#   (the island's two drifting edge clouds are the app's own animation and lie outside it); (2) shimmer: mean change between neighbouring frames of the slow turn, per style
import glob,re
from PIL import Image, ImageChops, ImageStat
C=(200,0,760,560)
for a in sorted(glob.glob('/home/user/proposals/windows/check/*_a.png')):
    A=Image.open(a).convert('RGB').crop(C);B=Image.open(a[:-6]+'_b.png').convert('RGB').crop(C);d=ImageChops.difference(A,B).convert('L').point(lambda x:255 if x>8 else 0)
    print(a.split('/')[-1][:-6],'differing px (middle):',d.histogram()[255])
for f in sorted(glob.glob('/home/user/proposals/windows/check/*_orbit0.png')):
    k=f[:-len('0.png')];fr=[Image.open(f'{k}{i}.png').convert('L').crop(C) for i in range(5)]
    m=[ImageStat.Stat(ImageChops.difference(fr[i],fr[i+1])).mean[0] for i in range(4)]
    print(k.split('/')[-1][:-6],'turn: mean change per step %.3f'%(sum(m)/4))

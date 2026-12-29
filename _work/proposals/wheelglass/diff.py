# python3 diff.py : (1) same pose drawn twice 250 ms apart: differing pixels over the whole frame (r_ = motion reduced) and inside the cabin's box on screen (n_ = normal motion, wheel stopped)
#   (2) grazing: the graze view turned 0.05 deg x5, mean change between neighbouring frames inside the cabin box, per variant (flicker would raise it above 現在)
import glob,json,os
from PIL import Image, ImageChops, ImageStat
D='/home/user/proposals/wheelglass/check/'
def cnt(A,B):return ImageChops.difference(A,B).convert('L').point(lambda x:255 if x>0 else 0).histogram()[255]
res={}
for a in sorted(glob.glob(D+'*_a.png')):
    k=os.path.basename(a)[:-6];A=Image.open(a).convert('RGB');B=Image.open(a[:-6]+'_b.png').convert('RGB')
    bx=json.load(open(a[:-6]+'_box.json'));c=(max(0,int(bx['x'])-4),max(0,int(bx['y'])-4),min(A.width,int(bx['x']+bx['w'])+4),min(A.height,int(bx['y']+bx['h'])+4))
    whole=cnt(A,B);cab=cnt(A.crop(c),B.crop(c)) if c[2]>c[0] and c[3]>c[1] else -1
    res[k]={'whole':whole,'cabin':cab};print(k,'whole',whole,'cabin',cab)
for f in sorted(glob.glob(D+'*_turn0.png')):
    k=f[:-len('0.png')];fr=[Image.open(f'{k}{i}.png').convert('L') for i in range(5)]
    m=[ImageStat.Stat(ImageChops.difference(fr[i],fr[i+1])).mean[0] for i in range(4)]
    print(os.path.basename(k)[:-5],'graze turn: mean change per 0.05deg step %.3f'%(sum(m)/4));res[os.path.basename(k)[:-5]+'_turn']=sum(m)/4
json.dump(res,open('/home/user/proposals/wheelglass/diff.json','w'),indent=1)

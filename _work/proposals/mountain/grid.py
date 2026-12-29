import sys
from PIL import Image
# grid.py OUT cols scale files...
out,cols,sc=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);fs=sys.argv[4:]
ims=[Image.open(f) for f in fs];W,H=ims[0].size;w,h=int(W*sc),int(H*sc);rows=(len(ims)+cols-1)//cols
o=Image.new('RGB',(w*cols,h*rows),'white')
for k,im in enumerate(ims):o.paste(im.resize((w,h)),((k%cols)*w,(k//cols)*h))
o.save(out)

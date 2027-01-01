from PIL import Image, ImageFilter, ImageDraw, ImageOps
import numpy as np, json, base64, sys
P=sys.argv[1]
a=np.array(Image.open(P).convert('RGB')).astype(float);R,G,B=a[...,0],a[...,1],a[...,2]
boxes={'br':(31,31,141,138),'bg':(33,185,141,292),'lr':(187,28,324,140),'lg':(188,178,326,292)}
f={'br':(G-150)/60+.5,'bg':(R-185)/50+.5,'lr':np.minimum((R-150)/60,(R-G-50)/60)+.5,'lg':np.minimum((G-150)/60,(G-R-25)/40)+.5}
# fine gaps the picture shows only faintly, in 430-px lamp coordinates; for the standing figures as offsets from the body's axis, mirrored
cuts={'bg':[(284,170,296,238)],'lg':[(262,172,272,238)]}
symc={'br':[(41,150,38,252),(0,285,0,388)],'lr':[]}
N=96;K=4;W=N*K;out={};prev=Image.new('L',(N*2*4+50,N*2+10),128)
for i,(k,(x0,y0,x1,y1)) in enumerate(boxes.items()):
    c=np.clip(f[k][y0:y1,x0:x1],0,1);e=5;c[:e]=0;c[-e:]=0;c[:,:e]=0;c[:,-e:]=0
    im=Image.fromarray((c*255).astype('uint8')).resize((W,W),Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.6));s=W/430
    if k in symc:
        arr=np.array(im).astype(float);cx=int(round((arr.sum(0)*np.arange(W)).sum()/arr.sum()))
        sh=Image.fromarray(arr.astype('uint8')).transform((W,W),Image.AFFINE,(1,0,cx-W//2,0,1,0))
        im=Image.blend(sh,ImageOps.mirror(sh),.5)
    im=im.point(lambda v:255 if v>128 else 0);d=ImageDraw.Draw(im)
    for (ax,ay,bx,by) in cuts.get(k,[]):d.line((ax*s,ay*s,bx*s,by*s),fill=0,width=9)
    for (ax,ay,bx,by) in symc.get(k,[]):
        for sg in (-1,1):d.line((W/2+sg*ax*s,ay*s,W/2+sg*bx*s,by*s),fill=0,width=9)
    b=np.array(im.filter(ImageFilter.GaussianBlur(1)).resize((N,N),Image.LANCZOS))>128
    out[k]=base64.b64encode(np.packbits(b.flatten()).tobytes()).decode()
    prev.paste(Image.fromarray((b*255).astype('uint8')).resize((N*2,N*2),Image.NEAREST),(5+i*(N*2+10),5))
json.dump(out,open(sys.argv[2],'w'));prev.save(sys.argv[3])

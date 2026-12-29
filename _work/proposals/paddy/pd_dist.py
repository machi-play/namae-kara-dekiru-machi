# colour distance at the normal (全体) camera: mean CIELAB of 9x9 px patches at every paddy cell centre vs. river / pond / sea / flower field in the same picture
import json,glob,os,numpy as np
from PIL import Image
D='/home/user/proposals/paddy/dist/'
def lab(rgb):
    c=rgb/255.0;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
    M=np.array([[.4124,.3576,.1805],[.2126,.7152,.0722],[.0193,.1192,.9505]]);xyz=c@M.T/np.array([.9505,1,1.089])
    f=np.where(xyz>.008856,np.cbrt(xyz),7.787*xyz+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
res={}
for pf in sorted(glob.glob(D+'pts_*.json')):
    P=json.load(open(pf))
    for k,pts in P.items():
        im=np.asarray(Image.open(D+k+'.png').convert('RGB')).astype(float);L=lab(im);H,W=L.shape[:2];sx=1.0  # screenshots at device scale 1: css px = image px
        def patch(x,y):
            x=int(x*sx);y=int(y*sx)
            if x<4 or y<4 or x>=W-4 or y>=H-4:return None
            return L[y-4:y+5,x-4:x+5].reshape(-1,3)
        m={};tex={}
        for kind,ps in pts.items():
            if kind=='pond':ps=[[sum(p[0] for p in ps)/len(ps),sum(p[1] for p in ps)/len(ps)]]  # a round pond: its cells' corners are grass; sample its middle
            pp=[q for q in (patch(*p) for p in ps) if q is not None]
            if not pp:continue
            A=np.concatenate(pp);m[kind]=A.mean(0);tex[kind]=float(np.mean([q.std(0)[0] for q in pp]))
        if 'paddy' not in m:continue
        row={o:round(float(np.linalg.norm(m['paddy']-m[o])),1) for o in m if o!='paddy'}
        row['texL']=round(tex['paddy'],1);row['paddyLab']=[round(float(v),1) for v in m['paddy']]
        res[k]=row
json.dump(res,open(D+'dist_result.json','w'),ensure_ascii=False,indent=0)
for k,r in res.items():print(k,r)

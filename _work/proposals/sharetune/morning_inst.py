def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
import sys
src,out=sys.argv[1:3]
t=open(src,encoding='utf-8').read()
t=rep(t,"  const sg=c.createRadialGradient(0,0,0,0,0,1);sg.addColorStop(0,'rgba(60,110,165,.26)')","  window.__pre=c.canvas.toDataURL();const sg=c.createRadialGradient(0,0,0,0,0,1);sg.addColorStop(0,'rgba(60,110,165,.26)')")
t=rep(t,"  /* the label, its type and padding in step with its height */const lk=","  window.__bg=c.canvas.toDataURL();window.__nm=null;window.__s6={S6TH,s6Card,s6Cv,get S(){return s6S}};/* the label, its type and padding in step with its height */const lk=")
t=rep(t,"c.textAlign='center';c.textBaseline='alphabetic';s6Word(c,th,tt,nt,W/2,L.nameY+nf*.36);","c.textAlign='center';c.textBaseline='alphabetic';window.__nm={nt,nf,nw,y:L.nameY+nf*.36};s6Word(c,th,tt,nt,W/2,L.nameY+nf*.36);")
open(out,'w',encoding='utf-8').write(t)

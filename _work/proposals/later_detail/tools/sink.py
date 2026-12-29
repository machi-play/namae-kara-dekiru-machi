# python3 sink.py IN.html OUT.html : debug copy that records, for every mountain tree (fir / broadleaf crown), how deep its faces go under the ground
import sys
h=open(sys.argv[1],encoding='utf-8').read()
def rep(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:60]);h=h.replace(a,b)
rep("const solid=(col,rings,apex,x,z,tip)=>{","const solid=(col,rings,apex,x,z,tip)=>{if(!window.__ROCK)window.__SK(rings,apex,surfY,x,z);")
rep("const rock=(x,z,r,col,q)=>{","const rock=(x,z,r,col,q)=>{window.__ROCK=1;")
rep("const conifer=(x,z,h,r,col,q,tip)=>{","const conifer=(x,z,h,r,col,q,tip)=>{window.__ROCK=0;")
rep("const crown=(x,z,h,r,col,q)=>{","const crown=(x,z,h,r,col,q)=>{window.__ROCK=0;",1)
SK=r'''<script>
window.__SKR=new Map();
window.__SK=(rings,apex,S,x,z)=>{const F=[];for(let r=0;r+1<rings.length;r++){const A=rings[r],B=rings[r+1],n=A.length;for(let k=0;k<n;k++){const k2=(k+1)%n;F.push([A[k],A[k2],B[k2],'s'+r],[A[k],B[k2],B[k],'s'+r])}}
  if(apex){const A=rings[rings.length-1],n=A.length;for(let k=0;k<n;k++)F.push([A[k],A[(k+1)%n],apex,'a'+rings.length])}
  let d=0,wh='';const W=[[1,0,0],[0,1,0],[0,0,1],[.5,.5,0],[.5,0,.5],[0,.5,.5],[1/3,1/3,1/3],[.7,.15,.15],[.15,.7,.15],[.15,.15,.7],[.45,.45,.1],[.45,.1,.45],[.1,.45,.45]];
  F.forEach(([a,b,c,t])=>W.forEach(([u,v,w],wi)=>{const px=a[0]*u+b[0]*v+c[0]*w,py=a[1]*u+b[1]*v+c[1]*w,pz=a[2]*u+b[2]*v+c[2]*w;const dd=S(px,pz)-py;if(dd>d){d=dd;wh=t+':'+wi+':'+(S(px,pz)-Math.min(a[1],b[1],c[1])).toFixed(3)}}));(window.__SKW=window.__SKW||[]).push([d,wh,x,z]);
  const k=x.toFixed(3)+','+z.toFixed(3);window.__SKR.set(k,Math.max(window.__SKR.get(k)||0,d))};
</script>
'''
i=h.index('<script type="module"');h=h[:i]+SK+h[i:]
open(sys.argv[2],'w',encoding='utf-8').write(h)

import sys,subprocess
FIX='/home/user/namae-kara-dekiru-machi/_work/proposals/sharetitle/fix_sharetitle.py'
SRC='/tmp/claude-0/s/639608065090/scratchpad/build/dm.html'
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
for v in '12':
    subprocess.check_call(['python3',FIX,'--variant',v,'--src',SRC,'-o','p%s.html'%v])
    t=open('p%s.html'%v,encoding='utf-8').read()
    t=rep(t,"  const sg=c.createRadialGradient(0,0,0,0,0,1);sg.addColorStop(0,'rgba(60,110,165,.26)')",
      "  window.__pre=c.canvas.toDataURL();const __rest=(c,__nb)=>{const sg=c.createRadialGradient(0,0,0,0,0,1);sg.addColorStop(0,'rgba(60,110,165,.26)')")
    t=rep(t,"if(I.birds)s6Birds(","if(I.birds&&!__nb)s6Birds(")
    t=rep(t,"if(best){c.fillStyle=col;","if(best){window.__birds={x:best[0],y:best[1],k};c.fillStyle=col;")
    t=rep(t,"if(i<2){c.fillStyle=S6.rule;c.fillRect(x,y+L.rowH-4,colw,2)}}))};",
      "if(i<2){c.fillStyle=S6.rule;c.fillRect(x,y+L.rowH-4,colw,2)}}))};__rest(c);{const v=s6Cv(W,H);__rest(v.getContext('2d'),1);window.__low=v.toDataURL();"
      "window.__info={name:T.name,who:S.who,time:T.time,season:T.season,seed:T.seed,fx:[...T.fx],cv:[...T.cv],birds:I.birds,cy,ix,iy,iw,ih}}};")
    open('t%s.html'%v,'w',encoding='utf-8').write(t)
print('ok')

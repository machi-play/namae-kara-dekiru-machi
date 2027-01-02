#!/usr/bin/env python3
"""towerdoor2: the observation tower's entrance read as a plain dark frame with two flat blue panels; with 案1's bottom rail its top went up behind
the name board (user: 「逆に上枠が見えにくくなっているかも あと、純粋に自動ドア？に見えない」). It is now an automatic sliding door like a shop's or a
station building's aluminium one: a full frame (jambs, a flush threshold/track, a slim operator box with a small sensor as its head), two sliding
leaves with slim stiles and a thin meeting line in front of fixed side lights, tinted glass with a soft reflection, a round 自動ドア sticker at chest
height on each leaf and a mat in front. The whole door sits a little below the name board, with wall between. At night the glass shows warm light.
--variant 1: aluminium silver frame; --variant 2: dark bronze frame.
Usage: fix_towerdoor2.py --variant 1|2 --src IN -o OUT  |  fix_towerdoor2.py --variant 1|2 --check --src IN"""
import argparse, sys, os
A = "B(.15,.13,.012,'#4a5058',0,by,BS+.004,{},false);B(.13,.12,.014,lit?winLit:'#6fb6e0',0,by,BS+.006,lit?emis:{roughness:.5,metalness:0},false);B(.004,.12,.016,'#4a5058',0,by,BS+.008,{},false);"
COL = {1: ("'#c3c9cf'", "'#aab2ba'", "'#8fb6c6'", "'#3a4048'"),   # frame/header, stiles, glass, seal
       2: ("'#54483e'", "'#43392f'", "'#7f9ca5'", "'#22201e'")}
TPL = ("{/* [towerdoor2] an automatic sliding door (after the aluminium doors of shops and station buildings): jambs, a flush threshold, a slim operator box with a small sensor as its head, "
       "fixed side lights, two sliding leaves with slim stiles meeting on a thin dark seal, tinted glass with a soft reflection, a round 自動ドア sticker on each leaf, a mat in front; "
       "it all sits below the name board, with wall between; boxes from their extents, no two faces in one plane */"
       "const FR=@FR@,ST=@ST@,GC=@GC@,SL=@SL@,gO=lit?emis:{roughness:.18,metalness:.15},gl=lit?mix(winLit,'#ffffff',.15)/* stays lit, like the stadium's entrance */:GC,"
       "D=(x0,x1,y0,y1,z0,z1,c,o)=>B(x1-x0,y1-y0,z1-z0,c,(x0+x1)/2,by+y0,BS+(z0+z1)/2,o||{},false),Z=BS;"
       "D(-.119,.119,0,.003,0,.024,FR,{roughness:.4,metalness:.3});"  # threshold / track, flush on the paving
       "D(-.12,.12,.097,.117,0,.018,FR,{roughness:.45,metalness:.25});D(-.016,.016,.0955,.0975,.0165,.0185,'#2b2f35');"  # operator box, sensor under its front
       "[-1,1].forEach(s=>{D(s<0?-.119:.111,s<0?-.111:.119,.003,.097,0,.014,FR,{roughness:.45,metalness:.25});"  # jambs
       "D(s<0?-.1115:.0695,s<0?-.0695:.1115,.0035,.0965,.0005,.005,gl,gO);D(s<0?-.111:.07,s<0?-.07:.111,.0035,.009,0,.006,ST);D(s<0?-.111:.07,s<0?-.07:.111,.092,.0965,0,.006,ST);"  # fixed side light
       "const a=s<0?-.0705:.0005,b=s<0?-.0005:.0705;D(a+.001,b-.001,.004,.096,.0065,.0095,gl,gO);"  # leaf glass
       "D(a,a+.005,.0035,.0965,.006,.012,ST);D(b-.005,b,.0035,.0965,.006,.012,ST);D(a+.0045,b-.0045,.0035,.0115,.006,.0118,ST);D(a+.0045,b-.0045,.0915,.0965,.006,.0118,ST);"  # stiles and rails
       "if(!lit){const r=add(new THREE.BoxGeometry(.0035,.034,.0006),new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.32,depthWrite:false}),(a+b)/2-s*.008,by+.072,Z+.0099,{},false);r.rotation.z=.55;"
       "const r2=r.clone();r2.scale.set(.6,.7,1);r2.position.x+=.009;r2.position.y-=.004;g.add(r2)}"  # soft reflection streaks on the glass
       "const st=add(new THREE.CircleGeometry(.0065,16),new THREE.MeshBasicMaterial({map:TDS(),transparent:true,alphaTest:.3,color:lit?'#fff3e0':'#ffffff'}),s*.014,by+.056,Z+.0101,{},false)});"  # 自動ドア sticker at chest height
       "D(-.0008,.0008,.0035,.0965,.006,.0115,SL);"  # the meeting line
       "D(-.075,.075,0,.0035,.025,.056,'#5a5550',{roughness:1})}")  # the mat
TDS = ("const TDS=()=>{if(TDS.t)return TDS.t;const c=document.createElement('canvas');c.width=c.height=64;const t=c.getContext('2d');t.fillStyle='#ffffff';t.beginPath();t.arc(32,32,31,0,7);t.fill();"
       "t.strokeStyle='#2f78c4';t.lineWidth=4;t.beginPath();t.arc(32,32,27,0,7);t.stroke();t.fillStyle='#2f78c4';t.font='bold 11px sans-serif';t.textAlign='center';t.textBaseline='middle';t.fillText('自動',32,26);t.fillText('ドア',32,39);"
       "const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;return TDS.t=x};")
def patch(s, v):
    fr, st, gc, sl = COL[v]
    return s.replace(A, TDS + TPL.replace('@FR@', fr).replace('@ST@', st).replace('@GC@', gc).replace('@SL@', sl))
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--variant', type=int, choices=[1, 2], required=True); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
    s = open(a.src, encoding='utf8').read(); n = s.count(A)
    if n != 1: sys.exit(f'anchor x{n}')
    if 'TDS' in s and 'const TDS=' in s: sys.exit('already patched')
    if a.check: print('check ok'); sys.exit(0)
    if not a.o: sys.exit('need -o')
    if os.path.realpath(a.o).startswith('/home/user/name-town' + os.sep) or os.path.realpath(a.o) == '/home/user/name-town': sys.exit('refusing to write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(patch(s, v=a.variant)); print('wrote', a.o)

#!/usr/bin/env python3
"""fix_xing2: level crossings by tunnel mouths, the walkway over a crossing, the overhead line inside a railway tunnel.

Applies on top of main + main_rail_xing_fix.py (use main_rail_xing_fix_rebased.py next to this file for the current main).
usage:  fix_xing2.py IN.html OUT.html      write OUT (IN is never touched unless OUT is the same path)
        fix_xing2.py --check IN.html       only check that every anchor occurs exactly once, write nothing

 1 no level crossing at a tunnel mouth (or under a buffer stop): when a line's last cell before its tunnel portal or buffer stop
   is a street, the line is cut back before that street (and before a river bridge that would be left as a dead end) and ends
   at a buffer stop with the terminal anchor of main_rail_xing_fix; the street stays an ordinary street and the hill keeps its
   retaining wall with no portal in it.  Done at the very end of layout(), after every random draw: the town's random stream and
   every other cell are unchanged.
 2 the walkway over a crossing (踏切道の歩行者通路): the raised pavement stops where the deck's grade meets its top (.28 from the
   track, just before the barrier line), from there people walk at road grade on a coloured walkway (カラー舗装) marked off from
   the lane by a white 外側線, across the crossing panels too; 護輪軌条 (guard rails) inside the running rails form the flangeways;
   stop lines (一時停止線) on both approaches in the entering lane.  Builds on the deck of main_rail_xing_fix (replaces its
   pavement ramps, keeps its grade, panels, posts and barrier machines).
 3 railway tunnels: no row of road-tunnel lamps on the crown (the orange square, which the messenger also ran through);
   the overhead line runs on into a bored tunnel to its end on hangers from the crown; at an unbored (shallow) portal
   it ends at the dark end wall instead of piercing it.  The dark end wall of an unbored railway portal moves 1 cm out (o .029 -> .039),
   in front of the hill's ground slab (o .030), whose grass face otherwise showed as a green band across the mouth (in about half
   of all railway portals, main included).
"""
import sys

P = [
# 1. cut a line back from a street next to its tunnel portal / buffer stop (after every random draw of the layout)
("  return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};",
 "  /* [xing2] no level crossing right at a tunnel mouth or under a buffer stop: a line whose last cell before the portal (or the stop) is a street is cut back before it\n"
 "     (and before a girder bridge that would be left as a dead end); it ends at a buffer stop instead, and the street stays an ordinary street. Here, after every\n"
 "     random draw of the layout, so nothing else in the town changes */\n"
 "  all.forEach(c=>{const RL=c.o?.k==='lm'&&c.o.ref.rail;if(!RL||RL.xc2)return;RL.xc2=1;[RL.neg,RL.pos].forEach(R=>{if(R.end!=='tunnel'&&R.end!=='buffer')return;let k=R.cells.length;while(k&&R.cells[k-1].t==='road')k--;if(k===R.cells.length)return;\n"
 "    while(k&&R.cells[k-1].t==='river')k--;R.cells.slice(k).forEach(q=>{q.rail=0;q.railCut=1});R.cut=R.cells.length-k;R.cells=R.cells.slice(0,k);R.end='buffer'})});\n"
 "  return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"),
# 3. railway tunnels: no crown lamps (and no warm pools they would cast)
("emit('lampI',{g:bx(-.011,.011,-.013,.007,-lh,lh)",
 "/* [xing2] a railway tunnel has no row of road-tunnel lamps on its crown (the overhead line runs there) */if(!rail)emit('lampI',{g:bx(-.011,.011,-.013,.007,-lh,lh)"),
("let w=0;lampA.forEach((L,i)=>", "let w=0;(rail?[]:lampA).forEach((L,i)=>"),
("lampO=lampA.slice(0,3);", "lampO=rail?[]:lampA.slice(0,3);"),
# 3. the overhead line inside the tunnel
("const RFend=(xe,sg)=>{",
 "/* [xing2] inside a bored railway tunnel the overhead line runs on to the bore's end (2.5 mm short of its dark end wall), hung from the crown on hangers about every .14 */\n"
 "const RFbore=(xe,sg,ti)=>{if(!ti||ti.oB>=0)return;const xs=xe-sg*.0415,xi=xe+sg*(-ti.oB-.0065),yc=ti.hs+ti.r-.006;RFwire(Math.min(xs,xi),Math.max(xs,xi));\n"
 "  const L=-ti.oB-.06,n=Math.max(1,Math.round(L/.14));for(let k=0;k<=n;k++){const o=.03+k*(L-.03)/n;RFP.box(.005,yc+.0005-.4895,.005,'#5c636c',xe+sg*o,.4895,TZ)}};\n"
 "/* [xing2] the walkway over a crossing: a ramp of the deck's grade cut off where it meets the pavement's top (a trapezoid in (distance from the track, height)) */\n"
 "const RFtrap=(x0,x1,wa,wb,ya,yb,yl)=>{const s=new THREE.Shape([new THREE.Vector2(wa,yl),new THREE.Vector2(wb,yl),new THREE.Vector2(wb,yb),new THREE.Vector2(wa,ya)]),e=new THREE.ExtrudeGeometry(s,{depth:x1-x0,bevelEnabled:false});e.rotateY(-Math.PI/2);e.translate(x1,0,TZ);return e};\n"
 "const RFend=(xe,sg)=>{"),
("R.tinfo=tunRail(g,xe,sg,TZ,hl?topY(hl)-y:.6,hl?capC(hl):'#8cc063',hl)}",
 "R.tinfo=tunRail(g,xe,sg,TZ,hl?topY(hl)-y:.6,hl?capC(hl):'#8cc063',hl);RFbore(xe,sg,R.tinfo)}"),
# 3. the wires of the last cell before a portal end at the portal's dark end wall (an unbored portal) or meet the line inside the bore
("RFwire(cl&&sg<0?x0+.085:x0,cl&&sg>0?x1-.085:x1)",
 "const tt=c===R.cells[R.cells.length-1]&&R.end==='tunnel'?.0415:0;RFwire(cl&&sg<0?x0+.085:x0+(sg<0?tt:0),cl&&sg>0?x1-.085:x1-(sg>0?tt:0))"),
("!E?.96:E.cells.length||E.end==='tunnel'?1:", "!E?.96:E.cells.length?1:E.end==='tunnel'?.9585:"),
# 2. the deck: walkway at road grade, white outer lines, guard rails, the pavement ending at the grade
("const RFdeck=(lx,yr,ts=0,W=.41)=>{", "const RFdeck=(lx,yr,ts=0,W=.41,zc=TZ)=>{"),
("  RFP.box(.74,RBOT-yr,.22,BASE,lx,yr,TZ);[-1,1].forEach(s=>{const a=s<0?xa:lx+.37,b=s<0?lx-.37:xb;RFP.box(b-a,RBOT-yp,.22,BASE,(a+b)/2,yp,TZ)});\n"
 "  RFP.box(xw,RTOP-RBOT,.116,PAN,xc,RBOT,TZ);[-1,1].forEach(s=>RFP.box(xw,RTOP-RBOT,.034,PAN,xc,RBOT,TZ+s*.093));\n"
 "  const wp=.11+(W-.11)*(RTOP-yp)/(RTOP-yr);[-1,1].forEach(s=>{/* the road's ramp 1 mm short of each kerb, so its slope never shares a plane with the pavement's */RFP.geo(RFwedge(lx-.369,lx+.369,s*.11,s*W,RTOP,yr),ASP);[-1,1].forEach(k=>RFP.geo(k<0?RFwedge(xa,lx-.37,s*.11,s*wp,RTOP,yp):RFwedge(lx+.37,xb,s*.11,s*wp,RTOP,yp),PAV))});\n",
 "  /* [xing2] after Japanese crossings: the raised pavement stops where the deck's grade meets its top (wp, before the barrier line); from there people cross at road grade on a coloured\n"
 "     walkway, marked off from the lane by a white 外側線 that runs on across the panels; 護輪軌条 inside the running rails form the 6 mm flangeways (the app's own pavement is left out on a crossing cell: built here) */\n"
 "  const WLK='#6e9c72',LIN='#f1efe6',GRD='#7d8189',wp=.11+(W-.11)*(RTOP-yp)/(RTOP-yr),XS=[[xa,lx-.37,WLK],[lx-.37,lx-.35,LIN],[lx-.35,lx+.35,ASP],[lx+.35,lx+.37,LIN],[lx+.37,xb,WLK]].filter(q=>q[1]-q[0]>1e-4);\n"
 "  RFP.box(xw,RBOT-yr,.22,BASE,xc,yr,TZ);\n"
 "  XS.forEach(([a,b,cc])=>{const w=b-a,xm=(a+b)/2,pc=cc===LIN?LIN:PAN;RFP.box(w,RTOP-RBOT,.108,pc,xm,RBOT,TZ);[-1,1].forEach(s=>{RFP.box(w,RTOP-RBOT,.004,GRD,xm,RBOT,TZ+s*.056);RFP.box(w,RTOP-RBOT,.034,pc,xm,RBOT,TZ+s*.093)});\n"
 "    [-1,1].forEach(s=>{if(cc===WLK){RFP.geo(RFtrap(a,b,s*.11,s*wp,RTOP,yp,yr),WLK);const e=s>0?zc+.5:zc-.5,z0=TZ+s*wp;if(s*(e-z0)>1e-3)RFP.box(w,.035,Math.abs(e-z0),PAV,xm,yr,(e+z0)/2)}else RFP.geo(RFwedge(a,b,s*.11,s*W,RTOP,yr),cc)})});\n"),
("Math.min(rc(c)[1]+.5-TZ,TZ-rc(c)[1]+.5));", "Math.min(rc(c)[1]+.5-TZ,TZ-rc(c)[1]+.5),rc(c)[1]);"),
# 2. the app's pavement is not laid on a crossing cell (the deck builds it), and stop lines on both approaches
("/* wide pavements along both kerbs */[-1,1].forEach(s=>box(al?1:.13,.035,al?.13:1,x0+(al?0:s*.435),ty,z0+(al?s*.435:0),'#dcdcd8',{},0,false))}",
 "/* wide pavements along both kerbs (on a level crossing the crossing's deck lays them, stopping short of the track) */if(!c.rail)[-1,1].forEach(s=>box(al?1:.13,.035,al?.13:1,x0+(al?0:s*.435),ty,z0+(al?s*.435:0),'#dcdcd8',{},0,false));\n"
 "          /* [xing2] a stop line (一時停止) across the entering lane on each approach to a level crossing */if(!c.rail)(al?[[1,0],[-1,0]]:[[0,1],[0,-1]]).forEach(([a,b])=>{const m=C[c.i+a]?.[c.j+b];if(!m||m.t!=='road'||!m.rail||Math.abs(topY(m)-ty)>.01)return;box(a?.025:.34,.007,a?.34:.025,x0+a*.44+b*.19,ty-.003,z0+b*.44-a*.19,'#fbfaf5',{},0,false)})}"),
# 4. the warning post (踏切警報機), rebuilt: striped post on the pavement, a black lamp beam on its face, round back plates larger than the lamps, each lens set 1 mm
#    back inside a short ring hood with a half-cylinder visor over its top (no part crossing another), the crossbuck (踏切警標) above on a bracket, a direction
#    indicator (方向指示器) below the beam
("for(let q=0;q<4;q++)B(.022,.05,.022,q%2?'#1d1f24':'#f3c623',px,q*.05,pz);B(.09,.03,.014,'#1d1f24',hx,.21,pz+f*.012,{},false);[-1,1].forEach(m=>{const lm=add(SPH(.012,8,6),new THREE.MeshStandardMaterial({color:'#e0332b',emissive:'#ff2a1a',emissiveIntensity:0}),hx+m*.028,.225,pz+f*.022,{},false);lm.userData.m=m;xg.push(lm)});",
 "RFwarn(px,hx,pz,f,topY(c)-y+.035,lx);"),
("const RFend=(xe,sg)=>{",
 "/* [xing2] the warning post: every part in the post's frame (z out of the post's face toward the cars: beam .011-.023, back plates .023-.027, lens .027-.030 set 1 mm inside the\n"
 "   ring hood .027-.031, the visor (upper half cylinder, 2 mm thick) .031-.041; crossbuck bracket .011-.019, board .019-.023; direction indicator .011-.025, its arrows 2.5 mm proud) */\n"
 "const RFXT=(()=>{if(window.__rfXT)return window.__rfXT;const S=128,cv=document.createElement('canvas');cv.width=cv.height=S;const x=cv.getContext('2d'),im=x.createImageData(S,S),a=.075;\n"
 "  for(let j=0;j<S;j++)for(let i=0;i<S;i++){const px=(i+.5)/S*2*a-a,py=a-(j+.5)/S*2*a,s1=(px+py)/Math.SQRT2,n1=(py-px)/Math.SQRT2,s2=(px-py)/Math.SQRT2,s=Math.abs(n1)<=.0125?s1:s2,k=Math.floor((s+a)/.025)%2,o=(j*S+i)*4;im.data[o]=k?29:243;im.data[o+1]=k?31:198;im.data[o+2]=k?36:35;im.data[o+3]=255}\n"
 "  x.putImageData(im,0,0);const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;return window.__rfXT=tx})();\n"
 "const RFxs=(a,b)=>{const P=[];for(let k=0;k<4;k++){const th=Math.PI/4+k*Math.PI/2,d=[Math.cos(th),Math.sin(th)],n=[-d[1],d[0]],nt=th+Math.PI/4;P.push(new THREE.Vector2(a*d[0]-b*n[0],a*d[1]-b*n[1]),new THREE.Vector2(a*d[0]+b*n[0],a*d[1]+b*n[1]),new THREE.Vector2(Math.cos(nt)*b*Math.SQRT2,Math.sin(nt)*b*Math.SQRT2))}return new THREE.Shape(P)};\n"
 "const RFwarn=(px,hx,pz,f,yb,lx)=>{const K='#1d1f24',Y='#f3c623',U=(gg,cx,cy)=>{if(f<0)gg.rotateY(Math.PI);return gg.translate(cx,cy,pz)},G=(gg,cc,cx,cy)=>add(U(gg,cx,cy),cc,0,0,0,{},true),sx=Math.abs(hx-px),mx=(px+hx)/2;\n"
 "  for(let q=0;q<8;q++)B(.022,.0475,.022,q%2?K:Y,px,yb+q*.0475,pz);B(.03,.01,.03,K,px,yb+.38,pz);\n"
 "  G(new THREE.BoxGeometry(.13+sx,.026,.012).translate(0,0,.017),K,mx,yb+.19);\n"
 "  [-1,1].forEach(m=>{const cx=hx+m*.042,cy=yb+.19;G(new THREE.CylinderGeometry(.022,.022,.004,24).rotateX(Math.PI/2).translate(0,0,.025),K,cx,cy);\n"
 "    const rg=new THREE.Shape();rg.absarc(0,0,.0165,0,Math.PI*2,false);const hp=new THREE.Path();hp.absarc(0,0,.0145,0,Math.PI*2,true);rg.holes.push(hp);G(new THREE.ExtrudeGeometry(rg,{depth:.004,bevelEnabled:false,curveSegments:16}).translate(0,0,.027),K,cx,cy);\n"
 "    const vs=new THREE.Shape();vs.absarc(0,0,.0165,0,Math.PI,false);vs.absarc(0,0,.0145,Math.PI,0,true);G(new THREE.ExtrudeGeometry(vs,{depth:.01,bevelEnabled:false,curveSegments:16}).translate(0,0,.031),K,cx,cy);\n"
 "    const lm=add(U(new THREE.CylinderGeometry(.0135,.0135,.003,24).rotateX(Math.PI/2).translate(0,0,.0285),cx,cy),new THREE.MeshStandardMaterial({color:'#8a2520',emissive:'#ff2a1a',emissiveIntensity:0,roughness:.35}),0,0,0,{},false);lm.userData.m=m;lm.userData.lx=lx;xg.push(lm)});\n"
 "  G(new THREE.BoxGeometry(.08,.03,.014).translate(0,0,.018),K,hx,yb+.14);[1,-1].forEach(s=>{const a=new THREE.Shape();a.moveTo(.014,0);a.lineTo(.001,.009);a.lineTo(.001,.004);a.lineTo(-.014,.004);a.lineTo(-.014,-.004);a.lineTo(.001,-.004);a.lineTo(.001,-.009);a.lineTo(.014,0);\n"
 "    const gg=new THREE.ExtrudeGeometry(a,{depth:.0025,bevelEnabled:false});if(s<0)gg.rotateZ(Math.PI);gg.translate(s*.019,0,.025);G(gg,'#e9e4cf',hx,yb+.14)});\n"
 "  G(new THREE.BoxGeometry(.02+sx,.02,.008).translate(0,0,.015),K,mx,yb+.30);\n"
 "  {const gg=new THREE.ExtrudeGeometry(RFxs(.075,.0125),{depth:.004,bevelEnabled:false}),uv=gg.attributes.uv,p=gg.attributes.position;for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/.15+.5,p.getY(i)/.15+.5);gg.translate(0,0,.019);\n"
 "    add(U(gg,hx,yb+.31),new THREE.MeshStandardMaterial({map:RFXT,roughness:.6}),0,0,0,{},true)}};\n"
 "const RFend=(xe,sg)=>{"),
# 5. crossing state from the train's own run: warning while the train is (or within 6 s will be) on the crossing, gates down 3.5 s after the warning starts; road cars wait at the stop line
("xs={neg:-.96,pos:.96},xg=[];", "xs={neg:-.96,pos:.96},xg=[],XC=[];"),
("if(c.t==='road'){RFdeck(", "if(c.t==='road'){XC.push({lx,c,w:false,cl:false,t0:0});RFdeck("),
("arm.userData.e=e;xg.push(arm)", "arm.userData.e=e;arm.userData.lx=lx;/* [xing2] built raised (open), as a crossing stands with no train near */arm.rotation.z=-e*arm.userData.up;xg.push(arm)"),
("anim.push(t=>{const u=(t%per)/per;let x=0;const from=oN?aN:aP,to=oP&&oN?aP:from;if(!oN&&!oP)x=0;else if(u<.3)x=from*(1-Math.sin(u/.3*Math.PI/2));else if(u<.55)x=0;else x=to*(1-Math.cos((u-.55)/.45*Math.PI/2));tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;\n            const near=Math.abs(x)<9&&(u<.3||u>.55);xg.forEach(o=>{if(o.isGroup){const cl=xg.length&&u>.05&&u<.95&&!(u>.32&&u<.53);o.rotation.z+=((cl?0:-o.userData.e*(o.userData.up||1.4))-o.rotation.z)*.08}else o.material.emissiveIntensity=(u>.05&&u<.95&&!(u>.32&&u<.53))&&((t/350|0)%2===(o.userData.m>0?0:1))?1.6:0})})}",
 "/* [xing2] the train waits 4 s out of sight before each run in, so a crossing near where it appears can warn and close first; each crossing warns while the train is on it or will be within 6 s,\n"
 "   its gates come down 3.5 s after the warning starts (before the train arrives), and road cars wait at the stop line while it warns (cell.xw) */\n"
 "          const W0=4000,PER=per+W0,from=oN?aN:aP,to=oP&&oN?aP:from,xAt=ms=>{if(!oN&&!oP)return 0;const m=((ms%PER)+PER)%PER;if(m<W0)return from;const u=(m-W0)/per;return u<.3?from*(1-Math.sin(u/.3*Math.PI/2)):u<.55?0:to*(1-Math.cos((u-.55)/.45*Math.PI/2))};R3.trainX=xAt;\n"
 "          anim.push(t=>{const x=xAt(t);tr.position.x=x;tr.visible=x>xs.neg-.7&&x<xs.pos+.7;\n"
 "            /* after a jump in time (a hidden tab) every warning starts afresh */if(XC.lt!=null&&(t<XC.lt||t-XC.lt>1000))XC.forEach(X=>{X.w=false});XC.lt=t;\n"
 "            XC.forEach(X=>{let w=false;for(let k=0;k<=30&&!w;k++)if(Math.abs(xAt(t+k*200)-X.lx)<1.2)w=true;if(w&&!X.w)X.t0=t;X.w=w;X.c.xw=w;X.cl=w&&t-X.t0>3500});\n"
 "            xg.forEach(o=>{const X=XC.find(q=>q.lx===o.userData.lx);if(o.isGroup){const cl=!!(X&&X.cl);o.rotation.z+=((cl?0:-o.userData.e*(o.userData.up||1.4))-o.rotation.z)*.08}else o.material.emissiveIntensity=X&&X.w&&((t/350|0)%2===(o.userData.m>0?0:1))?1.6:0})})}"),
("SIG.has(nb(sg.c,sg.dout))&&!SIG.has(sg.c)&&LS[ax(sg.dout)]!=='g'&&c.s>sg.len-.53&&c.s<sg.len-.47)return;",
 "SIG.has(nb(sg.c,sg.dout))&&!SIG.has(sg.c)&&LS[ax(sg.dout)]!=='g'&&c.s>sg.len-.53&&c.s<sg.len-.47)return;\n"
 "          /* [xing2] at a level crossing that is warning, wait with the front at the stop line (6 cm before the crossing's cell) */if(!sg.kind&&link(sg.c,sg.dout)&&nb(sg.c,sg.dout).xw&&c.s>sg.len-.3&&c.s<sg.len-.2)return;"),
# 8. the terminal anchor's foundation block 3 mm higher (top 9 mm over the ground): its top was 2 mm over the coping of a cell-edge wall (same-facing, overlapping); the guy ends .5 mm inside the block
("RFrod([xm+hx/hn*.0125,.5,mz+hz/hn*.0125],[ax,ay+.0125,az],.0012,'#5c636c');RFP.box(.016,.012,.016,'#9a9690',ax,ay,az);",
 "RFrod([xm+hx/hn*.0125,.5,mz+hz/hn*.0125],[ax,ay+.0085,az],.0012,'#5c636c');/* [xing2] foundation top 9 mm over the ground: clear of a wall's coping */RFP.box(.016,.012,.016,'#9a9690',ax,ay+.003,az);"),
# 7. an unbored railway portal's dark end wall 1 cm further out (lining from .035, wall at .039): in front of the hill's ground slab, whose face at .030 showed through as a green band; the overhead line ends 2.5 mm short of it (.0415)
("oB=bore?-bore.L:.025,", "oB=bore?-bore.L:rail?.035:.025,/* [xing2] an unbored railway portal's end wall in front of the hill's ground slab (o .030) */"),
# 6. the buffer stop's parts kept apart: posts stand on the track bed beside the sleepers' ends (not on a sleeper: no shared underside) and stop 1 cm under the beam's top; the white band 2.5 mm proud of the beam
("[-1,1].forEach(e=>{B(.03,.1,.03,'#d93a2e',bx,.04,TZ+e*.09)});B(.035,.04,.24,'#d93a2e',bx,.1,TZ);B(.037,.012,.244,'#ffffff',bx,.114,TZ,{},false);RFend(xe,sg)}",
 "/* [xing2] no two faces of the stop on one plane */[-1,1].forEach(e=>{B(.03,.084,.028,'#d93a2e',bx,.046,TZ+e*.135)});B(.035,.04,.304,'#d93a2e',bx,.1,TZ);B(.04,.012,.309,'#ffffff',bx,.114,TZ,{},false);RFend(xe,sg)}"),
]


def main():
    a = sys.argv[1:]
    check = '--check' in a
    a = [x for x in a if x != '--check']
    if len(a) != (1 if check else 2):
        sys.exit('usage: fix_xing2.py IN.html OUT.html | fix_xing2.py --check IN.html')
    t = open(a[0], encoding='utf-8').read()
    # applied in order; every anchor must occur exactly once in the text as it stands when its turn comes
    for i, (old, new) in enumerate(P):
        n = t.count(old)
        if n != 1:
            sys.exit('anchor %d found %d times: %r' % (i, n, old[:90]))
        t = t.replace(old, new)
    if check:
        print('ok: all %d anchors occur exactly once (nothing written)' % len(P))
        return
    open(a[1], 'w', encoding='utf-8').write(t)
    print('ok', len(P), 'replacements ->', a[1])


if __name__ == '__main__':
    main()

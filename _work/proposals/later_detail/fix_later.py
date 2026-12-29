#!/usr/bin/env python3
"""[later_detail] the items left for later (あとで一覧 8, 9, 14, 33, 35, 36, 52, 53, 57, 73, 78), one exact-once patch per item.
   Anchors taken from the app after merge 3 (md5 6b76f4372771da078b09ab07b881e7e0); checked again on 9df812605f0fcf732dd3f3bdc3ee15b7 (lamp: flight() also returns far, which the landing uses).

  python3 fix_later.py --check [--src index.html]                       only verify that every anchor is found exactly once; writes nothing
  python3 fix_later.py --variant N -o OUT [--src index.html] [--part a,b]  write the patched app to OUT (OUT may be the source itself)

  --variant 0  the app unchanged (現在)
  --variant 1  新: every part below as proposed
  --variant 2  別案: as 1, but sit = a lower bench (seat .042 x scale, a 36 cm bench) and hdoor = a frosted safety band on each leaf instead of no band
  --part       any of: park, sit, bath, hdoor, hsign, flood, trees, lamp, flowers, onsenwin, onsenpost (the default: all of these), or bathwet in place of bath.
               Each part touches its own anchors only, so each can go in alone; bath and bathwet need sit (seatH, the sitter's floor), and exclude each other.

  park    (33+35) 公園: the square's paving starts at the path's edge (x -.45) and every tile patch takes its joints from one corner, so the path and the square meet
          in one straight, joint-aligned edge; the way in is one step: the ledge under the hedge runs out to the park's edge and is level with the paving (.05),
          the gap holds a block of paving with kerb sides (no separate kerb strip, no second step); the hedge and the sign posts stand on the ledge.
  sit     (36) 座っている人: seatH(sc) gives every seat its height from the sitter's scale (v1 42 cm, v2 36 cm); the heart-plaza benches (rebuilt to that scale: a thin seat,
          two back slats up to about 80 cm on rear uprights, legs at the ends) and the library's ring bench use it, and the sitter's shins run from the seat to the floor
          under the feet (fy), so feet neither sink nor dangle.
  bath    (36) 足湯: the tub's rim at seat height, the bathers on the rim facing out with their feet on the paving.
  bathwet (36, alternative to bath) 足湯: a stone tub with rim walls round a floor slab and 1.6 cm of water; the bathers sit on the inn-side rim facing the water
          (and the street), lower legs in the water, feet on the tub's floor.
  hdoor   (8) 病院（と自動ドアのある建物）: the blue bar across the automatic door's glass (it crossed the pull handles) goes (v1) / becomes a frosted band on each leaf (v2).
  hsign   (9) 病院: the sign board is deep enough that the facade fins end inside it; the sign stands 4 mm before the board.
  flood   (14) 競技場: the floodlight rack sits further out on a longer bracket, so the mast's top no longer passes through the rack; the glow follows.
  trees   (53) 山: firs and broadleaf crowns on the mountain stand at least .06 inside the open mountain ground (moved in, never dropped): none hangs over a wall.
  lamp    (57) 街灯: a street lamp keeps .25 clear (along the strip) of any flight of steps along a wall onto its strip or the next (moves to the strip's other corner, or is left
          out); the flight's layout along the wall is one helper (flight) used by both.
  flowers (52) 花畑: the near/far switch of a dense field is a 350 ms dissolve, flower by flower, instead of every flower at once.
  onsenwin (73) 温泉: the inn's upper front windows sit on the upper floor's own front (they floated .03 off it, and seen from the side the frame's and the pane's
          backs flickered in one plane); every pane is deeper than its frame, so no face of a frame and its pane share a plane.
  onsenpost (78) 温泉: the inn's front posts (真壁) stand at the bay edges, halfway between window centres, so no post crosses a window frame.

Nothing here draws from the town's random stream, so every town lays out as before.
Writing the main app in place (--src and -o both /home/user/name-town/index.html) is refused.
"""
import argparse, os, sys

VARIANTS = (0, 1, 2)
PARTS = ('park', 'sit', 'bath', 'hdoor', 'hsign', 'flood', 'trees', 'lamp', 'flowers', 'onsenwin', 'onsenpost')
ALL = PARTS + ('bathwet',)
# part -> [(anchor, text for variant 1, text for variant 2)]
EDITS = {'bath': [("B(.34,.06,.14,'#8a857c',-.5,.03,.35);add(new THREE.BoxGeometry(.3,.01,.1),new THREE.MeshStandardMaterial({color:'#8fd6e0',roughness:.1}),-.5,.095,.35,{},false);",
           "const FB=seatH(.8);B(.34,FB,.14,'#8a857c',-.5,.03,.35);/* the water keeps to the back of the top, leaving a 5 cm ledge in front for the bathers' seat */add(new "
           "THREE.BoxGeometry(.3,.01,.07),new THREE.MeshStandardMaterial({color:'#8fd6e0',roughness:.1}),-.5,.035+FB,.365,{},false);",
           "const FB=seatH(.8);B(.34,FB,.14,'#8a857c',-.5,.03,.35);/* the water keeps to the back of the top, leaving a 5 cm ledge in front for the bathers' seat */add(new "
           "THREE.BoxGeometry(.3,.01,.07),new THREE.MeshStandardMaterial({color:'#8fd6e0',roughness:.1}),-.5,.035+FB,.365,{},false);"),
          ('bathers sitting on the rim with their feet in */', 'bathers sitting on its rim, feet on the paving */', 'bathers sitting on its rim, feet on the paving */'),
          ("[-1,1].forEach(e=>sitter(-.5+e*.08,.09,.3,e<0?'#2b4a7a':'#c0504d',.8,Math.PI));",
           "[-1,1].forEach(e=>sitter(-.5+e*.08,.03+FB,.3,e<0?'#2b4a7a':'#c0504d',.8,Math.PI,.03));",
           "[-1,1].forEach(e=>sitter(-.5+e*.08,.03+FB,.3,e<0?'#2b4a7a':'#c0504d',.8,Math.PI,.03));")],
 'bathwet': [("B(.34,.06,.14,'#8a857c',-.5,.03,.35);add(new THREE.BoxGeometry(.3,.01,.1),new THREE.MeshStandardMaterial({color:'#8fd6e0',roughness:.1}),-.5,.095,.35,{},false);",
              "const FB=seatH(.8),FL=.034,RT=FL+FB,wm=new THREE.MeshStandardMaterial({color:'#8fd6e0',roughness:.1});/* the footbath: a stone tub, its rim walls .02 thick round a floor slab (top "
              "FL), the rim's top a seat's height (FB) above that floor;\n"
              '          warm water 1.4 cm deep, its bottom 2 mm over the floor slab (under the soles) and its sides 1 mm clear of the walls '
              "*/B(.3,FL-.03,.1,'#8a857c',-.5,.03,.35);[-1,1].forEach(e=>{B(.34,RT-.03,.02,'#8a857c',-.5,.03,.35+e*.06);B(.02,RT-.03,.1,'#8a857c',-.5+e*.16,.03,.35)});\n"
              '        add(new THREE.BoxGeometry(.298,.014,.098),wm,-.5,FL+.009,.35,{},false);',
              "const FB=seatH(.8),FL=.034,RT=FL+FB,wm=new THREE.MeshStandardMaterial({color:'#8fd6e0',roughness:.1});/* the footbath: a stone tub, its rim walls .02 thick round a floor slab (top "
              "FL), the rim's top a seat's height (FB) above that floor;\n"
              '          warm water 1.4 cm deep, its bottom 2 mm over the floor slab (under the soles) and its sides 1 mm clear of the walls '
              "*/B(.3,FL-.03,.1,'#8a857c',-.5,.03,.35);[-1,1].forEach(e=>{B(.34,RT-.03,.02,'#8a857c',-.5,.03,.35+e*.06);B(.02,RT-.03,.1,'#8a857c',-.5+e*.16,.03,.35)});\n"
              '        add(new THREE.BoxGeometry(.298,.014,.098),wm,-.5,FL+.009,.35,{},false);'),
             ("[-1,1].forEach(e=>sitter(-.5+e*.08,.09,.3,e<0?'#2b4a7a':'#c0504d',.8,Math.PI));",
              "[-1,1].forEach(e=>sitter(-.5+e*.08,RT,.29,e<0?'#2b4a7a':'#c0504d',.8,0,FL));",
              "[-1,1].forEach(e=>sitter(-.5+e*.08,RT,.29,e<0?'#2b4a7a':'#c0504d',.8,0,FL));")],
 'flood': [('const hd=new THREE.Group();hd.position.set(px+dx*.03,HT,pz+dz*.03);',
            "const hd=new THREE.Group();hd.position.set(px+dx*.07,HT,pz+dz*.07);/* far enough out that the tilted rack's foot clears the mast */",
            "const hd=new THREE.Group();hd.position.set(px+dx*.07,HT,pz+dz*.07);/* far enough out that the tilted rack's foot clears the mast */"),
           ('HM(new THREE.BoxGeometry(.044,.05,.03),dk,0,-.02,-.026);/* bracket onto the mast */',
            'HM(new THREE.BoxGeometry(.044,.05,.059),dk,0,-.02,-.0355);/* bracket onto the mast */',
            'HM(new THREE.BoxGeometry(.044,.05,.059),dk,0,-.02,-.0355);/* bracket onto the mast */'),
           ('sp.position.set(px+dx*.07,HT-.02,pz+dz*.07);g.add(sp)}});', 'sp.position.set(px+dx*.11,HT-.02,pz+dz*.11);g.add(sp)}});', 'sp.position.set(px+dx*.11,HT-.02,pz+dz*.11);g.add(sp)}});')],
 'flowers': [('DGL=`attribute vec2 aF;varying float vT;`,',
              'DGL=`attribute vec2 aF;varying float vT;uniform vec2 uXf;`,XF=`if(uXf.x>.5&&(uXf.x<1.5?aF.y<uXf.y:aF.y>=uXf.y))transformed=vec3(0.);`,/* XF: during the near/far dissolve a flower is '
              'drawn by one of the two only (uXf: 1 near, 2 far; the share switched) */',
              'DGL=`attribute vec2 aF;varying float vT;uniform vec2 uXf;`,XF=`if(uXf.x>.5&&(uXf.x<1.5?aF.y<uXf.y:aF.y>=uXf.y))transformed=vec3(0.);`,/* XF: during the near/far dissolve a flower is '
              'drawn by one of the two only (uXf: 1 near, 2 far; the share switched) */'),
             ('aF.x,0.);}`));', 'aF.x,0.);}`)+XF);', 'aF.x,0.);}`)+XF);'),
             ("m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\n'+DGL)",
              "m.userData.uXf={value:new THREE.Vector2()};m.onBeforeCompile=sh=>{sh.uniforms.uXf=m.userData.uXf;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include "
              "<common>\\n'+DGL)",
              "m.userData.uXf={value:new THREE.Vector2()};m.onBeforeCompile=sh=>{sh.uniforms.uXf=m.userData.uXf;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include "
              "<common>\\n'+DGL)"),
             ("drawn instead of the full flower while the field's box is more than FARD from the eye (with a little give, so it never flickers at the edge) */",
              "drawn instead of the full flower while the field's box is more than FARD from the eye (with a little give, so it never flickers at the edge);\n"
              '         the change is a dissolve over DT ms, flower by flower in the order of their fixed hash (aF.y), each drawn near or far, never both and never neither */',
              "drawn instead of the full flower while the field's box is more than FARD from the eye (with a little give, so it never flickers at the edge);\n"
              '         the change is a dissolve over DT ms, flower by flower in the order of their fixed hash (aF.y), each drawn near or far, never both and never neither */'),
             ('fade.push(()=>{const '
              'd=wb.copy(bx).applyMatrix4(ims[0].matrixWorld).distanceToPoint(camera.position),f=on?d>FARD-.5:d>FARD+.5;if(f===on)return;on=f;ims.forEach((im,i)=>{im.visible=!on;far[i].visible=on})})}',
              'const DT=350,xm=(m,k)=>{const c=m.clone(),u={value:new '
              'THREE.Vector2(k,0)};c.onBeforeCompile=sh=>{m.onBeforeCompile(sh);sh.uniforms.uXf=u};c.customProgramCacheKey=m.customProgramCacheKey;c.userData.uXf=u;return c},\n'
              '          nm=e.parts.map(pt=>xm(pt.m,1)),fm=e.parts.map(pt=>xm(pt.m,2));let p=0,tl=performance.now();\n'
              '        fade.push(()=>{const '
              'd=wb.copy(bx).applyMatrix4(ims[0].matrixWorld).distanceToPoint(camera.position),now=performance.now(),dt=Math.min(100,now-tl);tl=now;on=on?d>FARD-.5:d>FARD+.5;\n'
              '          const q=Math.max(0,Math.min(1,p+(on?dt:-dt)/DT));if(q===p)return;p=q;const mid=p>0&&p<1;\n'
              '          '
              'ims.forEach((im,i)=>{im.visible=p<1;far[i].visible=p>0;im.material=mid?nm[i]:e.parts[i].m;far[i].material=mid?fm[i]:e.parts[i].m;nm[i].userData.uXf.value.y=fm[i].userData.uXf.value.y=p})})}',
              'const DT=350,xm=(m,k)=>{const c=m.clone(),u={value:new '
              'THREE.Vector2(k,0)};c.onBeforeCompile=sh=>{m.onBeforeCompile(sh);sh.uniforms.uXf=u};c.customProgramCacheKey=m.customProgramCacheKey;c.userData.uXf=u;return c},\n'
              '          nm=e.parts.map(pt=>xm(pt.m,1)),fm=e.parts.map(pt=>xm(pt.m,2));let p=0,tl=performance.now();\n'
              '        fade.push(()=>{const '
              'd=wb.copy(bx).applyMatrix4(ims[0].matrixWorld).distanceToPoint(camera.position),now=performance.now(),dt=Math.min(100,now-tl);tl=now;on=on?d>FARD-.5:d>FARD+.5;\n'
              '          const q=Math.max(0,Math.min(1,p+(on?dt:-dt)/DT));if(q===p)return;p=q;const mid=p>0&&p<1;\n'
              '          '
              'ims.forEach((im,i)=>{im.visible=p<1;far[i].visible=p>0;im.material=mid?nm[i]:e.parts[i].m;far[i].material=mid?fm[i]:e.parts[i].m;nm[i].userData.uXf.value.y=fm[i].userData.uXf.value.y=p})})}')],
 'hdoor': [("B(w*.5,.006,.012,'#2f7bd0',px,py+h*.52,pz+.017,{},false);",
            '',
            '/* a frosted safety band across each leaf at eye height, clear of the pull handles '
            "*/[-1,1].forEach(e=>B(w/2-.042,.012,.002,'#eef3f6',px+e*(w/4+.009),py+h*.45,pz+.016,{roughness:.6},false));")],
 'hsign': [("const sg=sign('病院','#2a9d84','#ffffff',.34,.085);sg.position.set(oc,OH-.03,of+.03);B(.38,.11,.02,'#ffffff',oc,OH-.085,of+.012,{},false);",
            '/* the sign board stands proud of the fins (their fronts end inside it), the sign 4 mm before the board */const '
            "sg=sign('病院','#2a9d84','#ffffff',.34,.085);sg.position.set(oc,OH-.03,of+.04);B(.38,.104,.034,'#ffffff',oc,OH-.085,of+.019,{},false);",
            '/* the sign board stands proud of the fins (their fronts end inside it), the sign 4 mm before the board */const '
            "sg=sign('病院','#2a9d84','#ffffff',.34,.085);sg.position.set(oc,OH-.03,of+.04);B(.38,.104,.034,'#ffffff',oc,OH-.085,of+.019,{},false);")],
 'lamp': [(',ox=x0+a*(.575-NB),oz=z0+b*(.575-NB),cx=SR.c[0],cz=SR.c[1];\n'
           '            /* a tunnel mouth at one end of this stretch of wall: the flight keeps to the other half */const '
           'ps=tx?(tunAt(n,1,0)?1:tunAt(n,-1,0)?-1:0):(tunAt(n,0,1)?1:tunAt(n,0,-1)?-1:0);\n'
           "            /* under a house door (dS: the door's place along the wall, DW: half its width) the flight climbs toward the door from the side away from it and its top step ends at the "
           "door's near edge,\n"
           '               so the landing it steps onto lies right in front of the door and runs on along the wall past it to the railed end. With a tunnel mouth at the end of the wall on that side, '
           'the flight climbs back\n'
           '               from beyond the door instead (shorter and steeper; when there is room), its landing reaching back past the door. Elsewhere (apartments) the flight climbs away from a '
           'tunnel mouth.\n'
           "               uTop: where the top step ends, uF: the landing's far end (both along the wall); under a door the flight is shorter, leaving room at its foot to walk up to the first step "
           '*/\n'
           "            const dS=SR.mid&&c.o?.k==='b'?(b?b*c.o.a:-a*c.o.b)*.48:0,dsg=Math.sign(dS),dm=Math.abs(dS),DW=.115,far=!!dS&&ps===-dsg&&.47-(dm+DW)>=.18,\n"
           '              '
           'sg=SR.mid?(dS?(far?-dsg:dsg):(ps||1)):(Math.sign(tx?cx-x0:cz-z0)||1),uTop=SR.mid?(dS?dsg*(far?dm+DW:dm-DW):-.06*sg):.41*sg,Lr=SR.mid?(far?.47-(dm+DW):.3):.38,uF=far?dsg*(dm-DW-.04):.467*sg,st=Lr/ns;if(!SR.mid&&ps&&ps===sg)return;',
           ',ox=x0+a*(.575-NB),oz=z0+b*(.575-NB),{sg,uTop,Lr,uF,far,skip}=flight(c,a,b,SR),st=Lr/ns;if(skip)return;',
           ',ox=x0+a*(.575-NB),oz=z0+b*(.575-NB),{sg,uTop,Lr,uF,far,skip}=flight(c,a,b,SR),st=Lr/ns;if(skip)return;'),
          ("    const stairAt=(c,a,b)=>{const e=STAIRS.get(c);return e&&typeof e==='object'&&e.a===a&&e.b===b?e:null};",
           "    const stairAt=(c,a,b)=>{const e=STAIRS.get(c);return e&&typeof e==='object'&&e.a===a&&e.b===b?e:null};\n"
           "    /* the flight of steps along house or terrace c's wall on side (a,b), down to the street n: sg the way it climbs along the wall, uTop where its top step ends, Lr its run,\n"
           "       uF the landing's far end (all along the wall, from c's middle); far: it climbs back from beyond the door (its landing then ends at uF); skip: no flight here */\n"
           '    const flight=(c,a,b,SR)=>{const n=C[c.i+a]?.[c.j+b],tx=b?1:0,x0=WX(c.i)+.5,z0=WX(c.j)+.5,cx=SR.c[0],cz=SR.c[1];\n'
           '      /* a tunnel mouth at one end of this stretch of wall: the flight keeps to the other half */const ps=tx?(tunAt(n,1,0)?1:tunAt(n,-1,0)?-1:0):(tunAt(n,0,1)?1:tunAt(n,0,-1)?-1:0);\n'
           "      /* under a house door (dS: the door's place along the wall, DW: half its width) the flight climbs toward the door from the side away from it and its top step ends at the door's "
           'near edge,\n'
           '         so the landing it steps onto lies right in front of the door and runs on along the wall past it to the railed end. With a tunnel mouth at the end of the wall on that side, the '
           'flight climbs back\n'
           '         from beyond the door instead (shorter and steeper; when there is room), its landing reaching back past the door. Elsewhere (apartments) the flight climbs away from a tunnel '
           'mouth.\n'
           "         uTop: where the top step ends, uF: the landing's far end (both along the wall); under a door the flight is shorter, leaving room at its foot to walk up to the first step */\n"
           "      const dS=SR.mid&&c.o?.k==='b'?(b?b*c.o.a:-a*c.o.b)*.48:0,dsg=Math.sign(dS),dm=Math.abs(dS),DW=.115,far=!!dS&&ps===-dsg&&.47-(dm+DW)>=.18,\n"
           '        '
           'sg=SR.mid?(dS?(far?-dsg:dsg):(ps||1)):(Math.sign(tx?cx-x0:cz-z0)||1),uTop=SR.mid?(dS?dsg*(far?dm+DW:dm-DW):-.06*sg):.41*sg,Lr=SR.mid?(far?.47-(dm+DW):.3):.38,uF=far?dsg*(dm-DW-.04):.467*sg;return '
           '{sg,uTop,Lr,uF,far,skip:!SR.mid&&!!ps&&ps===sg}};\n'
           "    /* a street lamp keeps .25 clear (along the walking strip) of every flight of steps that runs along a wall onto its strip or the next one (a house door's, or a landmark's\n"
           "       up to its gate): it moves to the strip's other corner if it must, or is left out (du: how far it moves along the strip; null: no lamp) */\n"
           "    const lampDu=c=>{if(c.t!=='road'||(c.dir!=='i'&&c.dir!=='j'))return 0;const al=c.dir==='i',a=al?0:1,b=al?1:0,R=[];\n"
           "      /* the flights onto this strip and the strips before and after it along the street (k), as stretches along the strip from this cell's middle */\n"
           '      for(let k=-1;k<=1;k++){const '
           "r=C[c.i+b*k]?.[c.j+a*k],h=C[c.i+b*k-a]?.[c.j+a*k-b],SR=h&&stairAt(h,a,b);if(!r||r.t!=='road'||!SR||isW(h)||topY(h)-topY(r)<.05||tunAt(r,-a,-b))continue;\n"
           '        const F=flight(h,a,b,SR),e0=F.uTop-F.sg*F.Lr;if(!F.skip)R.push([Math.min(F.uTop,e0)+k,Math.max(F.uTop,e0)+k])}\n'
           '      if(!R.length)return 0;const up=q=>q&&!isW(q)&&topY(q)>topY(c)+.05?.07:0,u0=-.4+up(C[c.i-b]?.[c.j-a]),u1=.4-up(C[c.i+b]?.[c.j+a]),\n'
           '        ok=u=>R.every(([lo,hi])=>Math.max(lo-u,u-hi)>=.25),x0=WX(c.i)+.5,z0=WX(c.j)+.5;return ok(u0)?0:ok(u1)&&!lgBlock(x0+(al?u1:-.4),z0+(al?-.4:u1))?u1-u0:null};',
           "    const stairAt=(c,a,b)=>{const e=STAIRS.get(c);return e&&typeof e==='object'&&e.a===a&&e.b===b?e:null};\n"
           "    /* the flight of steps along house or terrace c's wall on side (a,b), down to the street n: sg the way it climbs along the wall, uTop where its top step ends, Lr its run,\n"
           "       uF the landing's far end (all along the wall, from c's middle); far: it climbs back from beyond the door (its landing then ends at uF); skip: no flight here */\n"
           '    const flight=(c,a,b,SR)=>{const n=C[c.i+a]?.[c.j+b],tx=b?1:0,x0=WX(c.i)+.5,z0=WX(c.j)+.5,cx=SR.c[0],cz=SR.c[1];\n'
           '      /* a tunnel mouth at one end of this stretch of wall: the flight keeps to the other half */const ps=tx?(tunAt(n,1,0)?1:tunAt(n,-1,0)?-1:0):(tunAt(n,0,1)?1:tunAt(n,0,-1)?-1:0);\n'
           "      /* under a house door (dS: the door's place along the wall, DW: half its width) the flight climbs toward the door from the side away from it and its top step ends at the door's "
           'near edge,\n'
           '         so the landing it steps onto lies right in front of the door and runs on along the wall past it to the railed end. With a tunnel mouth at the end of the wall on that side, the '
           'flight climbs back\n'
           '         from beyond the door instead (shorter and steeper; when there is room), its landing reaching back past the door. Elsewhere (apartments) the flight climbs away from a tunnel '
           'mouth.\n'
           "         uTop: where the top step ends, uF: the landing's far end (both along the wall); under a door the flight is shorter, leaving room at its foot to walk up to the first step */\n"
           "      const dS=SR.mid&&c.o?.k==='b'?(b?b*c.o.a:-a*c.o.b)*.48:0,dsg=Math.sign(dS),dm=Math.abs(dS),DW=.115,far=!!dS&&ps===-dsg&&.47-(dm+DW)>=.18,\n"
           '        '
           'sg=SR.mid?(dS?(far?-dsg:dsg):(ps||1)):(Math.sign(tx?cx-x0:cz-z0)||1),uTop=SR.mid?(dS?dsg*(far?dm+DW:dm-DW):-.06*sg):.41*sg,Lr=SR.mid?(far?.47-(dm+DW):.3):.38,uF=far?dsg*(dm-DW-.04):.467*sg;return '
           '{sg,uTop,Lr,uF,far,skip:!SR.mid&&!!ps&&ps===sg}};\n'
           "    /* a street lamp keeps .25 clear (along the walking strip) of every flight of steps that runs along a wall onto its strip or the next one (a house door's, or a landmark's\n"
           "       up to its gate): it moves to the strip's other corner if it must, or is left out (du: how far it moves along the strip; null: no lamp) */\n"
           "    const lampDu=c=>{if(c.t!=='road'||(c.dir!=='i'&&c.dir!=='j'))return 0;const al=c.dir==='i',a=al?0:1,b=al?1:0,R=[];\n"
           "      /* the flights onto this strip and the strips before and after it along the street (k), as stretches along the strip from this cell's middle */\n"
           '      for(let k=-1;k<=1;k++){const '
           "r=C[c.i+b*k]?.[c.j+a*k],h=C[c.i+b*k-a]?.[c.j+a*k-b],SR=h&&stairAt(h,a,b);if(!r||r.t!=='road'||!SR||isW(h)||topY(h)-topY(r)<.05||tunAt(r,-a,-b))continue;\n"
           '        const F=flight(h,a,b,SR),e0=F.uTop-F.sg*F.Lr;if(!F.skip)R.push([Math.min(F.uTop,e0)+k,Math.max(F.uTop,e0)+k])}\n'
           '      if(!R.length)return 0;const up=q=>q&&!isW(q)&&topY(q)>topY(c)+.05?.07:0,u0=-.4+up(C[c.i-b]?.[c.j-a]),u1=.4-up(C[c.i+b]?.[c.j+a]),\n'
           '        ok=u=>R.every(([lo,hi])=>Math.max(lo-u,u-hi)>=.25),x0=WX(c.i)+.5,z0=WX(c.j)+.5;return ok(u0)?0:ok(u1)&&!lgBlock(x0+(al?u1:-.4),z0+(al?-.4:u1))?u1-u0:null};'),
          ('(al?e.a===0&&e.b===1:e.a===1&&e.b===0))};', '(al?e.a===0&&e.b===1:e.a===1&&e.b===0))||lampDu(c)===null};', '(al?e.a===0&&e.b===1:e.a===1&&e.b===0))||lampDu(c)===null};'),
          ("/* a street lamp stays on the walking strip; where a landmark's flight of steps lands on that strip the lamp is left out */",
           "/* a street lamp stays on the walking strip; where a landmark's flight of steps lands on that strip the lamp is left out, and one standing close to the end of a flight along a wall is "
           'moved along the strip or left out (lampDu) */',
           "/* a street lamp stays on the walking strip; where a landmark's flight of steps lands on that strip the lamp is left out, and one standing close to the end of a flight along a wall is "
           'moved along the strip or left out (lampDu) */'),
          ("lx=x0-.4+(hi(C[c.i-1]?.[c.j])&&c.dir!=='j'?.07:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])&&c.dir!=='i'?.07:0)",
           "du=lampDu(c),lx=x0-.4+(hi(C[c.i-1]?.[c.j])&&c.dir!=='j'?.07:0)+(c.dir==='i'?du:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])&&c.dir!=='i'?.07:0)+(c.dir==='j'?du:0)",
           "du=lampDu(c),lx=x0-.4+(hi(C[c.i-1]?.[c.j])&&c.dir!=='j'?.07:0)+(c.dir==='i'?du:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])&&c.dir!=='i'?.07:0)+(c.dir==='j'?du:0)"),
          ('lx=x0-.4+(hi(C[c.i-1]?.[c.j])?.07:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])?.07:0);',
           "du=lampDu(c),lx=x0-.4+(hi(C[c.i-1]?.[c.j])?.07:0)+(c.dir==='i'?du:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])?.07:0)+(c.dir==='j'?du:0);",
           "du=lampDu(c),lx=x0-.4+(hi(C[c.i-1]?.[c.j])?.07:0)+(c.dir==='i'?du:0),lz=z0-.4+(hi(C[c.i]?.[c.j-1])?.07:0)+(c.dir==='j'?du:0);")],
 'onsenpost': [('for(let q=-3;q<=3;q++)if(q)CY(.012,.012,.28,6,wd,q*.19,.03,-.195);',
                '/* 真壁: the posts stand at the bay edges, halfway between the window centres (x .24 apart), so every window sits wholly in its bay, .028 clear of the posts either side;\n'
                '           the middle bay holds the noren door */for(let q=-3;q<=3;q++)if(q)CY(.012,.012,.28,6,wd,Math.sign(q)*(.24*Math.abs(q)-.12),.03,-.195);',
                '/* 真壁: the posts stand at the bay edges, halfway between the window centres (x .24 apart), so every window sits wholly in its bay, .028 clear of the posts either side;\n'
                '           the middle bay holds the noren door */for(let q=-3;q<=3;q++)if(q)CY(.012,.012,.28,6,wd,Math.sign(q)*(.24*Math.abs(q)-.12),.03,-.195);')],
 'onsenwin': [("add(new THREE.BoxGeometry(.16,.12,.006),wd,q*.24,.12+f*.33,-.197,{},false);add(new THREE.BoxGeometry(.14,.1,.01),lit?winLit:'#e8dcc4',q*.24,.12+f*.33,-.195,lit?emis:{},false)}",
               "/* on the upper floor's own front (it stands .03 back): no frame floats off its wall; each pane is deeper than its frame, 4 mm proud of it and its back 2 mm into the wall, so no face "
               'of the two shares a plane */\n'
               '          const zf=f?-.227:-.197;add(new THREE.BoxGeometry(.16,.12,.006),wd,q*.24,.12+f*.33,zf,{},false);add(new '
               "THREE.BoxGeometry(.14,.1,.012),lit?winLit:'#e8dcc4',q*.24,.12+f*.33,zf+.001,lit?emis:{},false)}",
               "/* on the upper floor's own front (it stands .03 back): no frame floats off its wall; each pane is deeper than its frame, 4 mm proud of it and its back 2 mm into the wall, so no face "
               'of the two shares a plane */\n'
               '          const zf=f?-.227:-.197;add(new THREE.BoxGeometry(.16,.12,.006),wd,q*.24,.12+f*.33,zf,{},false);add(new '
               "THREE.BoxGeometry(.14,.1,.012),lit?winLit:'#e8dcc4',q*.24,.12+f*.33,zf+.001,lit?emis:{},false)}"),
              ("add(new THREE.BoxGeometry(.14,.1,.01),lit?winLit:'#e8dcc4',q*.24,y,zb,lit?emis:{},false)}",
               "add(new THREE.BoxGeometry(.14,.1,.014),lit?winLit:'#e8dcc4',q*.24,y,zb+.002,lit?emis:{},false)}/* the pane 3 mm beyond its frame both outside and inside the wall */",
               "add(new THREE.BoxGeometry(.14,.1,.014),lit?winLit:'#e8dcc4',q*.24,y,zb+.002,lit?emis:{},false)}/* the pane 3 mm beyond its frame both outside and inside the wall */"),
              ("add(new THREE.BoxGeometry(.01,.1,.14),lit?winLit:'#e8dcc4',e*xs,y,-.45,lit?emis:{},false)",
               "add(new THREE.BoxGeometry(.014,.1,.14),lit?winLit:'#e8dcc4',e*(xs-.002),y,-.45,lit?emis:{},false)",
               "add(new THREE.BoxGeometry(.014,.1,.14),lit?winLit:'#e8dcc4',e*(xs-.002),y,-.45,lit?emis:{},false)")],
 'park': [('B(1.94,.03,1.94,PC.kerb,0,0,0,{},false);B(1.62,.012,1.62,PC.lawn,0,.03,0,{},false);\n        /* tiled paving: planes just above the lawn and the sand */',
           'B(1.94,.03,1.94,PC.kerb,0,0,0,{},false);B(1.584,.009,1.584,PC.lawn,0,.033,0,{},false);\n'
           '        /* tiled paving: planes just above the lawn and the sand, every patch with its joints laid from one corner (x -.45, z .97), so the path and the square line up joint for joint\n'
           "           and share one straight edge; the way in through the hedge's gap a block of the same paving with white kerb sides, level with the ledge: one step up from the street */",
           'B(1.94,.03,1.94,PC.kerb,0,0,0,{},false);B(1.584,.009,1.584,PC.lawn,0,.033,0,{},false);\n'
           '        /* tiled paving: planes just above the lawn and the sand, every patch with its joints laid from one corner (x -.45, z .97), so the path and the square line up joint for joint\n'
           "           and share one straight edge; the way in through the hedge's gap a block of the same paving with white kerb sides, level with the ledge: one step up from the street */"),
          ("const tiles=(x0,x1,z0,z1)=>{const w=x1-x0,d=z1-z0,c=document.createElement('canvas');c.width=128;c.height=128;const "
           "t=c.getContext('2d');t.fillStyle=PC.tile;t.fillRect(0,0,128,128);t.strokeStyle=PC.tileLn;t.lineWidth=2;for(let "
           'q=0;q<=4;q++){t.beginPath();t.moveTo(q*32,0);t.lineTo(q*32,128);t.stroke();t.beginPath();t.moveTo(0,q*32);t.lineTo(128,q*32);t.stroke()}\n'
           '          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(w/.24,d/.24);const m=new THREE.Mesh(new '
           'THREE.PlaneGeometry(w,d).rotateX(-Math.PI/2),new '
           "THREE.MeshStandardMaterial({map:tx,roughness:.95,color:winter?'#f4f6f8':'#ffffff'}));m.position.set((x0+x1)/2,GP,(z0+z1)/2);m.receiveShadow=true;g.add(m)};\n"
           '        tiles(-.45,.09,.33,.93);B(.54,.018,.14,PC.kerb,-.18,.028,.86,{},false);tiles(-.42,.42,-.1,.33);',
           "const tm=(()=>{const c=document.createElement('canvas');c.width=128;c.height=128;const "
           "t=c.getContext('2d');t.fillStyle=PC.tile;t.fillRect(0,0,128,128);t.strokeStyle=PC.tileLn;t.lineWidth=2;for(let "
           'q=0;q<=4;q++){t.beginPath();t.moveTo(q*32,0);t.lineTo(q*32,128);t.stroke();t.beginPath();t.moveTo(0,q*32);t.lineTo(128,q*32);t.stroke()}\n'
           '          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;return new '
           "THREE.MeshStandardMaterial({map:tx,roughness:.95,color:winter?'#f4f6f8':'#ffffff'})})(),\n"
           '          tiles=(x0,x1,z0,z1,y0)=>{const cx=(x0+x1)/2,cz=(z0+z1)/2,bx=y0!==undefined,geo=bx?new THREE.BoxGeometry(x1-x0,GP-y0,z1-z0).translate(0,(y0-GP)/2,0):new '
           'THREE.PlaneGeometry(x1-x0,z1-z0).rotateX(-Math.PI/2),p=geo.attributes.position,uv=geo.attributes.uv;\n'
           '            for(let i=0;i<p.count;i++)uv.setXY(i,(cx+p.getX(i)+.45)/.24,(.97-cz-p.getZ(i))/.24);const km=mat(PC.kerb),m=new '
           'THREE.Mesh(geo,bx?[km,km,tm,km,km,km]:tm);m.position.set(cx,GP,cz);m.receiveShadow=true;g.add(m)};\n'
           '        tiles(-.45,.09,.33,.79);tiles(-.45,.09,.79,.97,.03);tiles(-.45,.45,-.1,.33);',
           "const tm=(()=>{const c=document.createElement('canvas');c.width=128;c.height=128;const "
           "t=c.getContext('2d');t.fillStyle=PC.tile;t.fillRect(0,0,128,128);t.strokeStyle=PC.tileLn;t.lineWidth=2;for(let "
           'q=0;q<=4;q++){t.beginPath();t.moveTo(q*32,0);t.lineTo(q*32,128);t.stroke();t.beginPath();t.moveTo(0,q*32);t.lineTo(128,q*32);t.stroke()}\n'
           '          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;return new '
           "THREE.MeshStandardMaterial({map:tx,roughness:.95,color:winter?'#f4f6f8':'#ffffff'})})(),\n"
           '          tiles=(x0,x1,z0,z1,y0)=>{const cx=(x0+x1)/2,cz=(z0+z1)/2,bx=y0!==undefined,geo=bx?new THREE.BoxGeometry(x1-x0,GP-y0,z1-z0).translate(0,(y0-GP)/2,0):new '
           'THREE.PlaneGeometry(x1-x0,z1-z0).rotateX(-Math.PI/2),p=geo.attributes.position,uv=geo.attributes.uv;\n'
           '            for(let i=0;i<p.count;i++)uv.setXY(i,(cx+p.getX(i)+.45)/.24,(.97-cz-p.getZ(i))/.24);const km=mat(PC.kerb),m=new '
           'THREE.Mesh(geo,bx?[km,km,tm,km,km,km]:tm);m.position.set(cx,GP,cz);m.receiveShadow=true;g.add(m)};\n'
           '        tiles(-.45,.09,.33,.79);tiles(-.45,.09,.79,.97,.03);tiles(-.45,.45,-.1,.33);'),
          ('const sandA=(x0,x1,z0,z1)=>B(x1-x0,.016,z1-z0,PC.sand,(x0+x1)/2,GS-.016,(z0+z1)/2,{},false);',
           "const sandA=(x0,x1,z0,z1)=>B(x1-x0,.01,z1-z0,PC.sand,(x0+x1)/2,GS-.01,(z0+z1)/2,{},false);/* its foot inside the lawn, 3 mm above the lawn's foot (which is 3 mm above the kerb's top): no "
           'face on another */',
           "const sandA=(x0,x1,z0,z1)=>B(x1-x0,.01,z1-z0,PC.sand,(x0+x1)/2,GS-.01,(z0+z1)/2,{},false);/* its foot inside the lawn, 3 mm above the lawn's foot (which is 3 mm above the kerb's top): no "
           'face on another */'),
          ('/* a raised white ledge under the hedge (four strips, the front one split at the gap) */\n'
           '          const ledge=(x0,x1,z0,z1)=>B(x1-x0,.034,z1-z0,PC.kerb,(x0+x1)/2,.028,(z0+z1)/2,{},false);\n'
           '          ledge(-.93,.93,-.93,-.79);ledge(-.93,-.79,-.79,.79);ledge(.79,.93,-.79,.79);ledge(-.93,-.45,.79,.93);ledge(.09,.93,.79,.93);',
           "/* a raised white ledge under the hedge (four strips, the front one split at the gap), out to the park's edge and level with the paving */\n"
           '          const ledge=(x0,x1,z0,z1)=>B(x1-x0,GP-.03,z1-z0,PC.kerb,(x0+x1)/2,.03,(z0+z1)/2,{},false);\n'
           '          ledge(-.97,.97,-.97,-.79);ledge(-.97,-.79,-.79,.79);ledge(.79,.97,-.79,.79);ledge(-.97,-.45,.79,.97);ledge(.09,.97,.79,.97);',
           "/* a raised white ledge under the hedge (four strips, the front one split at the gap), out to the park's edge and level with the paving */\n"
           '          const ledge=(x0,x1,z0,z1)=>B(x1-x0,GP-.03,z1-z0,PC.kerb,(x0+x1)/2,.03,(z0+z1)/2,{},false);\n'
           '          ledge(-.97,.97,-.97,-.79);ledge(-.97,-.79,-.79,.79);ledge(.79,.97,-.79,.79);ledge(-.97,-.45,.79,.97);ledge(.09,.97,.79,.97);'),
          ('const HP=.09,HW=.088,HT=.068,y0=.062,', 'const HP=.09,HW=.088,HT=.068,y0=GP,', 'const HP=.09,HW=.088,HT=.068,y0=GP,'),
          ('[-1,1].forEach(e=>B(.024,.21,.024,PC.signP,bx+e*.135,.03,bz,{},false));',
           '[-1,1].forEach(e=>B(.024,.24-GP,.024,PC.signP,bx+e*.135,GP,bz,{},false));',
           '[-1,1].forEach(e=>B(.024,.24-GP,.024,PC.signP,bx+e*.135,GP,bz,{},false));')],
 'sit': [('/* a person sitting: hips on the seat (seat top at py), thighs forward, shins down to the ground, facing +z before ry */\n'
          "      const sitter=(px,py,pz,col,sc=1,ry=0)=>{const p=new THREE.Group();p.userData.person=1;p.userData.sit=1;p.position.set(px,py,pz);p.rotation.y=ry;const lg=mat(mix(col,'#2b2e36',.55));",
          '/* a person sitting: hips on the seat (seat top at py), thighs forward, shins down to the floor under the feet (fy), facing +z before ry.\n'
          "         seatH(sc): the height of a seat for a sitter of scale sc (a 42 cm bench seat for a 170 cm person), so every seated person's shins are a person's length, feet on the floor */\n"
          '      const seatH=sc=>.05*sc,sitter=(px,py,pz,col,sc=1,ry=0,fy=0)=>{const p=new THREE.Group();p.userData.person=1;p.userData.sit=1;p.position.set(px,py,pz);p.rotation.y=ry;const '
          "lg=mat(mix(col,'#2b2e36',.55)),L=py-fy+.012*sc;",
          '/* a person sitting: hips on the seat (seat top at py), thighs forward, shins down to the floor under the feet (fy), facing +z before ry.\n'
          "         seatH(sc): the height of a seat for a sitter of scale sc (a low 36 cm bench seat for a 170 cm person), so every seated person's shins are a person's length, feet on the floor */\n"
          '      const seatH=sc=>.042*sc,sitter=(px,py,pz,col,sc=1,ry=0,fy=0)=>{const p=new THREE.Group();p.userData.person=1;p.userData.sit=1;p.position.set(px,py,pz);p.rotation.y=ry;const '
          "lg=mat(mix(col,'#2b2e36',.55)),L=py-fy+.012*sc;"),
         ('const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,py,6),lg);sh.position.set(e*.014*sc,.012*sc-py/2,.048*sc);',
          'const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,L,6),lg);sh.position.set(e*.014*sc,.012*sc-L/2,.048*sc);',
          'const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,L,6),lg);sh.position.set(e*.014*sc,.012*sc-L/2,.048*sc);'),
         ("const s1=new THREE.Mesh(new THREE.BoxGeometry(.26,.018,.065),mat('#a8733f'));s1.position.y=.085;const s2=new THREE.Mesh(new "
          "THREE.BoxGeometry(.26,.065,.014),mat('#a8733f'));s2.position.set(0,.13,-.034);\n"
          '            [-1,1].forEach(e=>{const l=new THREE.Mesh(new '
          "THREE.BoxGeometry(.018,.076,.055),mat('#5a4a3c'));l.position.set(e*.11,.038,0);b.add(l)});s1.castShadow=s2.castShadow=true;b.add(s1,s2);\n"
          "            (n?[-1,1]:[1]).forEach(e=>{const sc=.85,p=sitter(0,.094+.012*sc,0,e<0?'#d9534f':'#3d78b0',sc,0);b.add(p);p.position.set(e*.055,.094,-.008)})});",
          "/* a park bench sized to its sitters (1 cm ~ .001 here): the seat's top at seatH (about 42 cm), a thin seat .052 deep, two back slats up to about 80 cm on rear uprights, legs at both "
          'ends;\n'
          "               the back slats .003 behind a sitter's back, the uprights 3 mm proud of the slats front, back and top, the legs and uprights meeting under the seat's back edge */\n"
          "            const sc=.85,H=seatH(sc),wd=mat('#a8733f'),lg=mat('#5a4a3c'),pc=(w,h,d,m,x,y,z)=>{const q=new THREE.Mesh(new "
          'THREE.BoxGeometry(w,h,d),m);q.position.set(x,y+h/2,z);q.castShadow=true;b.add(q)};\n'
          '            pc(.26,.006,.052,wd,0,H-.006,-.008);[H+.01,H+.026].forEach(y=>pc(.26,.012,.006,wd,0,y,-.04));\n'
          '            [-1,1].forEach(e=>{pc(.01,H-.006,.052,lg,e*.11,0,-.008);pc(.01,H+.041,.012,lg,e*.11,0,-.04)});\n'
          "            (n?[-1,1]:[1]).forEach(e=>b.add(sitter(e*.055,H,-.008,e<0?'#d9534f':'#3d78b0',sc,0)))});",
          "/* a park bench sized to its sitters (1 cm ~ .001 here): the seat's top at seatH (about 42 cm), a thin seat .052 deep, two back slats up to about 80 cm on rear uprights, legs at both "
          'ends;\n'
          "               the back slats .003 behind a sitter's back, the uprights 3 mm proud of the slats front, back and top, the legs and uprights meeting under the seat's back edge */\n"
          "            const sc=.85,H=seatH(sc),wd=mat('#a8733f'),lg=mat('#5a4a3c'),pc=(w,h,d,m,x,y,z)=>{const q=new THREE.Mesh(new "
          'THREE.BoxGeometry(w,h,d),m);q.position.set(x,y+h/2,z);q.castShadow=true;b.add(q)};\n'
          '            pc(.26,.006,.052,wd,0,H-.006,-.008);[H+.01,H+.026].forEach(y=>pc(.26,.012,.006,wd,0,y,-.04));\n'
          '            [-1,1].forEach(e=>{pc(.01,H-.006,.052,lg,e*.11,0,-.008);pc(.01,H+.041,.012,lg,e*.11,0,-.04)});\n'
          "            (n?[-1,1]:[1]).forEach(e=>b.add(sitter(e*.055,H,-.008,e<0?'#d9534f':'#3d78b0',sc,0)))});"),
         ("add(RG(.136,.2,.047,.092),sb,PX,0,PZ,E(sb,.1));add(RG(.128,.214,.092,.108),'#b07a4c',PX,0,PZ);CY(.134,.134,.034,8,'#4f7f3c',PX,.047,PZ,{},false).rotation.y=Math.PI/8;",
          "const ST=.047+seatH(.8);/* the seat's top: a reader's seat height over the pit's floor "
          "*/add(RG(.136,.2,.047,ST-.016),sb,PX,0,PZ,E(sb,.1));add(RG(.128,.214,ST-.016,ST),'#b07a4c',PX,0,PZ);CY(.134,.134,ST-.074,8,'#4f7f3c',PX,.047,PZ,{},false).rotation.y=Math.PI/8;",
          "const ST=.047+seatH(.8);/* the seat's top: a reader's seat height over the pit's floor "
          "*/add(RG(.136,.2,.047,ST-.016),sb,PX,0,PZ,E(sb,.1));add(RG(.128,.214,ST-.016,ST),'#b07a4c',PX,0,PZ);CY(.134,.134,ST-.074,8,'#4f7f3c',PX,.047,PZ,{},false).rotation.y=Math.PI/8;"),
         ('if(tm){tm.position.set(PX,.079,PZ);g.add(tm)}', 'if(tm){tm.position.set(PX,ST-.029,PZ);g.add(tm)}', 'if(tm){tm.position.set(PX,ST-.029,PZ);g.add(tm)}'),
         ("const sitOn=(px,sy,pz,col,ry=0,sc=.8)=>{const p=sitter(px,sy-.047+.012*sc,pz,col,sc,ry);p.position.y=sy;return p};sitOn(PX+.02,.108,PZ+.171,'#e2683c')}",
          "sitter(PX+.02,ST,PZ+.171,'#e2683c',.8,0,.047)}",
          "sitter(PX+.02,ST,PZ+.171,'#e2683c',.8,0,.047)}")],
 'trees': [('      const conifer=(x,z,h,r,col,q,tip)=>{if(relief(x,z,r)>.15)return;const y=footY(x,z,r)-.012,ph=q()*6.28;\n'
            '        if(h>.42){solid(col,[ring(x,y,z,r,6,ph),ring(x,y+h*.42,z,r*.42,6,ph+.5)],null,x,z);solid(col,[ring(x,y+h*.36,z,r*.78,6,ph+.5)],[x,y+h,z],x,z,tip)}\n'
            '        else solid(col,[ring(x,y,z,r,6,ph)],[x,y+h,z],x,z,tip)};',
            "      /* every tree stands wholly inside the open mountain ground, at least .06 clear of any edge where it meets something else (a retaining wall's cope, a kept block, the town):\n"
            '         moved in from that edge, never cut, so nothing hangs over the wall */\n'
            '      const keep=(x,z,R)=>{const D=R+.06,i=Math.floor(x+N/2),j=Math.floor(z+N/2),o=(a,b)=>{const n=C[i+a]?.[j+b];return !(n&&MSET.has(n))};let fx=x+N/2-i,fz=z+N/2-j;\n'
            '        if(o(-1,0))fx=Math.max(fx,D);if(o(1,0))fx=Math.min(fx,1-D);if(o(0,-1))fz=Math.max(fz,D);if(o(0,1))fz=Math.min(fz,1-D);\n'
            '        [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{if(!o(a,b))return;const '
            'cx=a<0?0:1,cz=b<0?0:1,d=Math.hypot(fx-cx,fz-cz);if(d<D&&d>1e-6){fx=cx+(fx-cx)*D/d;fz=cz+(fz-cz)*D/d}});return [WX(i)+fx,WX(j)+fz]};\n'
            "      /* a tree's foot follows the slope: its lowest ring is cut into 16 along each side and every point of it stands on the ground there (1 mm in), so nothing of it is buried on the\n"
            '         uphill side nor floats on the downhill one (the ring above it is cut the same way, in a straight line, so the faces keep their look); a ring higher up keeps at least .01\n'
            '         over the highest ground under it (hiG) */\n'
            '      const sub=(R,g)=>R.flatMap((p,k)=>{const q=R[(k+1)%R.length];return Array.from({length:16},(_,i)=>i/16).map(t=>{const x=p[0]+(q[0]-p[0])*t,z=p[2]+(q[2]-p[2])*t;return '
            '[x,g?surfY(x,z)-.001:p[1]+(q[1]-p[1])*t,z]})}),hiG=(x,z,r)=>{let m=surfY(x,z);for(let k=0;k<12;k++){const a=k*Math.PI/6;m=Math.max(m,surfY(x+Math.cos(a)*r,z+Math.sin(a)*r))}return m},\n'
            '        up=(x,z,r,y)=>Math.max(y,hiG(x,z,r)+.01);\n'
            '      const conifer=(x,z,h,r,col,q,tip)=>{[x,z]=keep(x,z,r);if(relief(x,z,r)>.15)return;const y=surfY(x,z),ph=q()*6.28;\n'
            '        '
            'if(h>.42){solid(col,[sub(ring(x,y,z,r,6,ph),1),sub(ring(x,up(x,z,r*.42,y+h*.42),z,r*.42,6,ph+.5))],null,x,z);solid(col,[ring(x,up(x,z,r*.78,y+h*.36),z,r*.78,6,ph+.5)],[x,y+h,z],x,z,tip)}\n'
            '        else solid(col,[sub(ring(x,y,z,r,6,ph),1)],[x,y+h,z],x,z,tip)};',
            "      /* every tree stands wholly inside the open mountain ground, at least .06 clear of any edge where it meets something else (a retaining wall's cope, a kept block, the town):\n"
            '         moved in from that edge, never cut, so nothing hangs over the wall */\n'
            '      const keep=(x,z,R)=>{const D=R+.06,i=Math.floor(x+N/2),j=Math.floor(z+N/2),o=(a,b)=>{const n=C[i+a]?.[j+b];return !(n&&MSET.has(n))};let fx=x+N/2-i,fz=z+N/2-j;\n'
            '        if(o(-1,0))fx=Math.max(fx,D);if(o(1,0))fx=Math.min(fx,1-D);if(o(0,-1))fz=Math.max(fz,D);if(o(0,1))fz=Math.min(fz,1-D);\n'
            '        [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>{if(!o(a,b))return;const '
            'cx=a<0?0:1,cz=b<0?0:1,d=Math.hypot(fx-cx,fz-cz);if(d<D&&d>1e-6){fx=cx+(fx-cx)*D/d;fz=cz+(fz-cz)*D/d}});return [WX(i)+fx,WX(j)+fz]};\n'
            "      /* a tree's foot follows the slope: its lowest ring is cut into 16 along each side and every point of it stands on the ground there (1 mm in), so nothing of it is buried on the\n"
            '         uphill side nor floats on the downhill one (the ring above it is cut the same way, in a straight line, so the faces keep their look); a ring higher up keeps at least .01\n'
            '         over the highest ground under it (hiG) */\n'
            '      const sub=(R,g)=>R.flatMap((p,k)=>{const q=R[(k+1)%R.length];return Array.from({length:16},(_,i)=>i/16).map(t=>{const x=p[0]+(q[0]-p[0])*t,z=p[2]+(q[2]-p[2])*t;return '
            '[x,g?surfY(x,z)-.001:p[1]+(q[1]-p[1])*t,z]})}),hiG=(x,z,r)=>{let m=surfY(x,z);for(let k=0;k<12;k++){const a=k*Math.PI/6;m=Math.max(m,surfY(x+Math.cos(a)*r,z+Math.sin(a)*r))}return m},\n'
            '        up=(x,z,r,y)=>Math.max(y,hiG(x,z,r)+.01);\n'
            '      const conifer=(x,z,h,r,col,q,tip)=>{[x,z]=keep(x,z,r);if(relief(x,z,r)>.15)return;const y=surfY(x,z),ph=q()*6.28;\n'
            '        '
            'if(h>.42){solid(col,[sub(ring(x,y,z,r,6,ph),1),sub(ring(x,up(x,z,r*.42,y+h*.42),z,r*.42,6,ph+.5))],null,x,z);solid(col,[ring(x,up(x,z,r*.78,y+h*.36),z,r*.78,6,ph+.5)],[x,y+h,z],x,z,tip)}\n'
            '        else solid(col,[sub(ring(x,y,z,r,6,ph),1)],[x,y+h,z],x,z,tip)};'),
           ('const crown=(x,z,h,r,col,q)=>{if(relief(x,z,r*.7)>.15)return;const '
            'y=footY(x,z,r*.7)-.012,ph=q()*6.28;solid(col,[ring(x,y,z,r*.7,5,ph,.2,q),ring(x,y+h*.45,z,r,5,ph+.63,.25,q)],[x+(q()-.5)*r*.3,y+h,z+(q()-.5)*r*.3],x,z)};',
            'const crown=(x,z,h,r,col,q)=>{[x,z]=keep(x,z,r*1.125);if(relief(x,z,r*.7)>.15)return;const '
            'y=surfY(x,z),ph=q()*6.28,yu=up(x,z,r*1.13,y+h*.45);solid(col,[sub(ring(x,y,z,r*.7,5,ph,.2,q),1),sub(ring(x,yu,z,r,5,ph+.63,.25,q))],[x+(q()-.5)*r*.3,Math.max(y+h,yu+.04),z+(q()-.5)*r*.3],x,z)};',
            'const crown=(x,z,h,r,col,q)=>{[x,z]=keep(x,z,r*1.125);if(relief(x,z,r*.7)>.15)return;const '
            'y=surfY(x,z),ph=q()*6.28,yu=up(x,z,r*1.13,y+h*.45);solid(col,[sub(ring(x,y,z,r*.7,5,ph,.2,q),1),sub(ring(x,yu,z,r,5,ph+.63,.25,q))],[x+(q()-.5)*r*.3,Math.max(y+h,yu+.04),z+(q()-.5)*r*.3],x,z)};')]}

MAIN = '/home/user/name-town/index.html'


def edits(variant, parts=PARTS):
    if variant == 0:
        return []
    return [(a, (b1, b2)[variant - 1]) for p in parts for a, b1, b2 in EDITS[p]]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--part', default=','.join(PARTS))
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    parts = [p for p in a.part.split(',') if p]
    bad = [p for p in parts if p not in ALL]
    if bad:
        ap.error('unknown part(s): %s' % ','.join(bad))
    if 'bath' in parts and 'bathwet' in parts:
        ap.error('bath and bathwet exclude each other')
    if ('bath' in parts or 'bathwet' in parts) and 'sit' not in parts:
        ap.error('bath and bathwet need sit')
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for p in (ALL if a.part == ','.join(PARTS) else parts):
            ns = [src.count(x) for x, _, _ in EDITS[p]]
            print('%-8s %s' % (p, ' '.join(map(str, ns))))
            ok = ok and all(n == 1 for n in ns)
        if not ok:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None or not a.out:
        ap.error('--variant N -o OUT, or --check')
    if a.out and os.path.realpath(a.out) == os.path.realpath(MAIN) == os.path.realpath(a.src):
        sys.exit('refusing to write the main app in place: write a copy with -o, or give --src a saved copy of main')
    out = apply(src, edits(a.variant, parts))
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, 'parts', ','.join(parts), '->', a.out, len(out))


if __name__ == '__main__':
    main()

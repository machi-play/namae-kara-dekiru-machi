#!/usr/bin/env python3
"""[hallwin] the city hall's windows and entrance doors (市役所の窓とドア).

  python3 fix_hallwin.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place; refuses the main app)
  python3 fix_hallwin.py --variant N --fewer -o OUT                 variants 1-3 with fewer windows (窓少なめ); combine freely with the options below
  python3 fix_hallwin.py --variant N --hosp -o OUT                  the same plus the two hospital fixes (--variant 0 --hosp: only those)
  python3 fix_hallwin.py --variant N --letters -o OUT               also set the hall's 市役所 letters onto the fascia (combine freely with --hosp)
  python3 fix_hallwin.py --variant 0 --frontlit -o OUT              today's windows, but after dark only the front face's are lit (1-3 do this already)
  python3 fix_hallwin.py --variant N --hosplink bridge|block -o OUT  also join the hospital's two buildings
  python3 fix_hallwin.py --check [--src index.html]                 only verify that every anchor is found exactly once and that every edit set (each variant
                                                                    with and without --fewer, the test page's) applies; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  連窓: one aluminium-sash band per floor (silver head, sill, jambs and a mullion between every pane), the town's glass;
               the entrance: automatic sliding doors (the town's autoDoor) at the front of a glazed windbreak porch (風除室) under the canopy
  --variant 2  ポツ窓: separate framed windows, the glass set back behind a silver aluminium frame with a meeting stile (引き違い);
               the entrance: a shallow aluminium entrance screen with the town's automatic sliding doors between two glass side lights
  --variant 3  連窓＋庇: the bands of 1 with a thin white sun-shading eave over each; the windbreak porch of 1
  --fewer      窓少なめ (with 1-3): the windows stand in bays on a wider grid, as a small town hall's column bays, with a solid pier of wall between
               the bays - a band of two panes every .30 (1, 3) or one window every .18 (2), instead of a pane every .11 across the whole face; on the
               main block's front and back the grid runs through the entrance, so the windows over the doors are symmetric about them. Per floor the
               main front goes from 9 panes to 6 and the wing's front from 6 to 4; the doors, canopy, hedges and letters are as in 1-3

The facade around the windows (all variants): the clipped hedges in front of the main block and the council wing stood .135 high, over the lower
third of the ground-floor glass; they are now low hedges (kerb .018, hedge .04, top .078) in front of a solid spandrel wall, 6 mm under the
ground-floor sill. The entrance canopy sat at .30-.335, across the first floor's windows, so the first-floor band stopped .58 wide over the entrance and
left a blank wall between the canopy and the second-floor band: the canopy now sits at .245-.28 (the porch's roof 4 mm into its soffit) and every floor's
sill is raised to .08 (panes .094 high), so the first-floor band runs on unbroken across the whole front just over the canopy's roof.

What was wrong: every face picks its own pane spacing (rounded span/pitch: .1325 front, .115 sides, .11 and .12 on the wing) and the council wing
uses taller, narrower, lower panes than the main block (and no mullion), so neighbouring rows never line up; the panes are bare boxes with no
frame, in a brighter blue than the town's glass. All variants use one fixed spacing (.11), one pane size and one sill height on every face and
floor of both blocks, the town's glass colour and the town's aluminium (#c9ccd0, as on the apartments' sashes).

Every replacement is exact-once. Nothing here draws from the town's random stream, so every town lays out as before.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# ---- anchors (main, k==='hall') ----
A_WINC = "winC=lit?winLit:'#6fb3e2',winO=lit?emis:{roughness:.1,metalness:.1}/* glass: glossy (<.12), so the snow never settles on it */,"
A_WINROW = ("          /* a row of windows on one face. f: {ax:'z'|'x', at, s:+1|-1}; a0..a1 the span along the face */\n"
            "          const winRow=(f,a0,a1,yb,fh,o={})=>{const ww=o.ww||.085,wh=o.wh||fh*.56,pitch=o.pitch||.13,n=Math.max(1,Math.round((a1-a0)/pitch)),sp=(a1-a0)/n,y=yb+(o.sill??fh*.24);\n"
            "            for(let i=0;i<n;i++){const c=a0+(i+.5)*sp;if(o.skip&&o.skip(c))continue;\n"
            "              if(f.ax==='z'){B(ww,wh,.012,winC,c,y,f.at+f.s*.003,winO,false);B(ww+.018,.012,.026,trim,c,y-.012,f.at+f.s*.008,{},false);if(o.mull)B(.006,wh-.004,.004,'#ffffff',c,y+.002,f.at+f.s*.0105,{},false)}\n"
            "              else{B(.012,wh,ww,winC,f.at+f.s*.003,y,c,winO,false);B(.026,.012,ww+.018,trim,f.at+f.s*.008,y-.012,c,{},false);if(o.mull)B(.004,wh-.004,.006,'#ffffff',f.at+f.s*.0105,y+.002,c,{},false)}}};\n")
A_BLOCK = ("            for(let f=0;f<nf;f++){const yb=y0+f*fh,sk=face=>c=>o.skip?o.skip(f,face,c):false,wo=Object.assign({},o.win||{},{skip:null}),no=o.noFace||[];\n"
           "              if(!no.includes('f'))winRow({ax:'z',at:z1,s:1},x0+.03,x1-.03,yb,fh,Object.assign({},wo,{skip:sk('f')}));\n"
           "              if(!no.includes('b'))winRow({ax:'z',at:z0,s:-1},x0+.03,x1-.03,yb,fh,Object.assign({},wo,{skip:sk('b')}));\n"
           "              if(!no.includes('l'))winRow({ax:'x',at:x0,s:-1},z0+.05,z1-.05,yb,fh,Object.assign({},wo,{skip:sk('l')}));\n"
           "              if(!no.includes('r'))winRow({ax:'x',at:x1,s:1},z0+.05,z1-.05,yb,fh,Object.assign({},wo,{skip:sk('r')}));\n")
A_DOORS = ("          /* glass entrance doors in a frame */\n"
           "          const doors=(cx,zf,w,h)=>{B(w,h-.004,.012,winC,cx,.035,zf+.003,winO,false);const n=Math.round(w/.08);for(let u=0;u<=n;u++)B(.01,h,.018,'#f4f4f2',cx-w/2+u*w/n,.035,zf+.0075,{},false);B(w+.02,.018,.024,'#f4f4f2',cx,.035+h,zf+.0075,{},false)};\n")
A_MAIN = "||(fc==='f'&&f===1&&Math.abs(c-EX)<.29)||(fc==='r'&&f<2),win:{mull:true}});"
A_SKIP1 = "(fc==='f'&&f===1&&Math.abs(c-EX)<.29)"  # inside A_MAIN: the first floor's gap over the old canopy (the test page keeps it for #v0 only)
# the entrance canopy: down from .30 to .245, so its roof (top .28) passes under the first floor's sill flashing (.284) and the band runs on over it;
# its bottom is 4 mm under the porch's roof (top .249), so the porch is tucked into the soffit, no gap and no shared face
A_CANOPY = "const CW=.46,CD=.38,CH=.3;"
CANOPY_NEW = "const CW=.46,CD=.38,CH=.245/* its roof (top .28) under the first floor's sill, its soffit 4 mm into the porch's roof */;"
# the forecourt hedges along the fronts of the main block and the council wing: low hedges (kerb .018, hedge .04: top .078) in front of the spandrel,
# 6 mm under the ground floor's sill flashing (.084), so no glass is behind a hedge; their lengths and places are as before
A_PH = "const planterHedge=(x0,x1,pz,d=.09)=>{const L=x1-x0;B(L,.05,d,kerb,(x0+x1)/2,.02,pz);const m=hedgeM(L-.012,.065,d-.014);m.position.set((x0+x1)/2,.07,pz);g.add(m)};"
PH_NEW = "const planterHedge=(x0,x1,pz,d=.09,lo=false)=>{const L=x1-x0,kh=lo?.018:.05/* lo: a low hedge in front of the building, under its ground-floor sill */;B(L,kh,d,kerb,(x0+x1)/2,.02,pz);const m=hedgeM(L-.012,lo?.04:.065,d-.014);m.position.set((x0+x1)/2,.02+kh,pz);g.add(m)};"
A_HF = "planterHedge(-.935,Math.min(DX0-.04,EX-(CW+.04)/2-.012),Z1+.08);"
A_HW = "planterHedge(PX0-.02,PX1-.01,WZ1+.06,.07);"
HF_LO = "planterHedge(-.935,Math.min(DX0-.04,EX-(CW+.04)/2-.012),Z1+.08,.09,{lo});"  # {lo}: true, or the test page's HWV>0
HW_LO = "planterHedge(PX0-.02,PX1-.01,WZ1+.06,.07,{lo});"

A_X1 = "          winRow({ax:'x',at:X1,s:1},Z0+.05,Z1-.05,.02+2*FH,FH,{mull:true});\n"
A_WING = ("          /* ---- wing (council chamber): two storeys of tall windows; the national flag on its roof ---- */\n"
          "          const wTop=block(W0,W1,WZ0,WZ1,.02,2,FH,{noFace:['l'],win:{ww:.07,wh:FH*.7,sill:FH*.15,pitch:.115}});\n")

# ---- the hospital (k==='hospital', same code block) ----
# the entrance canopy's soffit is exactly as wide as the canopy: their end faces (x = ccx -/+ .36) share a plane over the 4 mm where the soffit's top
# runs into the slab, so that strip along each end of the canopy flickers. 3 mm narrower each side, it is out of the plane (and still unseen from below).
A_SOFFIT = "B(cw,.012,cz1-cz0-.02,'#e3e7ea',ccx,.282,(cz0+cz1)/2,{},false);"
SOFFIT_NEW = "B(cw-.006/* 3 mm in from the canopy's ends, so their end faces never share a plane */,.012,cz1-cz0-.02,'#e3e7ea',ccx,.282,(cz0+cz1)/2,{},false);"
# the outpatient wing's fins stop at .41 while its glass runs on to .43 and the wall to .50: they now run the full height, up the cornice's face to 3 mm
# under the roof edge (top .537; the cornice's top is .54), so they read as one line from the ground to the roof; the three behind the sign board end
# inside it (top .485, the board spans .395-.499), so nothing shows above the sign
A_FINS = "for(let i=0;i<=n;i++)B(.022,OH-.1,.035,slab,OX0+.05+i*pw,.03,of+.015,{},false);"
FINS_NEW = "for(let i=0;i<=n;i++){const x=OX0+.05+i*pw;/* each fin runs the full height: up the cornice's face to 3 mm under the roof edge; the ones behind the sign board end hidden inside it */B(.022,Math.abs(x-oc)<.19?OH-.025:OH+.027,.035,slab,x,.03,of+.015,{},false)}"

# ---- the city hall's 市役所 letters: their backs stood .004 off the fascia's face, a visible gap edge-on; now set 1 mm into the fascia (fixed to it, as cut
# bronze letters are), their backs inside it so no face of theirs shares the fascia's plane ----
A_LET = "w.position.set(fx,fy,fz+.004);"
LET_NEW = "w.position.set(fx,fy,fz-.001)/* set 1 mm into the fascia: no gap behind them at any angle */;"
A_LETC = "/* channel letters on a fascia (front face at fz, centre fx,fy): standing .004 off the face,"
LETC_NEW = "/* channel letters on a fascia (front face at fz, centre fx,fy): fixed to the face,"

# ---- after dark (夕方・夜) only the front face's windows are lit (built into every variant; --frontlit does it on today's windows) ----
FRONTLIT = (A_WINROW.replace("const winRow=(f,a0,a1,yb,fh,o={})=>{const ww=o.ww||.085,",
                             "const winRow=(f,a0,a1,yb,fh,o={})=>{const [gc,go]=lit&&!(f.ax==='z'&&f.s>0)?[glass,{roughness:.1,metalness:.1}]:[winC,winO]/* after dark only the front's rooms are lit */,ww=o.ww||.085,")
            .replace("B(ww,wh,.012,winC,c,y,f.at+f.s*.003,winO,false)", "B(ww,wh,.012,gc,c,y,f.at+f.s*.003,go,false)")
            .replace("B(.012,wh,ww,winC,f.at+f.s*.003,y,c,winO,false)", "B(.012,wh,ww,gc,f.at+f.s*.003,y,c,go,false)"))

# the 救急入口 was a red frame stuck onto the curtain wall's last ground-floor pane, its sign hung in front of the glass above: it gets a solid wall bay
# at the wing's right end (from just left of the fin beside the doorway to the wing's end, up to just over the floor band), with no glass behind it;
# on the bay the red-framed doors (the glass set back behind the frame), standing on the asphalt, and the sign on a red board above them.
# The ambulance's rear stays 4 mm clear of the frame (its front at of+.05, as the old glass's). The skipped pane still draws its wr(), so the lit rooms stay put.
A_EMP = "for(let i=0;i<n;i++)for(let f=0;f<2;f++)pane(pw-.006,FH*.78,OX0+.05+(i+.5)*pw,.04+f*FH,of+.006);"
EMP_NEW = "for(let i=0;i<n;i++)for(let f=0;f<2;f++){if(i===n-1&&!f){if(lit)wr();continue}/* the 救急入口's wall bay (below) */pane(pw-.006,FH*.78,OX0+.05+(i+.5)*pw,.04+f*FH,of+.006)}"
A_EM = ("B(.15,.197,.012,'#d23b3b',.83,.023,of+.038);B(.12,.167,.006,gl,.83,.023,of+.047,go,false)/* standing on the asphalt */;"
        "{const es=sign('救急入口','#d23b3b','#ffffff',.16,.04);es.position.set(.83,.27,of+.052)}};")
EM_BODY = ("{/* the 救急入口: a solid wall bay at the wing's right end, the red-framed doors on it (standing on the asphalt), the sign on a red board above */"
           "const ex0=OX0+.05+7*(ow-.1)/8/* from the middle of the last fin but one */,ex1=OX1-.0025,xc=(ex0+ex1)/2,ER='#d23b3b';B(ex1-ex0,.2585,.049,wall,xc,.0165,of+.0155)/* its back 9 mm into the wing (clear of the backs of the panes, the fins and the floor band), its side 2.5 mm in from the wing's, its foot 4 mm into the ground */;"
           "[-1,1].forEach(e=>B(.015,.18,.01,ER,xc+e*.0575,.023,of+.045,{},false));B(.13,.015,.01,ER,xc,.203,of+.045,{},false);B(.1,.18,.004,gl,xc,.023,of+.044,go,false);"
           "B(.14,.035,.004,ER,xc,.2275,of+.042,{},false);{const es=sign('救急入口',ER,'#ffffff',.14,.035);es.position.set(xc,.245,of+.0465)}}")
EM_NEW = EM_BODY + "};"

# ---- the hospital's two buildings joined (--hosplink bridge|block) ----
# the ward tower (its glass floors end at x -.045, its floor slabs at x .005) and the outpatient wing (its wall at x .04) stand 8 cm apart.
#  bridge: an enclosed glazed 渡り廊下 at the first floor, resting on the tower's first-floor slab and under its second, its ends 5 mm into the tower's
#          glass floors and the wing's wall; a pale pane on each side; the ground under it stays open.
#  block:  a two-storey link block filling the gap (behind both fronts), white like the wing, a pale pane on each floor of its front, the wing's floor
#          band carried across to the tower's slab, a coping just under the wing's cornice top.
# No wr() is drawn (the panes use the unlit glass by day and night), so the lit rooms stay as they were.
A_LINK = "B(ow,OH,OD,wall,oc,.02,OZ);B(ow+.03,.04,OD+.03,'#e1e5e8',oc,OH+.02,OZ);"
LINK = {
  'bridge': ("/* [link] a glazed 渡り廊下 at the first floor between the ward tower and the wing, resting on the tower's slab, its ends built into both */"
             "B(.095,.182,.2,wall,-.0025,.274,-.52);[-.42,-.62].forEach((z,k)=>B(.075,.13,.006,pale,-.0025,.3,z+(k?-.003:.003),paleO,false));"),
  'block': ("/* [link] a two-storey link block between the ward tower and the wing: white, a pale pane on each floor of its front, the floor band carried across, a coping */"
            "B(OX0-TX1,OH,.51,wall,(TX1+OX0)/2,.02,-.545);B(.065,.035,.52,'#e1e5e8',-.0075,OH+.02,-.545);"
            "for(let f=0;f<2;f++)B(.06,FH*.78,.006,pale,0,.04+f*FH,-.287,paleO,false);B(.035,.03,.035,slab,.0225,.02+FH,-.2675,{},false);"),
}

ANCHORS = [('winC', A_WINC), ('winRow', A_WINROW), ('block', A_BLOCK), ('doors', A_DOORS), ('main', A_MAIN), ('canopy', A_CANOPY), ('hedge', A_PH), ('hedge-f', A_HF), ('hedge-w', A_HW), ('x1', A_X1), ('wing', A_WING), ('soffit', A_SOFFIT), ('fins', A_FINS), ('letters', A_LET), ('letters-c', A_LETC), ('em-pane', A_EMP), ('em', A_EM), ('link', A_LINK)]

# ---- new code ----
WINC_NEW = "winC=lit?winLit:glass/* the town's glass, as on the houses and flats */,winO=lit?emis:{roughness:.1,metalness:.1}/* glass: glossy (<.12), so the snow never settles on it */,"

HELP = ("          /* the windows: one spacing (WP), one pane height (WH) and one sill height (WS) on every face and floor of both blocks; the bays of a face are centred on it,\n"
        "             so every face of the main block and the council wing has the same panes. Frames in the town's aluminium (as on the flats' sashes). f: {ax:'z'|'x', at, s:+1|-1}; a0..a1 the span along the face */\n"
        "          const WP=.11,WH=.094,WS=.08/* the sill: the first floor's band clears the canopy's roof, the ground floor's the hedges */,AL='#c9ccd0',\n"
        "            fb=(f,w,h,dd,c,a,y,d,o={})=>f.ax==='z'?B(w,h,dd,c,a,y,f.at+f.s*d,o,false):B(dd,h,w,c,f.at+f.s*d,y,a,o,false)/* a box on the face: w along it, dd out of it, its centre d out from the wall */,\n"
        "            wgl=f=>lit&&!(f.ax==='z'&&f.s>0)?[glass,{roughness:.1,metalness:.1}]:[winC,winO]/* after dark only the front's rooms are lit: the sides and back keep the town's dark glass */,\n"
        "{wbays}")
WBAYS = "            wbays=(a0,a1,skip)=>{const n=Math.max(1,Math.floor((a1-a0)/WP+1e-6)),m=(a0+a1)/2;return Array.from({length:n},(_,i)=>m+(i-(n-1)/2)*WP).filter(c=>!(skip&&skip(c)))};\n"
# --fewer (窓少なめ): the panes no longer fill the face at WP; they stand in bays on a wider grid, FP apart (as a small town hall's column bays: about
# 3.4 m for a separate window, 5.7 m for a band of two), FN panes to a bay, a solid pier of wall between the bays. On the main block's front and back the
# grid runs through the entrance (gx), so the windows over the doors are symmetric about them; on every other face it is centred on the face.
FEWER = {1: ('.3', '2'), 2: ('.18', '1'), 3: ('.3', '2')}  # variant: (FP, FN)
WBAYS_FEW = ("            FP={fp},FN={fn}/* fewer windows: a bay every FP, FN panes in it, a pier of wall between the bays */,\n"
             "            wbays=(a0,a1,skip,gx)=>{const lo=a0+(FN*WP+.01)/2,hi=a1-(FN*WP+.01)/2/* bay centres that keep a window and its jambs on the face */,n=Math.floor((hi-lo)/FP+1e-6)+1,\n"
             "              c0=gx==null?(lo+hi)/2-(n-1)/2*FP:gx+Math.ceil((lo-gx)/FP-1e-6)*FP/* centred on the face, or on the grid through gx */,out=[];\n"
             "              for(let i=0;c0+i*FP<=hi+1e-6;i++)for(let j=0;j<FN;j++)out.push(c0+i*FP+(j-(FN-1)/2)*WP);return out.filter(c=>!(skip&&skip(c)))};\n")
GX_CALL = ("wbays(a0,a1,o.skip)", "wbays(a0,a1,o.skip,f.ax==='z'?o.gx:null)")  # fewer: the front and back rows take the block's grid line (gx)

BAND = ("          /* 連窓: the bays next to each other make one band of glass in an aluminium frame (head, sill, jambs), a mullion between every two panes, a flashing sill under it{eavec} */\n"
        "          const winRow=(f,a0,a1,yb,fh,o={})=>{const y=yb+WS,[gc,go]=wgl(f),runs=[];wbays(a0,a1,o.skip).forEach(c=>{const r=runs[runs.length-1];if(r&&c-r[1]<WP*1.5)r[1]=c;else runs.push([c,c])});\n"
        "            runs.forEach(([p,q])=>{const l=p-WP/2,r=q+WP/2,w=r-l,m=(l+r)/2,nb=Math.round(w/WP);\n"
        "              {const ws=nb<=2?{}:null/* a band of two panes is one room: at night its two panes are lit together or dark together */;for(let i=0;i<nb;i++){const p=fb(f,WP,WH,.007,gc,l+(i+.5)*WP,y,.0005,go)/* a pane per bay, so at night each room's light is its own */;if(ws)p.userData.winSet=ws}}fb(f,w+.02,.01,.009,AL,m,y+WH,.0045);fb(f,w+.02,.01,.009,AL,m,y-.01,.0045);[l-.005,r+.005].forEach(a=>fb(f,.01,WH,.009,AL,a,y,.0045));\n"
        "              for(let i=1;i<nb;i++)fb(f,.006,WH+.006,.004,AL,l+i*WP,y-.003,.0045);fb(f,w+.03,.006,.016,trim,m,y-.016,.008){eave}})};\n")
EAVE_C = "; a thin white sun-shading eave (庇) over the band"
EAVE = ";fb(f,w+.04,.008,.034,cor,m,y+WH+.01,.017)/* the eave sits on the head */"

PUNCH = ("          /* ポツ窓: each bay its own window - the glass set back behind an aluminium frame (its inner sides are the reveal), a meeting stile up the middle (引き違い), a flashing sill */\n"
         "          const WW=.075,pw=(f,c,y,ww,wh)=>{const [gc,go]=wgl(f);fb(f,ww,wh,.0065,gc,c,y,-.00075,go);fb(f,ww+.02,.01,.012,AL,c,y+wh,.006);fb(f,ww+.02,.01,.012,AL,c,y-.01,.006);\n"
         "            [-1,1].forEach(e=>fb(f,.01,wh,.012,AL,c+e*(ww/2+.005),y,.006));fb(f,.006,wh+.006,.0045,AL,c,y-.003,.00675);fb(f,ww+.03,.006,.018,trim,c,y-.016,.009)};\n"
         "          const winRow=(f,a0,a1,yb,fh,o={})=>wbays(a0,a1,o.skip).forEach(c=>pw(f,c,yb+WS,WW,WH));\n")

BLOCK_NEW = ("            for(let f=0;f<nf;f++){const yb=y0+f*fh,sk=face=>c=>o.skip?o.skip(f,face,c):false,no=o.noFace||[];\n"
             "              if(!no.includes('f'))winRow({ax:'z',at:z1,s:1},x0+.03,x1-.03,yb,fh,{skip:sk('f')});\n"
             "              if(!no.includes('b'))winRow({ax:'z',at:z0,s:-1},x0+.03,x1-.03,yb,fh,{skip:sk('b')});\n"
             "              if(!no.includes('l'))winRow({ax:'x',at:x0,s:-1},z0+.05,z1-.05,yb,fh,{skip:sk('l')});\n"
             "              if(!no.includes('r'))winRow({ax:'x',at:x1,s:1},z0+.05,z1-.05,yb,fh,{skip:sk('r')});\n")
BLOCK_FEW = BLOCK_NEW.replace("{skip:sk('f')}", "{skip:sk('f'),gx:o.gx}").replace("{skip:sk('b')}", "{skip:sk('b'),gx:o.gx}")  # fewer: the block's grid line (gx) to its front and back rows
MAIN_NEW = "||(fc==='r'&&f<2)});"
MAIN_FEW = "||(fc==='r'&&f<2),gx:EX/* fewer: the front's and back's bays on a grid through the entrance */});"

# the entrance (doors(EX,Z1,EW,.2): the facade at zf, the doorway w wide, h high, standing on the entrance step whose top is .035)
PORCH = ("          /* the entrance: a glazed windbreak porch (風除室) under the canopy - aluminium corner posts, glass sides and a flat roof - with the town's automatic sliding doors\n"
         "             (autoDoor, as at the hospital and the school) in its front between two fixed glass side lights; it stands on the entrance step */\n"
         "          const doors=(cx,zf,w,h)=>{const D=.1,VW=w+.07,dw=w-.04,y0=.035,fz=zf+D-.008,sw=VW/2-.014-(dw+.03)/2,pg=lit?winLit:'#c4dde8',po=lit?emis:{roughness:.05,metalness:.3}/* the doors' own glass */;autoDoor(B,dw,h-.02,cx,y0,fz);\n"
         "            [-1,1].forEach(e=>{B(.014,h,.014,AL,cx+e*(VW/2-.007),y0,zf+D-.007);B(.006,h,D-.014,pg,cx+e*(VW/2-.007),y0,zf+(D-.014)/2,po,false);B(sw,h,.006,pg,cx+e*(VW/2-.014-sw/2),y0,fz,po,false)});\n"
         "            B(VW+.01,.014,D+.005,AL,cx,y0+h,zf+(D+.005)/2)};\n")
SIDEL = ("""          /* the entrance: a shallow aluminium entrance screen standing on the entrance step, a little proud of the wall (the floor line behind it ends inside it) -
             the town's automatic sliding doors (autoDoor, as at the hospital and the school) between two fixed glass side lights, aluminium returns to the wall and a head */
          const doors=(cx,zf,w,h)=>{const D=.035,VW=w+.13,dw=w-.04,y0=.035,fz=zf+D-.008,sw=VW/2-.014-(dw+.03)/2,pg=lit?winLit:'#c4dde8',po=lit?emis:{roughness:.05,metalness:.3}/* the doors' own glass */;autoDoor(B,dw,h-.02,cx,y0,fz);
            [-1,1].forEach(e=>{B(.014,h,.014,AL,cx+e*(VW/2-.007),y0,zf+D-.007);B(.006,h,D-.014,AL,cx+e*(VW/2-.007),y0,zf+(D-.014)/2,{},false);B(sw,h,.006,pg,cx+e*(VW/2-.014-sw/2),y0,fz,po,false)});
            B(VW+.01,.014,D+.005,AL,cx,y0+h,zf+(D+.005)/2)};
""")

WING_NEW = ("          /* ---- wing (council chamber): two storeys with the same windows as the main block; the national flag on its roof ---- */\n"
            "          const wTop=block(W0,W1,WZ0,WZ1,.02,2,FH,{noFace:['l']});\n")
X1_NEW = ""  # the block already draws the top floor of its right face: this second row lay exactly on top of it

NAMES = {1: '連窓＋風除室', 2: 'ポツ窓＋引き違い', 3: '連窓＋庇＋風除室'}


def wbays_few(fp, fn):
    return WBAYS_FEW.replace('{fp}', fp).replace('{fn}', fn)


def win_js(v, fewer=False):
    help_ = HELP.replace('{wbays}', wbays_few(*FEWER[v]) if fewer else WBAYS)
    rows = PUNCH if v == 2 else BAND.replace('{eavec}', EAVE_C if v == 3 else '').replace('{eave}', EAVE if v == 3 else '')
    return help_ + (rows.replace(*GX_CALL) if fewer else rows)


def door_js(v):
    return SIDEL if v == 2 else PORCH


def hosp_edits():
    """the hospital: the canopy's soffit no longer shares the canopy's end faces (the flicker); the wing's fins run up to the cornice; the 救急入口 gets a solid wall bay"""
    return [(A_SOFFIT, SOFFIT_NEW), (A_FINS, FINS_NEW), (A_EMP, EMP_NEW), (A_EM, EM_NEW)]


def let_edits():
    """the city hall's raised letters sit on the fascia instead of 4 mm in front of it"""
    return [(A_LET, LET_NEW), (A_LETC, LETC_NEW)]


def edits(variant, page=False, fewer=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at build time by window.__HWV (0 = the app as it is; 4-6 = 1-3 with fewer windows).
    fewer: the windows in bays on a wider grid with piers of wall between them (variants 1-3)."""
    if page:
        # one file for the test page: the old code stays for #v0; each variant's code is defined under its own name and picked by HWV
        def pick(name, old_fn, parts):
            # parts: {v: js defining `name`}; rename each definition and choose one
            out = ''
            for v, js in parts.items():
                out += js.replace('const %s=' % name, 'const %s_%d=' % (name, v))
            sel = 'const %s=' % name + ''.join('HB===%d?%s_%d:' % (v, name, v) for v in parts) + old_fn + ';\n'
            return out + sel
        # both ways of placing the bays; 4-6 take the fewer one, with their base variant's grid
        sel = lambda d: ''.join('HB===%d?%s:' % (v, d[v]) for v in sorted(d)[:-1]) + d[max(d)]
        few = wbays_few(sel({v: fp for v, (fp, fn) in FEWER.items()}), sel({v: fn for v, (fp, fn) in FEWER.items()})).replace('wbays=', 'wbays_f=').replace('};\n', '},\n')
        helpers = HELP.replace('{wbays}', WBAYS.replace('wbays=', 'wbays_n=').replace('};\n', '},\n') + few + '            wbays=HWV>3?wbays_f:wbays_n;\n') + PUNCH.split('const winRow=')[0].rstrip() + '\n'   # WW, pw (variant 2's windows)
        wins = {1: BAND.replace('{eavec}', '').replace('{eave}', '').replace('/* 連窓', '/* 1 連窓'),
                3: BAND.replace('{eavec}', EAVE_C).replace('{eave}', EAVE),
                2: "          const winRow=(f,a0,a1,yb,fh,o={})=>wbays(a0,a1,o.skip).forEach(c=>pw(f,c,yb+WS,WW,WH));\n"}
        wins = {v: js.replace(*GX_CALL) for v, js in wins.items()}
        doors = {1: PORCH, 3: PORCH, 2: SIDEL}
        return [
            (A_WINC, "HWV=window.__HWV|0/* [hallwin] test page: the variant */,HB=HWV>3?HWV-3:HWV/* its base variant (4-6: 1-3 with fewer windows) */,winC=lit?winLit:HWV?glass:'#6fb3e2',winO=lit?emis:{roughness:.1,metalness:.1}/* glass: glossy (<.12), so the snow never settles on it */,"),
            (A_WINROW, A_WINROW.replace('const winRow=', 'const winRow_0=') + helpers + pick('winRow', 'winRow_0', wins)),
            (A_DOORS, A_DOORS.replace('const doors=', 'const doors_0=') + pick('doors', 'doors_0', doors)),
            (A_WING, A_WING.replace("{noFace:['l'],win:", "{noFace:['l'],win:HWV?{}:")),
            (A_X1, A_X1.replace('          winRow(', '          if(!HWV)winRow(')),
            (A_MAIN, A_MAIN.replace(A_SKIP1, A_SKIP1.replace('(fc', '(!HWV&&fc', 1)).replace('win:{mull:true}', 'win:{mull:true,gx:EX}')),
            (A_CANOPY, A_CANOPY.replace('CH=.3', 'CH=HWV?.245:.3')),
            (A_PH, PH_NEW),
            (A_HF, HF_LO.format(lo='HWV>0')),
            (A_HW, HW_LO.format(lo='HWV>0')),
            (A_SOFFIT, "(window.__HWV|0)?" + SOFFIT_NEW.rstrip(';') + ":" + A_SOFFIT.rstrip(';') + ";"),
            (A_FINS, "if(window.__HWV|0)" + FINS_NEW + "else " + A_FINS),
            (A_LET, "w.position.set(fx,fy,(window.__HWV|0)?fz-.001:fz+.004);"),
            (A_EMP, EMP_NEW.replace("if(i===n-1&&!f)", "if((window.__HWV|0)&&i===n-1&&!f)")),
            (A_EM, "if(window.__HWV|0)" + EM_BODY + "else{" + A_EM[:-2] + "}};"),
            (A_LINK, A_LINK + "if(window.__HLK===1){" + LINK['bridge'] + "}else if(window.__HLK===2){" + LINK['block'] + "}"),
            (A_PASS, PASS_NEW),
        ]
    if variant == 0:
        return []
    return [(A_WINC, WINC_NEW), (A_WINROW, win_js(variant, fewer)), (A_BLOCK, BLOCK_FEW if fewer else BLOCK_NEW), (A_DOORS, door_js(variant)),
            (A_MAIN, MAIN_FEW if fewer else MAIN_NEW), (A_X1, X1_NEW), (A_WING, WING_NEW),
            (A_CANOPY, CANOPY_NEW), (A_PH, PH_NEW), (A_HF, HF_LO.format(lo='true')), (A_HW, HW_LO.format(lo='true')), (A_PASS, PASS_NEW)]


# the night pass that darkens about half the landmark windows: panes that share a userData.winSet (a two-pane band, one room) take one draw between them
A_PASS = "if(wq()<.5)m.material=off})}"
PASS_NEW = "{const s=m.userData.winSet;if(s?(s.off??=wq()<.5):wq()<.5)m.material=off}})}"


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2, 3])
    ap.add_argument('--hosp', action='store_true', help='also the two hospital fixes (canopy flicker, full-height fins); with --variant 0 only those')
    ap.add_argument('--letters', action='store_true', help='also set the city hall\'s raised letters onto the fascia (no gap behind them)')
    ap.add_argument('--frontlit', action='store_true', help='with --variant 0: after dark only the front face\'s windows are lit (variants 1-3 do this already)')
    ap.add_argument('--hosplink', choices=sorted(LINK), help='join the hospital\'s ward tower and wing: bridge (渡り廊下 at the first floor) or block (a two-storey link block)')
    ap.add_argument('--fewer', action='store_true', help='with --variant 1-3: fewer windows (窓少なめ), in bays on a wider grid with piers of wall between them')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc in ANCHORS:
            n = src.count(anc)
            print('%-7s %d' % (name, n))
            bad |= n != 1
        if bad:
            sys.exit(1)
        # every edit set applies cleanly: each variant with and without --fewer (with all the extras), and the test page's
        for v in (1, 2, 3):
            for fw in (False, True):
                apply(src, edits(v, fewer=fw) + hosp_edits() + let_edits() + [(A_LINK, A_LINK + LINK['bridge'])])
        apply(src, edits(None, page=True))
        print('ok: all anchors exact-once in', a.src, '- variants 1-3 (with and without --fewer) and the test page apply')
        return
    if a.variant is None:
        ap.error('--variant N or --check')
    dst = os.path.abspath(a.out or a.src)
    if dst == os.path.abspath(MAIN):
        raise SystemExit('refusing to write the main app (%s); give -o OUT' % MAIN)
    if a.fewer and not a.variant:
        ap.error('--fewer needs --variant 1, 2 or 3')
    if a.frontlit and a.variant:
        print('note: variants 1-3 already light only the front after dark; --frontlit ignored')
    out = apply(src, edits(a.variant, fewer=a.fewer) + ([(A_WINROW, FRONTLIT)] if a.frontlit and not a.variant else []) + (hosp_edits() if a.hosp else []) + (let_edits() if a.letters else []) + ([(A_LINK, A_LINK + LINK[a.hosplink])] if a.hosplink else []))
    open(dst, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, NAMES.get(a.variant, '現在') + ('（窓少なめ）' if a.fewer else ''), '+ hospital' if a.hosp else '', '+ letters' if a.letters else '', '+ link ' + a.hosplink if a.hosplink else '', '->', dst, len(out))


if __name__ == '__main__':
    main()

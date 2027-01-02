#!/usr/bin/env python3
"""Shop fronts on the ground floor of the flats (b_shop) at dusk and night (later_list 292, the user's 「店ってこんな全面明るくなるものかな？」).
Now the whole glazed front glows as one flat even panel, like a light box. Every variant also drops the blank sign board over the awning (later_list 293).
Daytime and morning are drawn as now.
  A  中が見える: the shop is open; through the glass a back wall lit brightest under the ceiling lights and darker toward the floor,
     shelves of goods (silhouettes); through the door only the lit back wall
  B  夕方は開いて、夜は閉まる: at dusk as A; at night a grey ribbed roll shutter is down over window and door, no light is left on
  C  入口だけ明るい: the display windows are dark night glass with faint shelves behind; only the door's inside and a small lamp over it are lit
usage: fix_shopnight.py --variant A|B|C --src IN -o OUT  |  --check --src IN"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
# the shop front block (frame, riser, glass, mullions, door, handles, mat; the px,pz it leaves are only used by the sign board)
A1=("""          const SB=(bw,bh,bd,uu,out,yy,c,op={})=>{const [qx,qz]=at(uu,out);box(bw,bh,bd,qx,yy,qz,c,op,ry,false)},mt='#3a3f46',W8=w*.82,gl=lit?winLit:mix(glass,'#ffffff',.25),ge=lit?emis:{roughness:.2};
          SB(W8+.02,.29,.02,0,.008,y0-.005,mt);SB(W8,.045,.024,0,.012,y0,mix(stone,'#000000',.1));
          SB(W8-.02,.21,.022,0,.012,y0+.05,gl,ge);
          const nm=Math.max(2,Math.round(W8/.16));for(let m=1;m<nm;m++){const uu=-W8/2+m*W8/nm;if(Math.abs(uu)<.1)continue;SB(.012,.21,.03,uu,.016,y0+.05,mt)}
          SB(.18,.27,.03,0,.016,y0,mt);SB(.14,.25,.03,0,.02,y0+.005,lit?mix(winLit,'#ffffff',.2):mix(glass,'#ffffff',.4),ge);SB(.008,.25,.034,0,.022,y0+.005,mt);
          [-1,1].forEach(e=>SB(.008,.09,.012,e*.022,.04,y0+.09,'#c9ccd1',{metalness:.7,roughness:.3}));
          SB(.24,.008,.1,0,.05,ty+.055,'#5a4a3e');let [px,pz]=at(0,.012);
""")
# the blank sign board over the awning
A2="          [px,pz]=at(0,.012);box(w*.6,.08,.02,px,y0+.31,pz,mix(o.aw,'#ffffff',.7),{},ry,false)}});"

HEAD="""          const SB=(bw,bh,bd,uu,out,yy,c,op={})=>{const [qx,qz]=at(uu,out);box(bw,bh,bd,qx,yy,qz,c,op,ry,false)},mt='#3a3f46',W8=w*.82,h8=W8/2,rs=mix(stone,'#000000',.1),
            mulls=(bh,bd,out,yy)=>{const nm=Math.max(2,Math.round(W8/.16));for(let m=1;m<nm;m++){const uu=-h8+m*W8/nm;if(Math.abs(uu)<.1)continue;SB(.012,bh,bd,uu,out,yy,mt)}};
"""
DAY="""SB(W8+.02,.29,.02,0,.008,y0-.005,mt);SB(W8,.045,.024,0,.012,y0,rs);
            SB(W8-.02,.21,.022,0,.012,y0+.05,mix(glass,'#ffffff',.25),{roughness:.2});mulls(.21,.03,.016,y0+.05);
            SB(.18,.27,.03,0,.016,y0,mt);SB(.14,.25,.03,0,.02,y0+.005,mix(glass,'#ffffff',.4),{roughness:.2});SB(.008,.25,.034,0,.022,y0+.005,mt)"""
# open at dusk/night: the frame becomes a ring round the glass so the inside has room behind it (back wall out -.002..0.004, shelves and goods ..0.016, glass .017..0.023, mullions .017..0.031)
OPEN_A="""/* [shopnight] open after dark: the glass shows the inside, not a flat glowing panel. The frame plate is a ring round the glass and the door frame a ring round its leaves; behind them a back wall lit brightest under the ceiling lights and darker toward the floor, shelves of goods standing dark against it; through the door only the lit back wall */
            const q=rng(o.ws^0x5a3e),eI=emis.emissiveIntensity,
              BD=[[-.002,'#5e4130',{emissive:'#d08648',emissiveIntensity:eI*.3,flatShading:true}],[.12,'#8a6040',{emissive:'#eea35c',emissiveIntensity:eI*.55,flatShading:true}],[.19,winLit,{emissive:'#ffc888',emissiveIntensity:eI*.9,flatShading:true}],[.263]],
              back=(u0,u1,yb)=>BD.slice(0,3).forEach(([y,c,op],i)=>{const a=Math.max(y,yb);SB(u1-u0,BD[i+1][0]-a,.006,(u0+u1)/2,.001,y0+a,c,op)}),
              shelf=(s,bc,gc)=>{const a=s<0?-(h8-.01):.09,b=s<0?-.09:h8-.01;[.11,.18].forEach(y=>SB(b-a+.01,.005,.0115,(a+b)/2,.00925,y0+y,bc));
                [[.045,.06],[.115,.06],[.185,.055]].forEach(([y,hm])=>{for(let u=a+.004+q()*.01;;){const gw=.012+q()*.016;if(u+gw>b-.004)break;SB(gw,hm*(.35+q()*.5),.008,u+gw/2,.009,y0+y,gc[Math.floor(q()*gc.length)]);u+=gw+.003+q()*.012}})},
              glz={transparent:true,opacity:.14,roughness:.08},strip=(bw,c)=>SB(bw,.006,.0055,0,.00625,y0+.246,c,{emissive:'#fff0d0',emissiveIntensity:eI*1.4,flatShading:true}),
              pane=(c,op)=>[-1,1].forEach(s=>SB(h8-.085,.217,.006,s*(h8+.075)/2,.02,y0+.045,c,op));
            [-1,1].forEach(s=>{SB(.02,.29,.02,s*h8,.008,y0-.005,mt);SB(h8-.08,.045,.024,s*(h8+.08)/2,.012,y0,rs);SB(.02,.27,.03,s*.08,.016,y0,mt)});
            SB(W8-.02,.025,.02,0,.008,y0+.26,mt);SB(.14,.015,.03,0,.016,y0+.255,mt);SB(.14,.005,.03,0,.016,y0,mt);mulls(.215,.014,.024,y0+.045);
            back(-.08,.08,-.002);
            SB(.14,.25,.004,0,.033,y0+.005,'#cfe0ee',glz);SB(.008,.25,.022,0,.028,y0+.005,mt);
"""
WIN_LIT="""            [-1,1].forEach(s=>{back(s<0?-(h8-.005):.08,s<0?-.08:h8-.005,.04);shelf(s,'#4a3a30',['#8a6a55','#5d6b7a','#9a8a62','#7a5568','#5f7a5e'])});strip(W8-.01,'#fff4e0');pane('#cfe0ee',glz)"""
WIN_DARK="""            /* the display windows' lights are off: dark night glass with the shelves faint behind it; only the door's inside is lit, and a small lamp over the door */
            [-1,1].forEach(s=>{SB(h8-.085,.223,.006,s*(h8+.075)/2,.001,y0+.04,'#232a35');shelf(s,'#2e3540',['#323a46','#394250','#2b323d'])});strip(.15,'#fff4e0');pane('#566d8c',{transparent:true,opacity:.5,roughness:.1});
            SB(.03,.01,.008,0,.022,y0+.275,mt);SB(.022,.004,.006,0,.022,y0+.271,winLit,lampE);{const [gx,gz]=at(0,.05),[fx,fz]=at(0,.12);glow(gx,y0+.215,gz,.24);pool(fx,ty,fz,.4)}"""
SHUT="""/* [shopnight] night: the shop has closed. Its grey ribbed roll shutter is down from the box under the awning to the plinth, between two guide rails; no light is left on */
            SB(W8+.004,.258,.004,0,.021,y0+.012,'#b9bdc3');for(let y=.024;y<.265;y+=.02)SB(W8,.005,.002,0,.024,y0+y,'#d3d6da');
            SB(W8+.004,.012,.005,0,.0215,y0,'#8b9096');[-1,1].forEach(s=>SB(.01,.27,.0245,s*(h8+.003),.01225,y0,'#8b9096'));SB(W8+.018,.028,.034,0,.017,y0+.27,'#9aa0a6');"""
# D/E/F/G: the same open front (frame ring, door, back wall, ceiling strip, glass) with another kind of shop inside, built from OPEN_A's text.
# The back wall's three bands and the strip's light are the kind's own; things inside are lit by the strip (a weak glow of their own colour).
# Depth inside a display window (out): back wall front .004, back fittings .0035..0.01, front fittings ..0.0165, glass from .017
BDA=OPEN_A[OPEN_A.index('BD=')+3:OPEN_A.index(',\n              back=')]
BDD="[[-.002,'#9a6c44',{emissive:'#e09a58',emissiveIntensity:eI*.3,flatShading:true}],[.12,'#e8c890',{emissive:'#ffcf8a',emissiveIntensity:eI*.55,flatShading:true}],[.19,'#ffe8c0',{emissive:'#ffd59a',emissiveIntensity:eI*.9,flatShading:true}],[.263]]"
BDE="[[-.002,'#6f8a78',{emissive:'#b8d8c0',emissiveIntensity:eI*.3,flatShading:true}],[.12,'#cfe3d4',{emissive:'#e8f6ec',emissiveIntensity:eI*.5,flatShading:true}],[.19,'#f2f7f2',{emissive:'#f6fbf8',emissiveIntensity:eI*.85,flatShading:true}],[.263]]"
WARM="'#fff4e0','#fff0d0'";COOL="'#f6faf8','#eef6f2'"
# helpers: lt a thing's own glow; table a low wooden display table across the window; bun a round or long loaf (a flattened sphere standing on y)
LT="lt=(c,k)=>({emissive:c,emissiveIntensity:eI*k,flatShading:true})"
TABLE="table=(a,b,c)=>{SB(b-a-.006,.006,.006,(a+b)/2,.0135,y0+.088,c,lt(c,.2));[a+.008,b-.008].forEach(u=>SB(.004,.045,.004,u,.0135,y0+.044,c,lt(c,.2)))}"
BUN="bun=(u,y,r,sx,out,dz,c)=>{const [x,z]=at(u,out);put(new THREE.SphereGeometry(r,8,5).scale(sx,.72,dz/2/r).rotateY(ry).translate(x,y+r*.7,z),c,lt(c,.35),false)}"
KIND={
 # 雑貨 (案A's shelves and goods)
 'A':(BDA,WARM,[],"(a,b,s)=>shelf(s,'#4a3a30',['#8a6a55','#5d6b7a','#9a8a62','#7a5568','#5f7a5e'])"),
 # パン屋: a tall wooden rack of loaves at the back, a low table in front with baskets of round bread
 'D':(BDD,WARM,[TABLE,BUN],"""(a,b)=>{const L=b-a,WD='#7a5434',WK='#d0a462',BR=['#c07a32','#9a5a26','#d89a48','#e0b060'];[a+.006,b-.006].forEach(u=>SB(.005,.17,.005,u,.006,y0+.044,WD,lt(WD,.2)));
              [.135,.19].forEach(y=>{SB(L-.004,.004,.006,(a+b)/2,.0065,y0+y,WD,lt(WD,.2));for(let u=a+.01;;){const r=.01+q()*.003,sx=1+q()*.5,hw=r*sx;if(u+2*hw>b-.01)break;bun(u+hw,y0+y+.0035,r,sx,.0067,.0045,BR[Math.floor(q()*4)]);u+=2*hw+.002+q()*.004}});
              table(a,b,WD);for(let u=a+.012+q()*.008;;){const bw=.036+q()*.016;if(u+bw>b-.012)break;SB(bw,.016,.004,u+bw/2,.0135,y0+.0935,WK,lt(WK,.3));
                for(let k=0,n=bw>.044?3:2;k<n;k++)bun(u+bw*(k+.5)/n,y0+.101,.0105+q()*.002,1+q()*.3,.0135,.0034,BR[Math.floor(q()*4)]);u+=bw+.008+q()*.008}}"""),
 # 花屋: three steps rising to the back with a row of zinc buckets on each, leaves and many flower heads; greenery hanging along the top of the back wall
 'E':(BDE,COOL,[],"""(a,b)=>{const L=b-a,ST='#e6e0d4',ZN='#b8c0c4',GR=['#3f7a3a','#5f9a4a','#2f6a38'],FL=['#e8475a','#f4a3b8','#ffd23a','#ffffff','#f07a2a','#d42a3a','#f6e7a0','#ff8fa0'];
              [[.0165,.068],[.0125,.103],[.0085,.138]].forEach(([f,t],k)=>{SB(L-.004-.002*k,t-.044,f-.0045,(a+b)/2,(f+.0045)/2,y0+.044,ST,lt(ST,.2));const c=f-.002,n=Math.max(3,Math.floor((L-.012)/.03)),sp=(L-.012)/n,h=k===1?.5:0;
                for(let i=0;i<n-2*h;i++){const u=a+.006+sp*(i+.5+h)+(q()-.5)*.004,F=FL[Math.floor(q()*FL.length)],G=GR[Math.floor(q()*3)];SB(.02,.016,.0035,u,c,y0+t-.0005,ZN,lt(ZN,.2));SB(.024,.014,.002,u,c,y0+t+.011,G,lt(G,.25));
                  for(let j=0;j<7;j++){const z=.008+q()*.005;SB(z,z,i%2?.0034:.003,u+(q()-.5)*.02,c,y0+t+.018+q()*.02,F,lt(F,.45))}}});
              for(let u=a+.004;;){const gw=.012+q()*.01;if(u+gw>b-.004)break;const G=GR[Math.floor(q()*3)],gh=.012+q()*.022;SB(gw,gh,.003,u+gw/2,.0058,y0+.238-gh,G,lt(G,.3));u+=gw}}"""),
 # 本屋: a tall bookcase along the back, rows of thin coloured spines on four boards; a low table in front with books lying flat in small piles
 'F':(BDA,WARM,[TABLE],"""(a,b)=>{const L=b-a,WD='#5a3a26',TB='#8a6440',BK=['#8e2f2c','#2f5d40','#c49a3a','#e2d6bb','#7b4a2b','#a8503a','#3e6b6b','#d9b45a','#5b3a2e','#b9c4a8'],bk=()=>BK[Math.floor(q()*BK.length)];
              [a+.003,b-.003].forEach(u=>SB(.006,.194,.006,u,.0065,y0+.044,WD,lt(WD,.2)));
              [.044,.087,.13,.173,.216].forEach((y,i)=>{SB(L-.004,.005,.0065,(a+b)/2,.00675,y0+y,WD,lt(WD,.2));if(i<4)for(let u=a+.0065;;){const bw=.0035+q()*.0045;if(u+bw>b-.0065)break;if(q()<.06){u+=.006;continue}const c=bk();SB(bw,.022+q()*.014,.004,u+bw/2,.0066,y0+y+.0045,c,lt(c,.35));u+=bw+.0004}});
              table(a,b,TB);for(let u=a+.01+q()*.01;;){const bw=.026+q()*.014;if(u+bw>b-.01)break;for(let k=0,n=1+Math.floor(q()*3);k<n;k++){const c=bk();SB(bw-.003*k,.0045,.0045,u+bw/2+(q()-.5)*.003,.0135,y0+.0935+k*.0045,c,lt(c,.35))}u+=bw+.008+q()*.01}}""")}
WIN_KIND="""            [-1,1].forEach(s=>{const a=s<0?-(h8-.01):.09,b=s<0?-.09:h8-.01;back(s<0?-(h8-.005):.08,s<0?-.08:h8-.005,.04);fill(a,b,s)});strip(W8-.01,SC,SE);pane('#cfe0ee',glz)"""
NOTE={'D':'a bakery (パン屋さん)','E':'a flower shop (花屋さん)','F':'a bookshop (本屋さん)','G':'each shop by its seed one of 雑貨 (as A), bakery, flower shop, bookshop'}
def open_kind(v):
    ks=['A','D','E','F'] if v=='G' else [v]
    o=OPEN_A.replace('/* [shopnight] open after dark:','/* [shopnight] open after dark, %s:'%NOTE[v],1).replace(', shelves of goods standing dark against it;',', in front of it the shop\'s own fittings and goods;',1)
    pick=lambda i:'[%s][kd]'%','.join(KIND[k][i] for k in ks) if v=='G' else KIND[v][i]
    helpers=[LT]+[h for h in (TABLE,BUN) if any(h in KIND[k][2] for k in ks)]
    sc,se=(pick(1).split(',',1) if v!='G' else ('['+','.join(KIND[k][1].split(',')[0] for k in ks)+'][kd]','['+','.join(KIND[k][1].split(',')[1] for k in ks)+'][kd]'))
    rep=[('const q=rng(o.ws^0x5a3e),eI=emis.emissiveIntensity,','const q=rng(o.ws^0x5a3e),'+('kd=Math.floor(q()*4),' if v=='G' else '')+'eI=emis.emissiveIntensity,'),
         ('BD='+BDA+',','BD='+pick(0)+',SC='+sc+',SE='+se+','),
         ("strip=(bw,c)=>SB(bw,.006,.0055,0,.00625,y0+.246,c,{emissive:'#fff0d0',","strip=(bw,c,e)=>SB(bw,.006,.0055,0,.00625,y0+.246,c,{emissive:e,"),
         ('pane=(c,op)=>','%s,\n              fill=%s,\n              pane=(c,op)=>'%(',\n              '.join(helpers),pick(3) if v!='G' else '['+',\n              '.join(KIND[k][3] for k in ks)+'][kd]'))]
    if 'A' not in ks:
        sh=o[o.index('              shelf=(s,bc,gc)'):o.index('              glz=')];rep.append((sh,''))
    for a,b in rep:
        if o.count(a)!=1: sys.exit('kind anchor x%d: %s'%(o.count(a),a[:60]))
        o=o.replace(a,b)
    return o
TAIL="""          [-1,1].forEach(e=>SB(.008,.09,.012,e*.022,.04,y0+.09,'#c9ccd1',{metalness:.7,roughness:.3}));
          SB(.24,.008,.1,0,.05,ty+.055,'#5a4a3e');
"""
def block(v):
    if v=='A':return HEAD+"          if(!lit){"+DAY+"}\n          else{"+OPEN_A+WIN_LIT+"}\n"+TAIL
    if v=='C':return HEAD+"          if(!lit){"+DAY+"}\n          else{"+OPEN_A+WIN_DARK+"}\n"+TAIL
    if v in 'DEFG':return HEAD+"          if(!lit){"+DAY+"}\n          else{"+open_kind(v)+WIN_KIND+"}\n"+TAIL
    T=''.join('  '+l+'\n' for l in TAIL.splitlines())
    return HEAD+"          if(night){"+SHUT+"}\n          else{\n            if(!lit){"+DAY+"}\n            else{"+OPEN_A.replace('\n            ','\n              ')+WIN_LIT.replace('            ','              ',1)+"}\n"+T+"          }\n"
def apply(t,v):
    for a in (A1,A2):
        if t.count(a)!=1: sys.exit('anchor x%d: %s'%(t.count(a),a[:60]))
    t=t.replace(A1,block(v))
    t=t.replace(A2,"          }});")  # the blank sign board over the awning is dropped (later_list 293)
    return t
p=argparse.ArgumentParser();p.add_argument('--variant',default='A',choices=list('ABCDEFG'));p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in 'ABCDEFG'];print('check ok');sys.exit()
if not a.o: sys.exit('refusing: give -o')
if os.path.realpath(a.o).startswith('/home/user/name-town'): sys.exit('refusing to write under /home/user/name-town')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)

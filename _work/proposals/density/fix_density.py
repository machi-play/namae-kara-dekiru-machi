#!/usr/bin/env python3
"""[density] まちの密度の案 — exact-once replacements on the app (index.html).

  python3 fix_density.py --variant N [--src index.html] [-o out.html]   apply variant N (1..9) and write out.html
  python3 fix_density.py --check [--src index.html]                     only check that every anchor occurs exactly once

Variants (features):
  1 家を増やす      L  区画道路: a lane two lots back from the main street on each side (r0±3), so the blocks are two lots deep and every lot fronts a street;
                       a frontage lot is built on more often (.94 instead of .86).  THE LAYOUT CHANGES (new street cells, the town's random stream runs on them).
                       Lanes only on calm level lawn (no water, hill, landmark or forecourt beside them); a lane lot touching higher ground stays open (keeps the
                       way down for a house up there); a T-junction's footway stops at the corner slabs; with more streets, no car starts on top of another.
  2 空き地に中身    U  open lawn gets a use of its own, never a plant (own random stream, after the whole layout, so nothing else moves):
                       月極駐車場, 自転車置き場, バス停 on the street; 物置 and 物干し in a house's yard; one 児童公園, 空き地 with children (a snowman in winter),
                       one small 祠, a 2×2 広場 (sports ground), two patches of tilled 畑 (bare ridges); the other lots stay open.
                       A tree that main moves off a doorstep never lands on a lot with a use.
  (3 木と草を増やす was dropped at the user's request: no new loose plants.)
  4 1+2             L U
  5 名所を2つ       M  every one-person town gets a second landmark, chosen from the name and birthday (hash, not the town's random stream), suited to the terrain,
                       never the first one's kind, placed across the town from the first. Everything else in the layout is computed as before; at the end the
                       second landmark's plot, its lawn ring and forecourt replace what stood there (and it is dropped when the site would clash with a lake, grove, fall...).
  6 5+2             M U
  7 空き地に中身・作り込み  W  the lots of 2 (same stream, same choice, no 畑 at all), each item built after a real kind (drawer in src/dn7.js):
                       月極駐車場 (asphalt, white stalls, wheel stops, a 月極 sign, 2–3 of the town's cars with gaps), サイクルポート with bicycles,
                       バス停 (pole with the round plate, timetable, small shelter, bench, paved kerb strip), 物干し beside a house (on its lawn, with the grass tufts),
                       児童公園 (街区公園: pipe fence and bollards, swings, slide, sandbox, bench, paving), (no 土管のある空き地 in 7),
                       祠 (stone base, wooden shrine, small torii, 石灯籠, gravel), 運動場 (dirt, white lines, backstop net, low fence).
                       A lot off the street faces the nearest street, so its open side is toward the way in.
                       One 空き地 (open lawn lots joined edge to edge at one level) holds at most one big use (児童公園 or 運動場) and one more item, never within
                       two lots of it; the choice is made again from the same stream under that rule, never with more uses than 2's plain choice.
                       Its parked cars (and the town's trees) need main's fix /home/user/proposals/instcull/fix_instcull.py: apply that first.
  8 1+7             L W
  9 5+7             M W
The comparison page passes page=True: every feature is built in and switched by window.__DNV.
"""
import argparse, hashlib, os, sys

FEAT = {1: 'L', 2: 'U', 4: 'LU', 5: 'M', 6: 'MU', 7: 'W', 8: 'LW', 9: 'MW'}
D = os.path.dirname(os.path.abspath(__file__))
DN7 = open(os.path.join(D, 'src', 'dn7.js'), encoding='utf-8').read()


def edits(variant, page=False):
    F = FEAT.get(variant, '') if not page else 'LUMW'

    def on(k):
        return k in F

    def G(k, code):
        """a piece of code for feature k: gated at run time on the page, included or left out otherwise"""
        if not on(k):
            return ''
        return ("if(DNF('%s')){%s}" % (k, code)) if page else code

    E = []
    # --- the page's switch ------------------------------------------------------------------------------
    if page:
        E.append(("function layout(T){const PV=1;",
                  "/* [density] the comparison page's variant switch */const DNF=k=>(({1:'L',2:'U',4:'LU',5:'M',6:'MU',7:'W',8:'LW',9:'MW'})[window.__DNV|0]||'').includes(k);\n"
                  "function layout(T){const PV=1;"))
    # --- 5: the second landmark ----------------------------------------------------------------------------
    if on('M'):
        E.append(("function layout(T){const PV=1;",
                  "function layout(T){const PV=1;\n" + G('M',
                  "/* [density] 名所を2つ: a one-person town without a second landmark gets one, chosen from its name and birthday (a hash of the town's key, not its random stream):"
                  " never the first one's kind, the lighthouse only by the sea, the hot-spring town only in the mountains */"
                  "if(!T.two&&!T.lm2){const P=[...LM,...LMX].filter(l=>['clock','mill','wheel','torii','hall','school','hospital','light','park','library','temple','fountain','onsen','castle','stadium'].includes(l.k)&&l.k!==T.A.lm.k&&(l.k!=='light'||T.ter==='海辺')&&(l.k!=='onsen'||T.ter==='山あい'));"
                  "T.lm2={...P[hash(T.key+'|lm2')%P.length],dflt:1}}")))
        E.append(("else{const s1=place(T.A.lm.k,cols[0]+2.5,r0-4);/* the second landmark: as far across the town from the first as a site allows */if(T.lm2&&s1)place(T.lm2.k,N-3-s1.i,s1.j>N/2?3:N-5)}",
                  "else{const s1=place(T.A.lm.k,cols[0]+2.5,r0-4);/* the second landmark: as far across the town from the first as a site allows */"
                  "if(T.lm2&&s1){if(T.lm2.dflt){"
                  "/* [density] the default second landmark: its site is found now, the town is put back as it was, the rest of the layout runs as before, and at the end the site takes its cells.\n"
                  "       It must reach a street, stand on the bottom level, keep a row back from the sea (unless a lighthouse or shrine gate) and stand at least 4 cells from the first */"
                  "const S0=all.map(c=>({...c})),n0=lms.length,s2=place(T.lm2.k,N-3-s1.i,s1.j>N/2?3:N-5),S=s2&&s2.o&&s2.o.ref?s2.o.ref.S:2,SQ=s2?sq(S).map(([a,b])=>C[s2.i+a]?.[s2.j+b]):[];"
                  "let sea=false;if(s2&&T.lm2.k!=='light'&&T.lm2.k!=='torii')for(let a=-1;a<=S;a++)for(let b=-1;b<=S;b++)if(C[s2.i+a]?.[s2.j+b]?.t==='sea')sea=true;"
                  "const ok2=!!s2&&lms.length>n0&&!sea&&SQ.every(q=>q&&q.e===1)&&reach(s2.i,s2.j,1,S)&&Math.max(Math.abs(s2.i-s1.i),Math.abs(s2.j-s1.j))>=4;"
                  "if(ok2)DL2={k:lms.pop(),cs:all.map((c,i)=>[c,S0[i],{...c}]).filter(([c,o])=>Object.keys({...c,...o}).some(f=>c[f]!==o[f]))};else if(lms.length>n0)lms.pop();"
                  "all.forEach((c,i)=>{const o=S0[i];Object.keys(c).forEach(f=>{if(!(f in o))delete c[f]});Object.assign(c,o)})}"
                  "else place(T.lm2.k,N-3-s1.i,s1.j>N/2?3:N-5)}}"))
        E.append(("  const lms=[];", "  const lms=[];let DL2=null;"))
        E.append(("}return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};",
                  "}" + G('M',
                  "/* [density] the second landmark takes its cells now, unless a lake, a grove, a flower field, a waterfall, a terraced paddy or the lookout's path has come to use one of them */"
                  "if(DL2&&!DL2.cs.some(([c])=>c.pond||c.bsn||c.wet||c.grv||c.fld||c.fallc||c.lkp||c.tana)){"
                  "DL2.cs.forEach(([c,,a])=>{Object.keys(c).forEach(f=>{if(!(f in a))delete c[f]});Object.assign(c,a)});lms.push(DL2.k)}") +
                  "@@USE@@return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"))
    # --- 1: lanes and fuller frontage ----------------------------------------------------------------------
    if on('L'):
        E.append(("  const roads=all.filter(c=>c.t==='road'||c.t==='bridge');",
                  G('L',
                  "/* [density] 区画道路 (the lanes of a Japanese 住宅地): two lots back from the main street on each side a lane runs off the cross street(s), so the blocks between are two lots deep and every lot fronts a street.\n"
                  "     Laid after the landmarks, only over level open lawn at the bottom level whose four neighbours are level too and hold no water, landmark, forecourt or railway (so a lane meets no retaining wall, river wall or landmark paving, and its free end is an ordinary dead end, never a tunnel); it joins a cross street only where that street's cell is calm the same way */"
                  "{const D4=[[1,0],[-1,0],[0,1],[0,-1]],calm=c=>D4.every(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return !n||!isW(n)&&n.e<=1&&!n.clear&&n.o?.k!=='lm'}),"
                  "okL=c=>!!c&&c.t==='grass'&&c.e===1&&!c.o&&!c.clear&&!c.rail&&calm(c),isR=c=>!!c&&c.t==='road'&&!c.rail&&c.dir==='j'&&calm(c);"
                  "[r0-3,r0+3].forEach(j=>{if(j<1||j>N-2)return;for(let i=0;i<N;){if(!okL(C[i][j])){i++;continue}let e=i;while(e+1<N&&okL(C[e+1][j]))e++;const lo=C[i-1]?.[j],hi=C[e+1]?.[j],tl=isR(lo),th=isR(hi);"
                  "if((tl||th)&&e>i){for(let k=i;k<=e;k++){const c=C[k][j];c.t='road';c.dir='i';c.lane=1}if(tl)lo.dir='x';if(th)hi.dir='x'}i=e+1}})}\n") +
                  "  const roads=all.filter(c=>c.t==='road'||c.t==='bridge');"))
        E.append(("[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(rd(C[c.i+a]?.[c.j+b]))return;box(a?.13:1,.035,a?1:.13,x0+a*.435",
                  "/* [density] a lane's T-junction has a side with no road: its footway stops at the corner slabs instead of running over them */const FW=" + ("DNF('L')?.74:1" if page else ".74") + ";"
                  "[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(rd(C[c.i+a]?.[c.j+b]))return;box(a?.13:FW,.035,a?FW:.13,x0+a*.435"))
        E.append(("const km=ks[k%ks.length],car=cloneM(km);if(!car)continue;",
                  "const sg0=segOf(c,din,choose(c,din)),s0=((k*.37)%1)*sg0.len,p0=sg0.f(s0/sg0.len);"
                  "/* [density] more streets bring more cars: one never starts on top of another */if(" + ("DNF('L')&&" if page else "") + "CARS.some(o=>{const q=o.seg.f(o.s/o.seg.len);return Math.hypot(q[0]-p0[0],q[1]-p0[1])<.5}))continue;"
                  "const km=ks[k%ks.length],car=cloneM(km);if(!car)continue;"))
        E.append(("const cs={car,mats,sc,seg:segOf(c,din,choose(c,din)),s:0};","const cs={car,mats,sc,seg:sg0,s:0};"))
        PB = ("/* [density] lots on a street are built up more fully; a lot on a lane that also touches higher ground stays open, so a house up there keeps its way down */"
              "(D4L.some(([a,b])=>C[c.i+a]?.[c.j+b]?.lane)&&D4L.some(([a,b])=>{const q=C[c.i+a]?.[c.j+b];return q&&q.e>c.e&&!isW(q)})?0:.94)")
        E.append(("const pb=front?.86:0;", "const D4L=[[1,0],[-1,0],[0,1],[0,-1]],pb=front?" + ("(DNF('L')?" + PB + ":.86)" if page else PB) + ":0;"))
    # --- 2: what the open lawn holds (assigned at the end of the layout, own random stream; no plants) ----------------
    use = ''
    if on('U') or on('W'):
        W7 = on('W') and not on('U')
        def P7(w, u):
            """code that differs between 2 (u) and 7 (w): one or the other, or switched at run time on the page"""
            return ("(DNF('W')?%s:%s)" % (w, u)) if page else (w if W7 else u)
        VEG = ("for(let k=0;k<(N>=15?3:2);k++){const sc=new Map(B.filter(fr).map(c=>[c,D4.filter(([a,b])=>{const m=nb(c,a,b);return m&&bare(m)&&fr(m)&&m.e===c.e}).length+q()*.8]));if(!sc.size)break;"
               "const s0=[...sc].sort((p,r)=>r[1]-p[1])[0][0],P=[s0],mx=3+Math.floor(q()*4),d=q()<.5?[1,0]:[0,1];for(let i=0;i<P.length&&P.length<mx;i++)D4.forEach(([a,b])=>{const m=nb(P[i],a,b);if(P.length<mx&&m&&sc.has(m)&&m.e===s0.e&&!P.includes(m))P.push(m)});"
               "P.forEach((c,i)=>{c.use={k:'veg',f:d,sd:Math.floor(q()*1e6),sc:i===0}})}")
        VEG = ("if(!DNF('W')){%s}" % VEG) if page else ('' if W7 else VEG)
        R = W7 or page  # 7's rule: one big use per open area (below)
        HEAD = ("D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=(c,a,b)=>C[c.i+a]?.[c.j+b],"
                "bare=c=>c.t==='grass'&&!c.o&&!c.clear&&!c.flw&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.rail&&!c.railCut&&!c.lkp&&!c.fallc&&!c.fore&&!c.fst&&!c.tana&&!c.sandFore,"
                "rdS=c=>D4.find(([a,b])=>{const n=nb(c,a,b);return n&&n.t==='road'&&!n.rail&&n.e===c.e}),"
                "hS=c=>D4.find(([a,b])=>{const n=nb(c,a,b);return n&&n.o&&n.o.k==='b'}),"
                "nx=(c,k)=>D4.some(([a,b])=>{const n=nb(c,a,b);return n&&n.o&&(n.o.k==='lm'||k&&n.o.k==='b'&&n.o.apt)}),")
        Q0, N0 = "q=rng(T.seed^0xde45),", "n={pk:0,park:0," + ("" if W7 else "kid:0,") + "bike:0,bus:0,hok:0,shed:0},"
        BODY = ("/* one 広場・グラウンド (a sports ground: 2×2 open lots at one level, off the street) */"
                "{const G=[];B.forEach(c=>{const Q=[c,nb(c,1,0),nb(c,0,1),nb(c,1,1)];if(Q.every(m=>m&&bare(m)&&fr(m)&&m.e===c.e))G.push([q(),Q])});if(G.length&&q()<.85){const Q=G.sort((p,r)=>r[0]-p[0])[0][1];"
                + ("if(ok(Q,1))" if R else "") + "Q.forEach((c,i)=>{c.use={k:'gnd',f:" + P7("fw(Q[0])", "[0,1]") + ",sd:Math.floor(q()*1e6),a:i===0}})}}"
                + ("" if not VEG else "/* the 畑 come in two patches (three on a big island) of three to six lots at one level, the ridges all one way, one scarecrow in autumn */" + VEG) +
                "B.forEach(c=>{if(c.use||q()<.3)return;const f=rdS(c),h=hS(c);let k,d=f||" + P7("fw(c)", "[0,1]") + ";"
                "if(c.e>=3){if(n.hok<1&&!nx(c)&&q()<.4)k='hok';else return}"
                "else if(f&&n.pk<4&&q()<.45)k='pk';else if(f&&nx(c,1)&&n.bike<2&&q()<.6)k='bike';else if(f&&!nb(c,...f).lane&&n.bus<1&&q()<.3)k='bus';"
                "else if(h&&n.shed<6&&q()<.5){k='shed';d=h}else if(!h&&n.park<(N>=15?2:1)&&q()<.4)k='park';" + ("" if W7 else "else if(" + ("!DNF('W')&&" if page else "") + "n.kid<2&&q()<.3)k='kid';") + "else if(!nx(c)&&n.hok<1&&q()<.2)k='hok';else return;"
                + ("if(!ok([c],k==='park'))return;" if R else "") + "n[k]++;c.use={k,f:d,sd:Math.floor(q()*1e6)}})")
        FW = "const fw=c=>{let b=null,d=1e9;all.forEach(r=>{if(r.t!=='road')return;const x=Math.abs(r.i-c.i)+Math.abs(r.j-c.j);if(x<d){d=x;b=r}});if(!b)return [0,1];const di=b.i-c.i,dj=b.j-c.j;return Math.abs(di)>=Math.abs(dj)?[Math.sign(di),0]:[0,Math.sign(dj)]};"
        # 7: the selection runs once as in 2 (to count its uses), then again from the same stream under the rule, never placing more than that count
        RULE = ("/* 7: one 空き地 is a patch of open lawn lots joined edge to edge at one level (roads, buildings, landmarks and level steps part them). It holds at most one big use"
                " (a 児童公園 or a 運動場) and at most one more item, never within two lots of the other; what does not fit is tried on later lots, so the uses spread over the town,"
                " and never more of them than the plain choice above would make */"
                "let m=0;pick(()=>++m);B.forEach(c=>{delete c.use});const A=new Map();B.forEach(c=>{if(A.has(c))return;const a={n:0,big:0,u:[]},S=[c];A.set(c,a);"
                "for(let i=0;i<S.length;i++)D4.forEach(([x,y])=>{const o=nb(S[i],x,y);if(o&&bare(o)&&o.e===S[i].e&&!A.has(o)){A.set(o,a);S.push(o)}})});let k=0;"
                "pick((Q,big)=>{const a=A.get(Q[0]);if(k>=m||a.n>=2||big&&a.big||a.u.some(o=>Q.some(c=>Math.max(Math.abs(c.i-o.i),Math.abs(c.j-o.j))<3)))return false;a.n++;a.big+=big;a.u.push(...Q);k++;return true})")
        if not R:
            SEL = "{const " + Q0 + HEAD + N0 + "B=all.filter(bare),fr=c=>!c.use&&c.e<=2&&!rdS(c)&&!hS(c);" + BODY + "}"
        else:
            SEL = ("{const " + HEAD + "B=all.filter(bare),fr=c=>!c.use&&c.e<=2&&!rdS(c)&&!hS(c);" + FW +
                   "const pick=ok=>{const " + Q0 + N0[:-1] + ";" + BODY + "};" +
                   ("if(DNF('W')){" + RULE + "}else pick(()=>true)" if page else RULE) + "}")
        use = (lambda code: ("if(DNF('U')||DNF('W')){%s}" % code) if page else code)(
               "/* [density] 空き地に中身: open lawn gets a use of its own, never a plant (own random stream, after every other step of the layout, so nothing else in the town moves).\n"
               "     On the street at its level: a 月極駐車場 (up to 3), a 自転車置き場 beside flats (up to 2), one バス停 on a through street; beside a house its yard (" + ("物干し" if W7 else "物置 and 物干し" + ("; in 7 only the 物干し" if page else "")) + ");\n"
               "     inside the blocks one 広場 (a 2×2 sports ground)" + ("" if W7 else ", two patches of tilled 畑 (bare ridges)" + (" (not in 7)" if page else "")) + ", one 児童公園 (two on a big island)" + ("" if W7 else ", up to two 空き地 with children" + (" (not in 7)" if page else "")) + ", one small 祠 (also on the mountain); the other lots stay open"
               + ("" if not (W7 or page) else ". In 7 a lot off the street faces the nearest street (its path)") + " */"
               + SEL)
        if on('M'):
            E = [(x, y.replace('@@USE@@', use)) for x, y in E]
        else:
            E.append(("}return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};",
                      "}" + use + "return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"))
        draw = []
        draw.append("/* [density] what open lawn holds (see layout): drawn in its cell, in the lot's own frame (t toward its street, or toward the house for a yard; s across); nothing is built on the lawn a door opens onto */"
                    "const DNDOOR=new Set();L.all.forEach(h=>{if(h.o?.k!=='b')return;const [a,b]=doorOf(h),n=C[h.i+a]?.[h.j+b];if(n)DNDOOR.add(n)});"
                    "L.all.forEach(c=>{if(c.use?.k!=='gnd'||!c.use.a)return;const Q=[c,C[c.i+1]?.[c.j],C[c.i]?.[c.j+1],C[c.i+1]?.[c.j+1]];/* the ground covers four lots: none of them may hold a door's way or the top or foot of steps */if(Q.some(m=>DNDOOR.has(m)||LSTAIR.some(({c:u,a,b})=>u===m||u.i+a===m.i&&u.j+b===m.j)))Q.forEach(m=>DNDOOR.add(m))});"
                    )
        U2 = ("/* [density] 2: the first, plainer drawer */const dnDraw2=(c,x0,ty,z0)=>{const u=c.use;if(!u)return false;if(DNDOOR.has(c)){c.useOff=1;return false}"
                    "const [fa,fb]=u.f,ry=Math.atan2(fa,fb),q=rng(u.sd),S=T.season,"
                    "at=(g,s,y,t,r=0)=>{if(r)g.rotateY(r);g.rotateY(ry);g.translate(x0+fb*s+fa*t,ty+y,z0-fa*s+fb*t);return g},"
                    "Bx=(w,h,d,s,y,t,col,cast=true)=>put(at(new THREE.BoxGeometry(w,h,d).translate(0,h/2,0),s,y,t),col,{},cast),"
                    "Cy=(r,h,n,s,y,t,col,cast=true)=>put(at(new THREE.CylinderGeometry(r,r,h,n).translate(0,h/2,0),s,y,t),col,{},cast),"
                    "Sp=(r,s,y,t,col)=>put(at(SPH(r,8,6),s,y,t),col),"
                    "/* a child (the town's figures at .62 scale) and a bench, merged into the town's own buckets */"
                    "kid=(s,t,r,col)=>{const k=.62;[-1,1].forEach(e=>put(at(new THREE.CylinderGeometry(.011*k,.012*k,.05*k,6).translate(e*.014*k,.025*k,0),s,0,t,r),mix(col,'#2b2e36',.55)));"
                    "put(at(new THREE.CapsuleGeometry(.033*k,.045*k,3,8).translate(0,.085*k,0),s,0,t,r),col);put(at(SPH(.032*k,10,8).translate(0,.168*k,0),s,0,t,r),'#f1c9a5')},"
                    "bench=(s,t,y=0)=>{[-1,1].forEach(e=>Bx(.015,.05,.045,s+e*.06,y,t,'#8a6a45',false));Bx(.16,.015,.05,s,y+.05,t,'#b07a4a')};"
                    "if(u.k==='pk'){/* 月極駐車場: an asphalt pad, three stalls marked in white with wheel stops, the cars parked nose to the street */"
                    "Bx(.8,.012,.8,0,0,0,'#74787e',false);[-.39,-.13,.13,.39].forEach(s=>Bx(.015,.005,.42,s,.012,-.15,'#f2f2ee',false));"
                    "[-.26,0,.26].forEach(s=>{Bx(.1,.018,.025,s,.012,-.33,'#c9c6bf',false);if(q()<.65)inst(q()<.5?'car_sedan':'car_hatchback',x0+fb*s+fa*-.12,ty+.012,z0-fa*s+fb*-.12,ry+(q()-.5)*.06,.38)});return true}"
                    "if(u.k==='gnd'){/* 広場: one soil ground over the four lots, its lines in white, a backstop (バックネット) in one corner and a small goal at the far end; drawn from its first lot */if(!u.a)return true;"
                    "const X=x0+.5,Z=z0+.5;box(1.9,.012,1.9,X,ty,Z,'#d4b98c',{},0,false);[[1.612,.012,0,-.8],[1.612,.012,0,.8],[.012,1.588,-.8,0],[.012,1.588,.8,0]].forEach(([w,d,x,z])=>box(w,.004,d,X+x,ty+.012,Z+z,'#f4f2ea',{},0,false));"
                    "[[-.88,-.6],[-.88,-.88],[-.6,-.88]].forEach(([x,z])=>cyl(.01,.01,.4,6,X+x,ty+.012,Z+z,'#8a8f96'));[.12,.24,.36].forEach(y=>{box(.012,.012,.28,X-.88,ty+.012+y,Z-.74,'#8a8f96');box(.28,.012,.012,X-.74,ty+.028+y,Z-.88,'#8a8f96')});"
                    "[-1,1].forEach(e=>cyl(.008,.008,.16,6,X+.78,ty+.012,Z+e*.16,'#ffffff'));box(.02,.016,.34,X+.78,ty+.012+.16,Z,'#ffffff');return true}"
                    "if(u.k==='veg'){/* 畑: a tilled bed of soil in four ridges (畝), nothing growing; the beds of a patch meet across a narrow edge; the patch's scarecrow in autumn */"
                    "Bx(.9,.02,.9,0,0,0,'#8a6142',false);[-.3,-.1,.1,.3].forEach(s=>Bx(.12,.03,.86,s,.02,0,'#7b5236',false));"
                    "if(S==='秋'&&u.sc){Cy(.006,.2,5,0,.02,-.3,'#8a6a45');Bx(.16,.016,.016,0,.15,-.3,'#8a6a45');Bx(.05,.06,.03,0,.1,-.3,'#3f86c9');Sp(.025,0,.2,-.3,'#e8d6a0');put(at(new THREE.ConeGeometry(.045,.03,8).translate(0,.015,0),0,.215,-.3),'#d8b060')}return true}"
                    "if(u.k==='park'){/* 児童公園: a soil ground, a swing, a slide, a sandbox and a bench */"
                    "Bx(.8,.01,.8,0,0,0,'#d8c49c',false);const g=.01;"
                    "[-.33,-.03].forEach(s=>Cy(.012,.262,6,s,g,-.2,'#e0402f'));Bx(.34,.025,.03,-.18,g+.25,-.2,'#e0402f');"
                    "[-.24,-.12].forEach(s=>{Bx(.06,.01,.04,s,g+.07,-.2,'#f2c230',false);[-1,1].forEach(e=>Cy(.003,.18,4,s+e*.025,g+.08,-.2,'#8a8f96',false))});"
                    "[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>Cy(.008,.16,5,.22+a*.05,g,-.25+b*.05,'#3f86c9',false));Bx(.12,.02,.12,.22,g+.16,-.25,'#f2c230');"
                    "[.04,.09,.14].forEach(y=>Bx(.09,.01,.012,.22,g+y,-.3,'#3f86c9',false));"
                    "{const L=Math.hypot(.34,.17),a=Math.atan2(.17,.34),r=new THREE.BoxGeometry(.1,.015,L).rotateX(a).translate(0,.17/2+.006,0);put(at(r,.22,g,-.02),'#e0402f')}"
                    "[.2-.12+.0125,.2+.12-.0125].forEach(t=>Bx(.24,.04,.025,-.18,g,t,'#b07a4a',false));[-.3+.0125,-.06-.0125].forEach(s=>Bx(.025,.04,.19,s,g,.2,'#b07a4a',false));Bx(.19,.025,.19,-.18,g,.2,'#e8d6a0',false);"
                    "bench(.22,.3,g);return true}"
                    "if(u.k==='kid'){/* 空き地: children playing ball, a bench at the back; in winter a snowman */"
                    "const C2=['#ff5a3c','#2b8a6e','#e8a33b','#3f86c9'],c1=C2[Math.floor(q()*4)];kid(-.13,.02,Math.PI/2,c1);bench(.22,-.3);"
                    "if(winter){Sp(.065,.12,.06,-.04,'#f6f9fc');Sp(.045,.12,.165,-.04,'#f6f9fc');put(at(new THREE.ConeGeometry(.01,.04,6).rotateX(Math.PI/2).translate(0,.17,.05),.12,0,-.04),'#ff922b')}"
                    "else{kid(.15,-.06,-Math.PI/2,C2[(C2.indexOf(c1)+1+Math.floor(q()*3))%4]);Sp(.022,.02,.022,-.02,'#ff5a3c')}return true}"
                    "if(u.k==='shed'){/* the house's yard (t toward the house): a steel 物置 in the far corner and a 物干し with the washing out (none in winter) */"
                    "const e=q()<.5?-1:1;Bx(.26,.2,.18,e*.2,0,-.26,'#dcd6c6');Bx(.29,.014,.22,e*.2,.2,-.26,'#8a8f96');"
                    "[-.06,.06].forEach(x=>Bx(.11,.16,.004,e*.2+x,.02,-.26+.092,'#c9c3b2',false));"
                    "[-1,1].forEach(k=>{Cy(.007,.2,5,-e*.05+k*.17,0,.06,'#b9bec4');Bx(.02,.012,.08,-e*.05+k*.17,.195,.06,'#b9bec4')});put(at(new THREE.CylinderGeometry(.004,.004,.34,6).rotateZ(Math.PI/2).translate(0,.18,0),-e*.05,0,.06),'#b9bec4',{},false);"
                    "if(!winter)[-.1,0,.1].forEach((x,k)=>Bx(.06,.07,.004,-e*.05+x,.11,.06,['#ffffff','#f2c230','#ff9ec4'][k],false));return true}"
                    "if(u.k==='bike'){/* 自転車置き場 by the flats: a pad under a light roof on four posts, bicycles in a row */"
                    "Bx(.72,.01,.42,0,0,.12,'#c9c6bf',false);[[-1,-1],[1,-1],[-1,1],[1,1]].forEach(([a,b])=>Cy(.01,.25,6,a*.33,.01,.12+b*.18,'#9aa3ab'));Bx(.74,.015,.44,0,.26,.12,'#9aa3ab');"
                    "[-.21,-.07,.07,.21].forEach(s=>{if(q()<.2)return;const col=['#e0402f','#3f86c9','#2b8a6e','#e8e8e8'][Math.floor(q()*4)];[-1,1].forEach(b=>put(at(new THREE.TorusGeometry(.026,.004,6,12).rotateY(Math.PI/2).translate(0,.03,b*.042),s,.01,.12),'#2b2e36'));"
                    "Bx(.02,.008,.08,s,.045,.12,col,false);Bx(.014,.026,.008,s,.049,.1,col,false);Bx(.03,.008,.03,s,.075,.1,'#2b2e36',false);Bx(.014,.026,.008,s,.049,.16,col,false);Bx(.05,.008,.008,s,.075,.16,'#2b2e36',false)});return true}"
                    "if(u.k==='bus'){/* バス停 on the street: the stop's pole and round sign at the kerb, a bench under a small shelter */"
                    "Cy(.008,.3,6,-.3,0,.36,'#8a8f96');put(at(new THREE.CylinderGeometry(.05,.05,.012,16).rotateX(Math.PI/2).translate(0,.3,0),-.3,0,.36),'#e8a33b');"
                    "bench(.05,.3);[-1,1].forEach(e=>Cy(.008,.26,6,.05+e*.16,0,.2,'#9aa3ab'));Bx(.4,.012,.2,.05,.26,.27,'#9aa3ab');Bx(.38,.16,.006,.05,.08,.2,'#d6e6ee',false);"
                    "kid(-.15,.33,0,'#7a8a9a');return true}"
                    "if(u.k==='hok'){/* 祠: a small wooden shrine on a stone base under a gable roof, a little red torii before it, stepping stones */"
                    "Bx(.22,.05,.2,0,0,-.08,'#b8b2a6');Bx(.12,.1,.1,0,.05,-.09,'#b07a4a');put(at(prism(.17,.15,.05).rotateY(Math.PI/2),0,.15,-.09),'#6b5446');"
                    "[-1,1].forEach(e=>Cy(.008,.14,6,e*.06,0,.14,'#d9442f'));Bx(.18,.015,.02,0,.14,.14,'#d9442f');Bx(.12,.01,.02,0,.11,.14,'#d9442f');"
                    "[.24,.34].forEach(t=>Bx(.07,.012,.06,0,0,t,'#b8b2a6',false));return true}"
              "return false};\n")
        if page:
            draw += [U2, DN7.replace('@@NAME@@', 'dnDraw7'), "const dnDraw=(c,x0,ty,z0)=>(DNF('W')?dnDraw7:dnDraw2)(c,x0,ty,z0);\n"]
        else:
            draw.append(DN7.replace('@@NAME@@', 'dnDraw') if W7 else U2.replace('const dnDraw2=', 'const dnDraw=').replace('/* [density] 2: the first, plainer drawer */', ''))
        if W7 or page:
            draw.append("/* the lawn's two tufts each take a pair of draws (x, then z) at x0-.35+u*.7, z0-.35+v*.7: on a lot with a keep-out test, a pair that would put a tuft in it is drawn again */"
                        "let DK=null;const dnTuftQ=(dk,q0,x0,z0)=>{let v=null;return ()=>{if(v!==null){const r=v;v=null;return r}let a,b,g=0;do{a=q0();b=q0()}while(dk(x0-.35+a*.7,z0-.35+b*.7)&&++g<40);v=b;return a}};\n")
        E.append(("    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);",
                  "    " + "".join(draw) + "    for(const c of L.all){yield;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c);"))
        E.append(("const spot=c=>{if(isW(c)||c.t!=='grass'||c.o||",
                  "const spot=c=>{if(isW(c)||c.t!=='grass'||c.o||c.use/* [density] a lot with a use of its own takes no moved tree */||"))
        # the lawn's tufts: only the head of main's line is the anchor, so the edit holds whether the tuft loop is main's own or plots v5's (which rewrites the loop)
        E.append(("if(!winter){/* in winter the snow covers the grass */const q=rng(c.i*131+c.j*7+1);",
                  ("/* [density] a drawer returns true (the lot is its own), false (plain lawn) or a keep-out test (lawn whose tufts stay clear of what it drew) */"
                   "if((DK=dnDraw(c,x0,ty,z0))!==true&&!winter){/* in winter the snow covers the grass */const q=DK?dnTuftQ(DK,rng(c.i*131+c.j*7+1),x0,z0):rng(c.i*131+c.j*7+1);")
                  if W7 or page else
                  "if(!dnDraw(c,x0,ty,z0)&&!winter){/* in winter the snow covers the grass */const q=rng(c.i*131+c.j*7+1);"))
    else:
        E = [(a, b.replace('@@USE@@', '')) for a, b in E]
    # merge edits that share an anchor (the page's switch and the second landmark both sit before layout())
    out, seen = [], {}
    for a, b in E:
        if a in seen:
            i = seen[a]
            out[i] = (a, out[i][1].replace(a, b))
        else:
            seen[a] = len(out)
            out.append((a, b))
    return out


def apply(t, variant, page=False):
    for a, b in edits(variant, page):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor occurs %d times: %s' % (n, a[:100]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, default=4)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('source', a.src, hashlib.md5(src.encode('utf-8')).hexdigest())
    if a.check:
        bad = 0
        for v in sorted(FEAT):
            for x, _ in edits(v):
                n = src.count(x)
                if n != 1:
                    bad += 1
                    print('variant %d: anchor occurs %d times: %s' % (v, n, x[:90]))
        for x, _ in edits(0, page=True):
            if src.count(x) != 1:
                bad += 1
                print('page: anchor occurs %d times: %s' % (src.count(x), x[:90]))
        print('check', 'ok' if not bad else 'FAILED')
        sys.exit(1 if bad else 0)
    if a.variant not in FEAT:
        raise SystemExit('--variant must be one of %s' % sorted(FEAT))
    if not a.out:
        raise SystemExit('-o out.html is required')
    if os.path.realpath(a.out).startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write into the main app folder')
    out = apply(src, a.variant)
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, FEAT[a.variant], 'written', a.out, hashlib.md5(out.encode('utf-8')).hexdigest())

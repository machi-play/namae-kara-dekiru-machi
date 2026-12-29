#!/usr/bin/env python3
"""[lookout] a new landmark 展望台・見晴らし公園 (key 'lookout'): a hilltop lookout park, the one landmark that stands on a high level.

  python3 fix_lookout.py --variant N [--fallback tower|hill] [--hillrow oka|all] --src IN -o OUT    write the patched app
  python3 fix_lookout.py --check [--src IN]                                                       only verify every anchor is found exactly once

  --variant 1  木の展望デッキと東屋   (deck railed on 3 sides, benches, coin telescope, rest house)
  --variant 2  見晴らし広場           (stone parapet + railing, 方位盤, benches, rose beds, pergola)
  --variant 3  八角形の展望塔         (two-storey timber tower with a railed gallery)
  --fallback   a name that gives the lookout in a town with no hill: 'tower' (default) the 展望タワー instead;
               'hill' the town becomes 丘の上 when no character names its terrain (else the tower).
               A hill town with no room on a high level always gets the tower.
  --hillrow    which characters of the 丘の上 row also give the lookout: 'oka' (default) 丘・岡・台 only; 'all' the whole meaning row (the romaji and radical rows are left as they are)

Writing to the main app (/home/user/name-town/index.html) is refused. Every replacement is exact-once.
"""
import argparse, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
NEW = open(os.path.join(D, 'lookout_new.js'), encoding='utf-8').read()

LAYOUT = r"""  /* [lookout] 展望台・見晴らし公園, the one landmark that stands high: its 2×2 site is open lawn on the town's top level (3 or higher; the highest that has room), and a footpath of paving stones
     runs from its gate down to a street, over open lawn, one level at a time by a broad flight of steps and down the retaining wall to the pavement by the wall flight (as the zoo's footpath).
     The cheapest way wins (a plot 1, a flight 3, a turn .3, the wall flight 3 and 1 a level more); among sites, the cheapest way less a little for each open drop round the site (the view).
     The plots of the way are kept clear, so nothing is built on them; the view (lv, in the landmark's frame) is the side with the most drop, never the gate's */
  const lkPlace=()=>{const D4=[[0,1],[1,0],[-1,0],[0,-1]],R4=[0,Math.PI/2,-Math.PI/2,Math.PI],pass=c=>!!c&&c.t==='grass'&&!c.o&&!c.clear&&!c.rail,top=Math.max(...all.map(c=>isW(c)?0:c.e));
    for(let lv=top;lv>=3;lv--){let best=null;
      all.forEach(c=>{const i0=c.i,j0=c.j,cs=sq(2).map(([a,b])=>C[i0+a]?.[j0+b]);if(cs.some(q=>!pass(q)||q.e!==lv))return;const IN=new Set(cs),at=([a,b],k)=>C[a>0?i0+2:a<0?i0-1:i0+k]?.[b>0?j0+2:b<0?j0-1:j0+k];
        const vw=D4.map(d=>[0,1].reduce((n,k)=>{const q=at(d,k);return n+(!q||isW(q)||q.e<lv?1:0)},0)),drop=vw.reduce((s,v)=>s+v,0);
        D4.forEach((d,f)=>[0,1].forEach(k=>{const st=at(d,k);if(!pass(st)||st.e!==lv)return;
          const K=(c,d,dn)=>((c.i*N+c.j)*4+d)*2+(dn?1:0),dist=new Map(),prev=new Map(),Q=[];let end=null;
          const push=(c,d,dn,co,pk)=>{const k=K(c,d,dn);if(dist.has(k)&&dist.get(k)<=co)return;dist.set(k,co);prev.set(k,[pk,c]);Q.push([co,c,d,dn,k])};push(st,f,false,0,null);
          while(Q.length){let bi=0;Q.forEach((q,i)=>{if(q[0]<Q[bi][0])bi=i});const [co,c,d,dn,k]=Q.splice(bi,1)[0];if(dist.get(k)<co)continue;if(end&&co>=end.co)break;
            D4.forEach(([a,b],nd)=>{const n=C[c.i+a]?.[c.j+b];if(!n||IN.has(n))return;const de=c.e-n.e;
              if(n.t==='road'&&!n.rail&&(n.dir==='i'?b:n.dir==='j'?a:0)&&de>=0&&de<=2){const tc=co+.5+(de?2+de:0);if(!end||tc<end.co)end={co:tc,k,a,b};return}
              if(!pass(n)||Math.abs(de)>1||de<0&&dn&&nd!==d)return;push(n,nd,de>0,co+1+(de?3:0)+(nd!==d?.3:0),k)})}
          if(!end)return;const sc=end.co-drop*.25;if(best&&sc>=best.sc)return;const P=[];for(let q=end.k;q!=null;){const [pk,c]=prev.get(q);P.unshift(c);q=pk}best={sc,i0,j0,f,P,end,vw}}))});
      if(!best)continue;const {i0,j0,f,P,end,vw}=best,r=R4[f],cr=Math.round(Math.cos(r)),sr=Math.round(Math.sin(r)),vs=[0,1,2,3].filter(q=>q!==f).sort((p,q)=>vw[q]-vw[p]||p-q)[0],[va,vb]=D4[vs];
      const ref={lm:'lookout',gi:i0+1,gj:j0+1,n:0,S:2,i0,j0,lf:r,lgu:(P[0].i-i0-.5)*cr-(P[0].j-j0-.5)*sr,lv:[va*cr-vb*sr,va*sr+vb*cr],lp:P.map(c=>[c.i,c.j]),le:[end.a,end.b]};
      sq(2).forEach(([a,b])=>{const q=C[i0+a][j0+b];q.g0=q.t;q.t='plaza';q.clear=true;q.o={k:'lm',ref}});
      for(let a=-1;a<=2;a++)for(let b=-1;b<=2;b++){const q=C[i0+a]?.[j0+b];if(q&&q.t!=='road'&&q.t!=='bridge')q.clear=true}
      P.forEach(q=>{q.clear=true;q.lkp=1});lms.push('lookout');return C[i0][j0]}
    return null};
  function place(k,pi,pj,side){
    /* [lookout] the lookout goes high, or stands down as the observation tower (never twice) */if(k==='lookout'){const s=lkPlace();if(s)return s;k='tower'}if(lms.includes(k))return null;
    let best=null,bd=1e9;"""

FIXUP = ("if(T.lm2&&s1)place(T.lm2.k,N-3-s1.i,s1.j>N/2?3:N-5)}\n"
         "  /* [lookout] a lookout that found no room up high is the observation tower in the town's story too */\n"
         "  if(!lms.includes('lookout')){const TW=LMX.find(l=>l.k==='tower'),sw=p=>p&&p.lm.k==='lookout'?{...p,lm:TW}:p;T.A=sw(T.A);T.B=sw(T.B);if(T.lm2&&T.lm2.k==='lookout')T.lm2=T.A.lm.k==='tower'?null:TW}")

MKTOWN = ("  /* [lookout] 展望台・見晴らし公園 stands on a hill's top level: a name that asks for it in a town with no hill gets the observation tower instead (LKOPT.fb 'tower'),\n"
          "     or, when no character names the terrain, the hill along with it ('hill'); a hill town with no room up high gets the tower too (in layout) */\n"
          "  if(ter!=='丘の上'&&[A,B].some(p=>p&&p.lm.k==='lookout')){if(LKOPT.fb==='hill'&&!first(all,'ter'))ter='丘の上';else{const TW=LMX.find(l=>l.k==='tower'),sw=p=>p&&p.lm.k==='lookout'?{...p,lm:TW}:p;A=sw(A);B=sw(B)}}\n")

LM2 = "  let lm2=!two&&A.lm2&&A.lm2.k!==A.lm.k&&!(A.lm2.k==='light'&&ter!=='海辺')?A.lm2:null;"


def edits(variant, fallback='tower', page=False):
    """(anchor, replacement) pairs. page=True: options read from window.__LKOPT at build time (the comparison page)."""
    opt = ("const LKOPT=new Proxy({},{get:(o,k)=>(window.__LKOPT||{v:1,fb:'tower'})[k]});/* [lookout] page: the variant and the fallback are chosen on the page */\n" if page else
           "const LKOPT={v:%d,fb:'%s'};/* [lookout] the lookout park's design (1 deck and rest house, 2 terrace with parapet and orientation table, 3 octagonal timber tower); where a name asks for it in a town with no hill: 'tower' the 展望タワー, 'hill' the town on a hill */\n" % (variant, fallback))
    return [
        ("{k:'onsen',n:'温泉街'}];", "{k:'onsen',n:'温泉街'},{k:'lookout',n:'見晴らし公園'}];"),
        ("const LM=[{k:'light'", opt + "const LM=[{k:'light'"),
        # the kanji: 眺・望・景 leave the tower's row for the lookout's, with 見・視 (unused till now); the tower keeps the rest. Readings のぞみ・ながめ (3 kana: matched anywhere in a kana name; no other row has them)
        ("['塔眺景観丈望銀瞳双立摩二','','','展望タワー',{lm:'tower'}],",
         "['塔観丈銀瞳双立摩二','','','展望タワー',{lm:'tower'}],\n ['眺望景見視','のぞみ,ながめ','','見晴らし公園の展望台',{lm:'lookout'}],"),
        ("['','','tower,view','展望タワー',{lm:'tower'}],", "['','','tower','展望タワー',{lm:'tower'}],\n ['','','view','見晴らし公園の展望台',{lm:'lookout'}],"),
        ("  const fx=new Set();all.forEach(h=>(h.e[4].fx||[]).forEach(f=>fx.add(f)));", MKTOWN + "  const fx=new Set();all.forEach(h=>(h.e[4].fx||[]).forEach(f=>fx.add(f)));"),
        (LM2, LM2 + "if(lm2&&lm2.k==='lookout'&&ter!=='丘の上')lm2=A.lm.k==='tower'?null:LMX.find(l=>l.k==='tower');"),
        ("  function place(k,pi,pj,side){\n    let best=null,bd=1e9;", LAYOUT),
        ("if(T.lm2&&s1)place(T.lm2.k,N-3-s1.i,s1.j>N/2?3:N-5)}", FIXUP),
        # a station's line stops short of the lookout's footpath
        ("if(q.t==='sea'||q.t==='plaza'||q.t==='bridge'||q.o?.k==='lm'){end='buffer';break}", "if(q.t==='sea'||q.t==='plaza'||q.t==='bridge'||q.o?.k==='lm'||q.lkp){end='buffer';break}"),
        # the lookout faces its own footpath (no street near it)
        ("function faceOf(gi,gj,loose,S=2){", "function faceOf(gi,gj,loose,S=2){{const R=C[gi-1]?.[gj-1]?.o?.ref;if(R&&R.lp)return {r:R.lf,d:0}}/* [lookout] it faces its footpath */"),
        # the footpath: the zoo's (ZPATH), on the way laid out with the site
        ("if(!R||R.lm!=='zoo'||(R.S||2)!==3||seen.has(R))return;seen.add(R);const fo=faceOf(R.gi,R.gj,false,3);if(fo.d)return;",
         "if(!R||!(R.lm==='zoo'&&(R.S||2)===3||R.lp)||seen.has(R))return;seen.add(R);const fo=faceOf(R.gi,R.gj,false,R.S||2);if(fo.d)return;"),
        ("st=C[i0+1+fa*2]?.[j0+1+fb*2];", "st=R.lp?C[R.lp[0][0]][R.lp[0][1]]:C[i0+1+fa*2]?.[j0+1+fb*2];"),
        ("push(st,D4.findIndex(([a,b])=>a===fa&&b===fb),false,0,null);",
         "if(R.lp)/* [lookout] its way was laid out with the site */best={P:R.lp.map(([i,j])=>C[i][j]),a:R.le[0],b:R.le[1]};else push(st,D4.findIndex(([a,b])=>a===fa&&b===fb),false,0,null);"),
        ("if(!best)return;const P=[];for(let k=best.k;k!=null;){const [pk,c]=prev.get(k);P.unshift(c);k=pk}",
         "if(!best)return;const P=best.P||[];if(best.P){const E=P[P.length-1];best.dh=topY(E)-topY(C[E.i+best.a][E.j+best.b])}else for(let k=best.k;k!=null;){const [pk,c]=prev.get(k);P.unshift(c);k=pk}"),
        ("if(['park','stage','stadium','tower','fountain','library','newtown','heart','castle','zoo','temple','station','arcade','onsen'].includes(k))",
         "if(['park','stage','stadium','tower','fountain','library','newtown','heart','castle','zoo','temple','station','arcade','onsen','lookout'].includes(k))"),
        ("      else if(k==='fountain'){", NEW + "      else if(k==='fountain'){"),
    ]


HILL_RE = re.compile(r"\['([^']*)','おか,りく,のはら','','見晴らしのいい丘',\{ter:'丘の上'\}\],")
OKA = '丘岡台斜'


def rows(src, hillrow='oka'):
    """The 丘・岡・台 row (found by its readings, whatever characters other scripts have put in it): its 丘・岡・台 (and 斜, taken from whichever hill row holds it,
    e.g. the 意味 row where fix_kanji.py puts it) become the lookout's hill row; with hillrow 'all' the whole row gives the lookout. Exact-once: the row must occur once."""
    m = HILL_RE.findall(src)
    if len(m) != 1:
        raise SystemExit('the 丘・岡・台 row (readings おか,りく,のはら) found %d times (need exactly 1)' % len(m))
    chars = m[0]
    old = "['%s','おか,りく,のはら','','見晴らしのいい丘',{ter:'丘の上'}]," % chars
    if '斜' not in chars:  # 斜 from another 見晴らしのいい丘 row (fix_kanji.py puts it in the 意味 row), or added here
        rs = re.findall(r"\['([^']*斜[^']*)','意味','見晴らしのいい丘',\{ter:'丘の上'\}\],", src)
        if len(rs) > 1:
            raise SystemExit('斜 found in %d hill rows' % len(rs))
        if rs:
            o2 = "['%s','意味','見晴らしのいい丘',{ter:'丘の上'}]," % rs[0]
            src = src.replace(o2, "['%s','意味','見晴らしのいい丘',{ter:'丘の上'}]," % rs[0].replace('斜', '')) if rs[0] != '斜' else src.replace(o2 + '\n', '')
        chars += '斜'
    if hillrow == 'all':
        new = "['%s','おか,りく,のはら','','見晴らしのいい丘と展望台',{ter:'丘の上',lm:'lookout'}]," % chars
    else:
        lk = ''.join(c for c in chars if c in OKA); rest = ''.join(c for c in chars if c not in OKA)
        new = "['%s','おか','','見晴らしのいい丘と展望台',{ter:'丘の上',lm:'lookout'}],\n ['%s','りく,のはら','','見晴らしのいい丘',{ter:'丘の上'}]," % (lk, rest)
    return src.replace(old, new)


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[1, 2, 3])
    ap.add_argument('--fallback', choices=['tower', 'hill'], default='tower')
    ap.add_argument('--hillrow', choices=['oka', 'all'], default='oka')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for k, (anc, _) in enumerate(edits(1)):
            n = src.count(anc)
            print('%2d %d  %s' % (k, n, anc[:70].replace('\n', ' ')))
            bad += n != 1
        n = len(HILL_RE.findall(src))
        print('   %d  the 丘・岡・台 row (by its readings おか,りく,のはら)' % n)
        bad += n != 1
        print('check:', 'ok' if not bad else '%d anchor(s) not found exactly once' % bad)
        sys.exit(1 if bad else 0)
    if not a.variant or not a.out:
        ap.error('--variant and -o are required (or use --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app; write a copy with -o and let the merge agent apply it')
    out = rows(apply(src, edits(a.variant, a.fallback)), a.hillrow)
    open(a.out, 'w', encoding='utf-8').write(out)
    print('wrote', a.out, 'variant', a.variant, 'fallback', a.fallback, 'hillrow', a.hillrow)


if __name__ == '__main__':
    main()

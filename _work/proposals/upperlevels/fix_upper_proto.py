# fix_upper.py SRC DST [--variant 1] [--check]   prototype: 段々の住宅地 (houses on upper hill terraces, own random stream)
import sys
a=sys.argv[1:];chk='--check' in a;v=int(a[a.index('--variant')+1]) if '--variant' in a else 1
P=[x for x in a if not x.startswith('--') and not (a.index(x)>0 and a[a.index(x)-1]=='--variant')]
src=P[0];t=open(src,encoding='utf-8').read()
OLD="  const wf=fall?wfPlan(C,N,fall):null;\n"
NEW=OLD+r"""  /* 段々の住宅地: on a hill town the upper terraces are lived on too. A lawn plot at the edge of a terrace, over open ground one level lower, gets a house facing the drop
     (a flight of steps joins the levels, as everywhere two levels both have buildings); never two side by side along the edge, so the face keeps room for that flight. Own random stream: the rest of the town is unchanged */
  if(T.ter==='丘の上'&&!T.fx.has('forest')){const q=rng(T.seed^0x7e2a5),D4=[[1,0],[-1,0],[0,1],[0,-1]],free=c=>c&&c.t==='grass'&&!c.clear&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.fallc&&!c.rail&&(!c.o||c.o.k==='t');
    all.filter(c=>c.e>=2&&free(c)&&!D4.some(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return n&&(n.t==='road'||n.t==='bridge'||n.o?.k==='b'||n.o?.k==='lm')})).forEach(c=>{
      const dn=D4.find(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return free(n)&&n.e===c.e-1&&!n.o});if(!dn||q()>.55)return;
      c.o={k:'b',apt:false,fl:1+(q()<.3?1:0),ridge:dn[0]?'j':'i',wall:pick(q,T.pal.w),roof:pick(q,T.pal.r),a:.3+q()*.07,b:.3+q()*.07,ws:Math.floor(q()*1e9),lv,chim:false,shop:false,aw:'#ff5a3c'};delete c.flw})}
"""
assert t.count(OLD)==1,('anchor',t.count(OLD))
if chk: print('check ok');sys.exit()
open(P[1],'w',encoding='utf-8').write(t.replace(OLD,NEW));print('ok variant',v)

# sim build: current main (work/main2.html) + every part in page form (flags window.__LRV / __LRT / __LRW) + wait-reason marks for the crossing log, then the harness hooks
import sys
sys.path.insert(0, '/home/user/proposals/later_rail')
import fix_later_rail as F
D = '/home/user/proposals/later_rail/work/'
t = open(D + 'main2.html', encoding='utf-8').read()
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(page=True): rep(a, b)
rep("CARS.forEach((c,a)=>{if(c.rev)return;const b=blk[a];if(b>=0&&!(blk[b]===a&&a<b))return;const sg=c.seg;",
    "CARS.forEach((c,a)=>{c.why='';{const s0=c.seg,n0=!s0.kind&&link(s0.c,s0.dout)&&nb(s0.c,s0.dout);c.xq=n0&&n0.rail&&n0.t==='road'?n0:null}if(c.rev){c.why='rev';return}const b=blk[a];if(b>=0&&!(blk[b]===a&&a<b)){c.why='blk';return}const sg=c.seg;")
rep("&&c.s<sg.len-.47)return;", "&&c.s<sg.len-.47){c.why='sig';return}")
rep("if(n.xw||window.__LRT&&n.xta<(sg.len-c.s+.79)/.00034+400)return;", "if(n.xw||window.__LRT&&n.xta<(sg.len-c.s+.79)/.00034+400){c.why=n.xw?'xw':'xta';return}")
rep("o.mv&&!o.rev?.62:.95))))return}}", "o.mv&&!o.rev?.62:.95)))){c.why='room';return}}}")
rep("&&!o.seg.kind))return}}", "&&!o.seg.kind)){c.why='dead';return}}}")
rep("(o.seg.din===sg.dout||o.seg.din===opp(sg.dout)))))return}}", "(o.seg.din===sg.dout||o.seg.din===opp(sg.dout))))){c.why='jct';return}}}")
rep("if(CARS.length&&!ports.length&&roads.length<4)CARS.length=0;", "if(CARS.length&&!ports.length&&roads.length<4)CARS.length=0;window.__CARS=CARS;window.__FX=[...T.fx];")
rep("return Math.max(-B.min.x,B.max.x)})();", "return Math.max(-B.min.x,B.max.x)})();window.__XC=XC;window.__tHL=tHL;")
rep("tr.visible=x>xs.neg-.7&&x<xs.pos+.7;", "tr.visible=x>xs.neg-.7&&x<xs.pos+.7;window.__TRV=tr.visible;")
open(D + 'sim.html', 'w', encoding='utf-8').write(t)
sys.path.insert(0, '/home/user/proposals/later_rail/tools')
print('ok')

#!/bin/bash
# copy each catalog build (mc_main, mc_clean) into page2 as v0, v1.html, with an opener: the windmill in a winter town (#夏: the same town in summer), close and from above
set -e
OP='<script>/* [test page] opens on the windmill in a winter town (#夏: the same town in summer), close and from above at an angle */(function go(){if(window.__catK!==0||!window.CAT_ITEMS_ALL){setTimeout(go,300);return}const k=CAT_ITEMS_ALL.findIndex(i=>i.n==="風車");if(k<0)return;CAT_ITEMS_ALL[k].f={lm:"mill",d:4.6,dy:.95,el:36,az:30};const s=decodeURIComponent(location.hash.slice(1))==="夏"?"夏":"冬";window.__catK=k;document.querySelector("#stbar button[data-s=\""+s+"\"]").click()})();</script></body>'
M=/tmp/claude-0/s/053378638906/scratchpad/mw; for v in 0 1; do S=$([ $v = 0 ] && echo main || echo clean)
python3 - $M/mc_$S/index.html /home/user/proposals/millsnow/page2/v$v.html "$OP" <<'PY'
import sys
t=open(sys.argv[1],encoding='utf8').read();a='</body>'
assert t.count(a)==1,t.count(a)
open(sys.argv[2],'w',encoding='utf8').write(t.replace(a,sys.argv[3]))
PY
done
ls -la /home/user/proposals/millsnow/page2

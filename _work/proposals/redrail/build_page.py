#!/usr/bin/env python3
"""Build the test page (page/index.html + v0..v2.html) from catalog builds of main (v0) and of fix_redrail.py --variant 1/2.
usage: build_page.py CATDIR0 CATDIR1 CATDIR2   (each a catalog dir made by mkcat.sh from that app; its index.html is copied with an opener)"""
import sys, pathlib
OUT = pathlib.Path(__file__).parent / 'page'
OPEN = ("<script>/* [test page] opens on the temple's card, framed on the five-storey pagoda's second-storey railing */"
        "(function go(){if(window.__catK!==0||!window.CAT_ITEMS_ALL){setTimeout(go,300);return}const k=CAT_ITEMS_ALL.findIndex(i=>i.n==='お寺と五重塔');"
        "if(k<0)return;CAT_ITEMS_ALL[k].f={lm:'temple',off:[-.62,.48,-.3],az:35,el:14,d:1.1};window.__catShow(k)})();</script>\n</body>")
for v, d in enumerate(sys.argv[1:4]):
    h = (pathlib.Path(d) / 'index.html').read_text()
    if h.count('</body>') != 1:
        sys.exit('</body> must occur once in ' + d)
    (OUT / f'v{v}.html').write_text(h.replace('</body>', OPEN))
print('wrote', OUT)

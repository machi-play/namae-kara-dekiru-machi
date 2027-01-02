#!/usr/bin/env python3
# writes fix_stationfront.py (self-contained) from src/: the anchors are read from work/base_A.html (main + fix_station.py --variant A)
import json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
R = lambda f: open(D + 'src/' + f, encoding='utf-8').read()
base = open(D + 'work/base_A.html', encoding='utf-8').read()
a = base.index("/* the station house */{const SZ=.3,W=.78,D=.36;"); b = base.index("\n          /* a ticket gate inside the door line", a)
HOUSE_OLD = base[a:b]
ra = base.index("{const s=new THREE.Shape([new THREE.Vector2(.49,.042)"); rb = base.index("\n", ra)
RAMP_OLD = base[ra:rb]
SRC = {'global': R('sf_global.js'), 'common': R('sf_common.js'), 'v': {n: R('v%d.js' % n) for n in range(1, 6)}, 'house_old': HOUSE_OLD, 'ramp_old': RAMP_OLD}
tpl = open(D + 'src/fix_template.py', encoding='utf-8').read()
out = tpl.replace("SRC = None  # filled in by mkfix.py", "SRC = " + json.dumps(SRC, ensure_ascii=False, indent=0))
open(D + 'fix_stationfront.py', 'w', encoding='utf-8').write(out)
print('fix_stationfront.py', len(out))

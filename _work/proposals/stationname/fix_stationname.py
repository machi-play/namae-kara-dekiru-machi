#!/usr/bin/env python3
"""[stationname] 駅の名前を町の名前から (12/29: 「駅の名前だけど、街の名前と関連付けてほしい」; the picture: the town 駅野 with a station called 中央).
The station took its name from the first character of the person's name (陽 → 陽駅), and 中央 when that character was 駅 itself. Now it is the town's own name
(駅野 → 駅野 on the platform board, 駅野駅 on the station house; a town name of three characters or more ending in 町, 村 or 市 loses that ending: 結翔川町 → 結翔川駅),
its ending read as a place name reads it (野 の, 浜 はま, 港 みなと, が丘 がおか, 台 だい, …) and the rest character by character from the same table as before,
with its romaji. 中央 only when a town has no name. The bus stop in front of the station (…駅前) takes the same name. The neighbouring stations on the board stay as they were (「次の駅は適当でいい」).
usage: fix_stationname.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("const sfRead=n=>/^[ぁ-ゖァ-ヺー]+$/.test(n)?sfHira(n):SFRD.get(n)||([...n].every(c=>SFRD.has(c))?[...n].map(c=>SFRD.get(c)).join(''):'');",
  "const sfRead=n=>/^[ぁ-ゖァ-ヺー]+$/.test(n)?sfHira(n):SFRD.get(n)||([...n].every(c=>SFRD.has(c))?[...n].map(c=>SFRD.get(c)).join(''):'');\n"
  "/* [stationname] the station is named after its town: the town's name (its own part and its ending, see SUFFIX), without a closing 町 or 村 where three characters or more\n"
  "   are left with it (結翔川町 → 結翔川). The ending is read as a place name reads it (野 の, 浜 はま, が丘 がおか, …), the rest character by character from the table above */\n"
  "const SFSUF=[['川町','かわまち'],['の里','のさと'],['が丘','がおか'],['浜','はま'],['港','みなと'],['町','まち'],['村','むら'],['野','の'],['台','だい']],\n"
  "  sfTown=T=>{const n=T.name||'';if(!n)return {nm:'中央',rd:'ちゅうおう'};const e=SFSUF.find(e=>n.length>e[0].length&&n.endsWith(e[0]));let b=e?n.slice(0,-e[0].length):n,k=e?e[0]:'',r=e?e[1]:'';\n"
  "    if(n.length>2&&/[町村]$/.test(k)){k=k.slice(0,-1);r=r.replace(/(まち|むら)$/,'')}const br=sfRead(b);return {nm:b+k,rd:br?br+r:''}};"),
 ("          const nm=(T.A.first&&T.A.first!=='駅'?T.A.first:'中央');\n", "          const nm=sfTown(T).nm;\n"),
 ("const rd=sfRead(nm),ro=sfRoma(rd),NR=rng((T.seed^0x5a17)>>>0),", "const rd=sfTown(T).rd,ro=sfRoma(rd),NR=rng((T.seed^0x5a17)>>>0),"),
 ("SFNAME=(()=>{const nm=window.__sfName||(T.A.first&&T.A.first!=='駅'?T.A.first:'中央'),kana=/^[ぁ-ゖァ-ヺー]+$/.test(nm),rd=sfRead(nm);",
  "SFNAME=(()=>{const nm=window.__sfName||sfTown(T).nm,kana=/^[ぁ-ゖァ-ヺー]+$/.test(nm),rd=window.__sfName?sfRead(nm):sfTown(T).rd;"),
 ("stop=(bx,zp,yp)=>busSign(g,bx,yp,zp,0,(window.__sfName||(T.A.first&&T.A.first!=='駅'?T.A.first:'中央'))+'駅前'),",
  "stop=(bx,zp,yp)=>busSign(g,bx,yp,zp,0,(window.__sfName||sfTown(T).nm)+'駅前'),"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)

#!/usr/bin/env python3
"""[gorgecorner] 橋のたもとの角で土が見える (user, on the town 滝 & 都: 「土が見えるのが気になる」).
Body: a bank's river wall stops .081 short of the cell's end where a bridge's end stands beside it, to leave room for the bridge's newel footing
(.501 to .54 out from the bank, .92 to 1 along it). The footing only reaches up to the street's kerb. Where the bank stands above that street
(a raised plot or a hill cut by the river beside the bridge's approach), the plot's own side face shows above the footing, between the river
wall's end (.419) and the street's retaining wall (.495): a strip of earth .076 wide, as tall as the bank stands over the street.
After: on such a bank the river wall's stone goes on behind the newel to the street wall, as a facing half a millimetre proud of the plot's side
(the newel and its lamp stand in front of it as before, .5 mm clear), from the river bed to 2 mm under the lawn's top. A bank level with its
street is untouched. No random draw is involved.
--variant 2 (the user's alternative: 「橋の幅を少し狭くして一ブロック以内にする」): no facing. At a corner whose bank stands above the approach, the bridge's newel
(with its footing, its lamp and the kerb under it) stands 5 cm (50 cm) nearer the middle of the span, over the channel and clear of the bank's wall line
(.365 to .445 from the bridge's middle instead of .415 to .495); the railing and the kerb between the newels are that much shorter at that corner; and the
bank's river wall and coping run their whole length to the street's retaining wall, as at a corner with no bridge. Decided per corner: a level corner of
the same bridge keeps today's form. The deck, the carriageway and the footway are not changed.
usage: fix_gorgecorner.py [--variant 1|2] (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
V1 = [("[km,kp].forEach((k,m)=>{if(k===3)seg(m?.419:-.5,m?.5:-.419,.04,ty-.03,.019,.4895,'#8e877c')})})});",
       "[km,kp].forEach((k,m)=>{if(k===3){seg(m?.419:-.5,m?.5:-.419,.04,ty-.03,.019,.4895,'#8e877c');"
       "/* [gorgecorner] a bank that stands above the bridge's approach: the wall's stone goes on behind the newel to the street's retaining wall (a facing .5 mm proud of the plot's side, its end inside that wall), so no earth shows in the corner */"
       "if(topY(C[c.i+(m?1:-1)*p[0]][c.j+(m?1:-1)*p[1]])<ty-.05)seg(m?.4185:-.4975,m?.4975:-.4185,ty+.178,-.18,.001,.5,'#a8a196')}})})});")]
V2 = [
 ("return !s?-1:d&&d.t==='bridge'&&d.dir===(a?'i':'j')?3/*",
  "return !s?-1:d&&d.t==='bridge'&&d.dir===(a?'i':'j')?topY(s)<ty-.05?4/* [gorgecorner] a bank that stands above the bridge's approach keeps its whole wall, to the street's retaining wall (the newel stands clear of it, nearer the middle of the span); its coping stops 1 mm short of the wall's end, so their end faces share no plane */:3/*"),
 ("cE=k=>.5+(k<0?-.006:k===3?-.081:a?", "cE=k=>.5+(k<0?-.006:k===3?-.081:k===4?-.001:a?"),
 ("wE=k=>.5+(k<0?-.006:k===3?-.081:a?(k===1?.04:k===2?-.04:0):0)", "wE=k=>.5+(k<0?-.006:k===3?-.081:a&&k<3?(k===1?.04:k===2?-.04:0):0)"),
 ("/* [bridgefit] the abutments and wing walls belong to the banks: they stay while the span fits into them */RVT=1;ends.forEach(e=>{",
  "/* [gorgecorner] hiB: at this corner (end e, side s) the bank stands above the approach: the bank's tall river wall runs through to the street's wall, so the newel, its footing and the kerb under it stand 5 cm nearer the middle of the span, over the channel */"
  "const hiB=(e,s)=>{const A=C[c.i+(al?e:0)]?.[c.j+(al?0:e)],B=al?C[c.i+e]?.[c.j+s]:C[c.i-s]?.[c.j+e];return !!A&&!!B&&!isW(A)&&!isW(B)&&topY(B)>topY(A)+.05};"
  "/* [bridgefit] the abutments and wing walls belong to the banks: they stay while the span fits into them */RVT=1;ends.forEach(e=>{"),
 ("[-1,1].forEach(s=>{const [x,z]=P(e*.4795,s*.54);box(al?.039:.08,top+.1795,al?.08:.039,x,-.174,z,'#a8a196')})});RVT=T.two?RVBR:1;",
  "[-1,1].forEach(s=>{if(hiB(e,s)){const [x,z]=P(e*.405,s*.5405);box(.078,top+.1795,.078,x,-.174,z,'#a8a196')}else{const [x,z]=P(e*.4795,s*.54);box(al?.039:.08,top+.1795,al?.08:.039,x,-.174,z,'#a8a196')}})});RVT=T.two?RVBR:1;"),
 ("nC=s*(nI+nO)/2,n0=ends.includes(-1)?-.414:-.5,n1=ends.includes(1)?.414:.5,BK=ends.map(e=>e<0?[-.499,-.496]:[.496,.499]);",
  "nC=s*(nI+nO)/2,nU=e=>hiB(e,s)?.405:.455,n0=ends.includes(-1)?.041-nU(-1):-.5,n1=ends.includes(1)?nU(1)-.041:.5,BK=ends.filter(e=>!hiB(e,s)).map(e=>e<0?[-.499,-.496]:[.496,.499]);"),
 ("ends.forEach(e=>{const u0=e<0?-.496:.414,u1=e<0?-.414:.496,nb=f(e*.455)-.011,bt=[];",
  "ends.forEach(e=>{const nu=nU(e),ub=hiB(e,s)?.459:.496/* up to the bank's wall */,u0=e<0?-ub:nu-.041,u1=e<0?.041-nu:ub,nb=f(e*nu)-.011,bt=[];"),
 ("ends.forEach(e=>{const u=e*(.5-.045),N=CV.newel;", "ends.forEach(e=>{const u=e*nU(e),N=CV.newel;"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, choices=[1, 2], default=1)
a = ap.parse_args()
R = V1 if a.variant == 1 else V2
t = open(a.src, encoding='utf-8').read()
for old, new in R:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
for old, new in R:
    t = t.replace(old, new)
open(a.o, 'w', encoding='utf-8').write(t)

#!/usr/bin/env python3
"""Front doors face the street (名前からできるまち).

User report: houses / apartments beside a road put their front door on the far side, toward the lawn
(「右に道路があるのに反対側にドアを作らないで」).

Cause: the door chooser (「階段から一筆書きで行って、いちばんたどり着きやすい面」) runs one walk over the island
that starts from the TOPS OF THE FLIGHTS OF STEPS first; a street is used as a start only for ground that no flight
top reaches. On any level that has a flight of steps, every spot - the street beside a house included - gets its
distance from that flight, so the face nearest the flight wins: a house whose flight lies across the lawn behind it
turns its back on its own street. (A road one terrace lower than the house never counts at all: the walk stays on
one level.) No random draw is involved.

Fix (only the face is chosen anew; no random number is drawn, so the town's layout is unchanged):
  F1 1. a face onto a street AT THE HOUSE'S LEVEL that the walk reaches wins over every other face (a street a step lower
        does not count: such houses keep the old choice);
     2. among several such streets: the street its row stands on (the buildings beside it along that street also front it),
        then the busier street. The app has no road class and cars turn at random (straight 3 times in 4), so "busier" is the
        straight run of carriageway past that face: its cells + 2 for each crossroads on it; then the old walk order;
     3. no level street: the old rule (walk distance from the flight tops), unchanged. Level crossings are not chosen.
  F2 a front door's lower step (.16 deep) ran up to .03 past the plot edge, into the pavement: it now ends .005 inside its plot.
  F3 the notch flight's top step was level with the house plinth top (coplanar flicker): it now stops .004 proud, like the landing.
  F4 stairs vs doors: apartments were left out of the door-aware notch flight (it assumed apartment models with a central door,
     but apartments are drawn by the house code with the house's off-centre door), so the flight and its handrail crossed the
     doorway and the door opened onto the steps; and the flight's top step ended .085 from the door centre, inside the .19
     opening. Apartments now get the same flight and landing as houses, and the top step ends .115 out (opening + 2 cm).

Measured (268 towns: 144-town audit set + 114 random names + 10 two-name towns; main d96b5ae1...):
  buildings with a level street whose door does not face one: 969 / 7023 -> 0;
  stair/door clashes (flight, landing or handrail in the door's clear zone: opening .19 + 2 cm, 8 cm out): 24 -> 0;
  row houses whose door disagrees with both row neighbours: 89 -> 86 (all 86: no level street on the neighbours' side
  and that side not reachable, i.e. impossible under the rules); door steps into the pavement 2562 -> 0;
  layout identical 268/268; console errors 0; coplanar visible pairs near changed doors 14568 -> 14536, none of a new kind.

Usage:  python3 fix_doors.py <path/to/app.html>          apply to that file in place (use a COPY of main)
        python3 fix_doors.py --check <path/to/app.html>  only check that every anchor occurs exactly once (exit 1 if not)
Nothing is written unless every anchor is found exactly once.
"""
import sys

FIXES = {
    "F1_door_faces_street": [
        ("let best=-1;alt.forEach((k,f)=>{if(k==null)return;if(best<0||dist[k]<dist[alt[best]]||dist[k]===dist[alt[best]]&&near(k)<near(alt[best]))best=f});\n        if(best<0){delete c.door;",
         "let best=-1;alt.forEach((k,f)=>{if(k==null)return;if(best<0||dist[k]<dist[alt[best]]||dist[k]===dist[alt[best]]&&near(k)<near(alt[best]))best=f});\n"
         "        /* 道路に面した家は道路側に玄関: a face onto a street wins over every other face. Only a street at the house's level that the walk reaches counts\n"
         "           (a street a step lower does not: the old choice stands there); among streets, the one its row stands on (the neighbours beside it along that street front it too), then the busier one, then the walk order above.\n"
         "           No random draw: only the face changes. A street carrying a level crossing is not used */\n"
         "        {const rdN=f=>{const n=C[c.i+D[f][0]]?.[c.j+D[f][1]];return n&&n.t==='road'&&!n.rail?n:null},\n"
         "            rk=f=>{const n=rdN(f);return n&&alt[f]!=null&&Math.abs(topY(c)-topY(n))<.05?0:9},\n"
         "            /* in a row: the buildings beside this one along that street that also front it (a corner house faces the street its row stands on) */\n"
         "            row=f=>{const [a,b]=D[f];let s=0;[[b,a],[-b,-a]].forEach(([p,q])=>{const m=C[c.i+p]?.[c.j+q];if(m&&m.o?.k==='b'&&C[m.i+a]?.[m.j+b]?.t==='road')s++});return s},\n"
         "            /* the busier street (the app has no road class, and cars turn at random but go straight three times in four): the straight run of carriageway past that face, cells plus two for each crossroads on it */\n"
         "            trf=f=>{const n=rdN(f),[a,b]=D[f];let s=1+(n.dir==='x'?2:0);[[b,a],[-b,-a]].forEach(([p,q])=>{for(let k=1;;k++){const m=C[n.i+p*k]?.[n.j+q*k];if(!m||m.t!=='road'&&m.t!=='bridge')break;s+=1+(m.dir==='x'?2:0)}});return s},\n"
         "            wd=f=>alt[f]==null?1e9:dist[alt[f]],ord=[0,1,2,3].sort((p,q)=>rk(p)-rk(q)||(rk(p)<9?row(q)-row(p)||trf(q)-trf(p):0)||wd(p)-wd(q)||(alt[p]!=null&&alt[q]!=null?near(alt[p])-near(alt[q]):0)||p-q),f0=ord[0];\n"
         "          if(rk(f0)<9)best=f0}\n"
         "        if(best<0){delete c.door;"),
    ],
    "F2_door_step_stays_in_its_plot": [
        ("if(!landDoor(c)){/* the upper step stops .005 under the plinth top, so the two tops never share a plane */B(.32,.03,.16,u,.08,ty,mix(stone,'#ffffff',.3),{},true);",
         "if(!landDoor(c)){/* the upper step stops .005 under the plinth top, so the two tops never share a plane; the lower one ends .005 inside the plot, never out on the pavement */const sd=Math.min(.16,.495-hd+(lsAt(c,door[0],door[1])?.11:0));B(.32,.03,sd,u,sd/2,ty,mix(stone,'#ffffff',.3),{},true);"),
    ],
    "F3_notch_top_step_clear_of_plinth": [
        # under a house door the notch flight's top step reached exactly the plinth top (ty+.06) and ran .03 under the plinth's front edge: two different
        # stones sharing a plane (flicker). It now stops level with the landing beside it (.004 proud of the plinth), like the landing already did.
        ("for(let k=0;k<ns;k++){const u=uTop-sg*(Lr-(k+.5)*st);box(tx?st+.002:.13,(k+1)*H/ns+.01,tz?st+.002:.13,ox+tx*u,tn-.01,oz+tz*u,'#cfc6b6')}",
         "for(let k=0;k<ns;k++){const u=uTop-sg*(Lr-(k+.5)*st);box(tx?st+.002:.13,(k+1)*H/ns+.01+(LU&&k===ns-1?.004:0),tz?st+.002:.13,ox+tx*u,tn-.01,oz+tz*u,'#cfc6b6')}"),
    ],
    "F4_notch_flight_clear_of_the_door": [
        # The notch flight under a front door climbs toward the door from the side away from it and ends at the door's near edge, onto a landing in front of
        # the door; but (1) apartments were left out (written for apartment models with a central door; apartments are drawn by the house code, with the same door
        # as a house, .48 of the half-width to one side), so their flight climbed straight across the doorway and the door opened onto the steps;
        # (2) the top step ended .085 from the door's centre, inside the .19 opening; it now ends .115 out (opening + 2 cm), the landing taking the rest.
        ("const landDoor=c=>{if(c.o?.k!=='b'||c.o.apt)return false;",
         "const landDoor=c=>{if(c.o?.k!=='b')return false;"),
        ("const dS=SR.mid&&c.o?.k==='b'&&!c.o.apt?(b?b*c.o.a:-a*c.o.b)*.48:0,dsg=Math.sign(dS),dm=Math.abs(dS),DW=.085,",
         "const dS=SR.mid&&c.o?.k==='b'?(b?b*c.o.a:-a*c.o.b)*.48:0,dsg=Math.sign(dS),dm=Math.abs(dS),DW=.115,"),
    ],
}


def main():
    a = sys.argv[1:]
    check = '--check' in a
    a = [x for x in a if x != '--check']
    if len(a) != 1:
        print(__doc__)
        sys.exit(2)
    path = a[0]
    s = open(path, encoding='utf-8').read()
    bad = 0
    for name, reps in FIXES.items():
        for old, new in reps:
            n = s.count(old)
            if n != 1:
                print(f'{name}: anchor found {n} times (need 1): {old[:90]!r}')
                bad += 1
    if bad:
        sys.exit(1)
    if check:
        print(f'OK: {sum(len(r) for r in FIXES.values())} anchors, each found exactly once in {path}')
        return
    for name, reps in FIXES.items():
        for old, new in reps:
            s = s.replace(old, new, 1)
    open(path, 'w', encoding='utf-8').write(s)
    print(f'applied {len(FIXES)} fixes to {path}')


if __name__ == '__main__':
    main()

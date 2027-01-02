#!/usr/bin/env python3
"""fix_penguintap.py: the emperor penguin family's tap reaction, made calm.

Before: every penguin turned its head, rocked its body at about 1.8 Hz and flapped both flippers at about 2.4 Hz, over and over, for 2.6 s.
After: real emperor penguins move slowly and deliberately; one slow movement, eased in and out, then they settle as they were.

  --variant 1   案1 ゆっくり見上げる: all three slowly turn their heads toward the one who called (the parent lifts its bowed head to look);
                the parent sways once, slowly and a little, side to side (about 0.5 Hz) and lifts its flippers a little once. About 3 s.
  --variant 2   案2 親子でよりそう: the parent bows its head further down to the big chick and rubs it gently (one slow nuzzle);
                the chick looks up at it, leans toward it and lifts its flippers once, slowly; the small chick turns to look at them. About 4 s.
  --check       verify every anchor occurs exactly once in --src, write nothing
  --src IN -o OUT
"""
import argparse, hashlib, pathlib, sys

HEAD_A = "the giraffe turns its head on its long neck and chews; the penguins waddle and flap */"

PE_A = ("      if(sp==='pe'){const E=a=>B(a,0,.8,2.2,3);\n"
        "        u.pgs.forEach((g,i)=>{const d=g.userData,Lg=g.worldToLocal(camera.position.clone()),yw=cl(Math.atan2(-Lg.z,Lg.x)*.4,.5);\n"
        "          rxCh(g,3,[[d.hd,'rotation','y',a=>yw*E(a)],[d.b,'rotation','x',a=>.13*Math.sin((a+i*.15)*11.3)*B(a,0,.4,1.8,2.6),30],\n"
        "            ...d.fl.map(p=>[p,'rotation','x',a=>-p.userData.s*.7*(.5-.5*Math.cos(Math.max(0,a-.3-i*.1)*15))*B(a,.3,.5,1.9,2.6),36])])});return true}\n")

HEAD_B = {
    1: "the giraffe turns its head on its long neck and chews; the emperor penguins slowly look up at you */",
    2: "the giraffe turns its head on its long neck and chews; the emperor parent bends to its chick, which leans on it */",
}

PE_B = {
    1: ("      if(sp==='pe'){/* [penguintap] 案1 ゆっくり見上げる (ref: emperor penguins move slowly and deliberately): all three slowly turn their heads toward the one who called, the chicks a moment\n"
        "         after the parent, which lifts its bowed head (its neck turns, about the body's up); the parent sways once, slowly and a little, side to side (one 2 s swing, about 0.5 Hz) and lifts\n"
        "         its flippers a little once (as setFl spreads them); then they settle as they were. No quick back-and-forth; every movement eases in and out */\n"
        "        const E=(a,s)=>B(a-s,0,1.1,2.1,3.1),sw=a=>{const v=(a-.3)/2;return v>0&&v<1?Math.sin(2*Math.PI*v)*Math.sin(Math.PI*v):0},fw=a=>.3*B(a,.8,1.5,1.7,2.5);\n"
        "        u.pgs.forEach((g,i)=>{const d=g.userData,Lg=g.worldToLocal(camera.position.clone()),az=Math.atan2(-Lg.z,Lg.x);\n"
        "          if(d.nk){const w=d.nk.userData.rxw?.rotationy,y0=d.nk.rotation.y-(w&&w.v===d.nk.rotation.y?w.off:0),yw=cl((az-y0)*.6,.7);\n"
        "            rxCh(g,3.2,[[d.nk,'rotation','y',a=>yw*E(a,0)],[d.nk,'rotation','z',a=>.25*E(a,0)],[d.b,'rotation','x',a=>.05*sw(a)],\n"
        "              ...d.fl.flatMap(p=>{const s=p.userData.s;return [[p,'rotation','x',a=>-s*.5*fw(a)],[p,'rotation','y',a=>s*.45*fw(a)],[p,'rotation','z',a=>.98*fw(a)]]})])}\n"
        "          else{const yw=cl(az*.6,.5);rxCh(g,3.5,[[d.hd,'rotation','y',a=>yw*E(a,.15*i)]])}});return true}\n"),
    2: ("      if(sp==='pe'){/* [penguintap] 案2 親子でよりそう (ref: an emperor parent preening its chick; the chick leaning on it): the parent bows its head further down to the big chick\n"
        "         and rubs it gently (one slow tilt of the head); the chick looks up at it, leans toward it from its feet and lifts its flippers once, slowly; the small chick turns to look at them.\n"
        "         No quick back-and-forth; every movement eases in and out, and they settle as they were (about 4 s) */\n"
        "        const [P,C,S]=u.pgs,pd=P.userData,cd=C.userData,sd=S.userData,E=a=>B(a,0,1.2,2.6,3.8),nz=a=>{const v=(a-1)/1.6;return v>0&&v<1?Math.sin(2*Math.PI*v)*Math.sin(Math.PI*v):0},\n"
        "          Lp=C.worldToLocal(P.getWorldPosition(new THREE.Vector3())),lr=Math.hypot(Lp.x,Lp.z)||1,Ls=S.worldToLocal(pd.hd.getWorldPosition(new THREE.Vector3()));\n"
        "        rxCh(P,3.9,[[pd.nk,'rotation','z',a=>-.14*E(a)],[pd.hd,'rotation','x',a=>.12*nz(a)]]);\n"
        "        rxCh(C,3.9,[[cd.hd,'rotation','y',a=>cl(Math.atan2(-Lp.z,Lp.x)*.5,.6)*E(a)],[cd.hd,'rotation','z',a=>.16*E(a)],[cd.b,'rotation','x',a=>.07*Lp.z/lr*E(a)],[cd.b,'rotation','z',a=>-.07*Lp.x/lr*E(a)],\n"
        "          ...cd.fl.map(p=>[p,'rotation','x',a=>-p.userData.s*.4*B(a,1.3,2,2.2,2.9)])]);\n"
        "        rxCh(S,3.9,[[sd.hd,'rotation','y',a=>cl(Math.atan2(-Ls.z,Ls.x)*.5,.5)*B(a,.4,1.6,2.6,3.8)]]);return true}\n"),
}

REPS = {v: [(HEAD_A, HEAD_B[v]), (PE_A, PE_B[v])] for v in (1, 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, default=1, choices=sorted(REPS))
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    t = pathlib.Path(a.src).read_text(encoding='utf8')
    print('src', a.src, 'md5', hashlib.md5(t.encode('utf8')).hexdigest())
    bad = [o[:70] for o, _ in REPS[a.variant] if t.count(o) != 1]
    if bad:
        sys.exit('anchors not exactly once: ' + ' | '.join(bad))
    if a.check:
        print('check ok: %d anchors, each exactly once' % len(REPS[a.variant]))
        return
    if not a.out:
        sys.exit('-o OUT needed')
    out = pathlib.Path(a.out).resolve()
    if out == pathlib.Path('/home/user/name-town') or pathlib.Path('/home/user/name-town') in out.parents:
        sys.exit('refusing to write under /home/user/name-town')
    for o, n in REPS[a.variant]:
        t = t.replace(o, n)
    out.write_text(t, encoding='utf8')
    print('wrote', out)


if __name__ == '__main__':
    main()

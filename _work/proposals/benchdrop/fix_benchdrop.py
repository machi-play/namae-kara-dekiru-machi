#!/usr/bin/env python3
"""まちが出てくるとき（ぽよん）にベンチを落とさない (later_list 394: 「オープニングの時にベンチを落とさないようにして」).

いま: ぽよんでは、地面に立つものが真ん中から順に .8 上から落ちてくる。ベンチもその一つで、
  まちの区画の公園・バス停・湖のほとりのベンチはまわりの遊具や標識とまとまって（ときには一つだけで）、
  名所のベンチ（公園・広場・噴水・図書館の木陰の丸ベンチ・病院・競技場・展望台の東屋…）は名所ごと落ちてくる。
  ところが足もとの舗装・小道・広場の床は地面の一部としてはじめからそこにあるので、
  ベンチだけが空から降ってきて、止まっている床に着地する。
なおし: 地面に立つベンチ（脚の下が地面から 7 cm 以内: 舗装・小道・広場の床の上）は、地面と同じくはじめからそこにある。
  名所のベンチはぽよんのあいだだけ名所のグループから町へ出し（名所の床と同じしくみ）、足もとの平たい舗装（敷石・板）も一緒に出して、
  終わったら元の場所・順番に戻す（落ちてくる敷石がとまっているベンチを突き抜けない）。
  デッキ・ホーム・一段高い歩道の上のベンチ（展望台の台の上、駅のホーム、ハートの花壇まわり）は、その台ごと落ちてくる。
  ベンチに座っている人はベンチと一緒にはじめからいる（動かないものにのっている人と同じ）。
  公園のすべり台の滑り面はベンチ用の入れもの (benchG) を借りていたので、雪の積もらないメッシュとして町に直接置く（見た目は同じ）。
できあがりの町はまったく同じ（ぽよんのあいだに動かしたものは終わりに元の行列・親・順番に戻る）。乱数は使わない。動きを減らす設定ではぽよん自体がない。

Exact-once. usage: fix_benchdrop.py [--check] [--src FILE] -o OUT   (never writes the main file)"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'


def reps():
    R = []
    A = lambda o, n: R.append((o, n))
    # ---- benches are marked (userData.bench); the slide's bed, which borrowed benchG only to keep no snow, keeps no snow by itself
    A("built in a group of its own that keeps no snow: benches are swept to be sat on.",
      "built in a group of its own that keeps no snow: benches are swept to be sat on; userData.bench: the reveal leaves one standing on the ground in place.")
    A("b.rotation.y=ry;b.userData.nosnow=1;p.add(b);return b};",
      "b.rotation.y=ry;b.userData.nosnow=1;b.userData.bench=1;p.add(b);return b};")
    A("/* [parktrunk] the bed keeps no snow: a mesh of its own (benchG) */", "/* [parktrunk] the bed keeps no snow: a mesh of its own */")
    A("m.receiveShadow=true;benchG(world).add(m)}", "m.receiveShadow=true;m.userData.nosnow=1;world.add(m)}")
    # ---- the reveal: what stays
    A("the garden pond's 雪見灯籠, the pier, boats, koi.",
      "the garden pond's 雪見灯籠, the pier, boats, koi, and every bench standing on the ground (on its paving, a path, a plaza; one up on a deck,\n     a platform or a raised walk comes down with it).")
    A("""    const gnd=[],lmGround=o=>{o.children.map((c,i)=>[c,i]).filter(([c])=>{if(!c.isMesh||c.children.length)return false;const g=c.geometry;if(!g.boundingBox)g.computeBoundingBox();
        const b=g.boundingBox.clone().applyMatrix4(o.matrix.clone().multiply(c.matrix)),[,g1]=gRange(b);return b.max.y<=g1+.07&&Math.max(b.max.x-b.min.x,b.max.z-b.min.z)>=.3})
      .forEach(([c,i])=>{gnd.push([c,o,i,c.matrix.clone(),c.matrixAutoUpdate]);o.remove(c);c.matrixAutoUpdate=false;c.matrix.premultiply(o.matrix);W.add(c)})};""",
      """    /* so does a bench standing on the ground (sat: its feet within 7 cm of the ground, on paving, a path or a plaza): it is there from the start, as the ground is,
       and never drops on its own; on a landmark's lot it is lifted out with the lot's ground. out: one piece lifted out of its group into the town as it stands */
    const gnd=[],bx=new THREE.Box3(),rel=new THREE.Matrix4(),sat=o=>!!o.userData.bench&&bx.setFromObject(o).min.y<=gRange(bx)[1]+.07,
      out=c=>{const q=c.parent;gnd.push([c,q,q.children.indexOf(c),c.matrix.clone(),c.matrixAutoUpdate]);rel.copy(W.matrixWorld).invert().multiply(q.matrixWorld);q.remove(c);c.matrixAutoUpdate=false;c.matrix.premultiply(rel);W.add(c)},
      lmGround=o=>{o.children.filter(c=>{if(!c.isMesh||c.children.length)return false;const g=c.geometry;if(!g.boundingBox)g.computeBoundingBox();
        const b=g.boundingBox.clone().applyMatrix4(o.matrix.clone().multiply(c.matrix)),[,g1]=gRange(b);return b.max.y<=g1+.07&&Math.max(b.max.x-b.min.x,b.max.z-b.min.z)>=.3}).forEach(out);
        /* and with each bench the flat pieces it stands on (a slab or pavers of the lot's paving kept in a group of the landmark's own) */
        const bs=[];o.traverse(c=>{if(sat(c))bs.push(c)});if(!bs.length)return;const fs=bs.map(c=>bx.setFromObject(c).clone().expandByScalar(-.005)),fl=[];bs.forEach(out);
        o.traverse(c=>{if(!c.isMesh||c.children.length)return;const b=bx.setFromObject(c);if(b.max.y<=gRange(b)[1]+.07&&fs.some(f=>b.max.y<=f.min.y+.01&&b.max.x>f.min.x&&b.min.x<f.max.x&&b.max.z>f.min.z&&b.min.z<f.max.z))fl.push(c)});fl.forEach(out)};""")
    A("for(const o of kids){yield;if(!o.visible||o.userData.bird||o.userData.rvStill)continue;",
      "for(const o of kids){yield;if(!o.visible||o.userData.bird||o.userData.rvStill||sat(o))continue;")
    # ---- put back last lifted first, each at the place it was taken from
    A("M.gnd.forEach(([c,o,i,m,au])=>{W.remove(c);c.matrix.copy(m);c.matrixAutoUpdate=au;o.children.splice(i,0,c);c.parent=o});",
      "[...M.gnd].reverse().forEach(([c,o,i,m,au])=>{W.remove(c);c.matrix.copy(m);c.matrixAutoUpdate=au;o.children.splice(i,0,c);c.parent=o});")
    return R


def apply(t):
    for o, n in reps():
        c = t.count(o)
        if c != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %s' % (c, o[:90]))
        t = t.replace(o, n)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--check', action='store_true', help='only verify that every anchor occurs exactly once')
    ap.add_argument('--src', default=MAIN, help='the app file to read (default: main, read only)')
    ap.add_argument('-o', dest='out', help='where to write the patched copy (required unless --check)')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = [(o, t.count(o)) for o, _ in reps() if t.count(o) != 1]
        for o, c in bad:
            print('x%d  %s' % (c, o[:90]))
        print('check: %d/%d anchors exactly once in %s' % (len(reps()) - len(bad), len(reps()), a.src))
        sys.exit(1 if bad else 0)
    if not a.out:
        ap.error('-o OUT is required (the main file is never written)')
    out = os.path.realpath(a.out)
    if out == os.path.realpath(MAIN) or out.startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
        ap.error('refusing to write inside /home/user/name-town/')
    open(out, 'w', encoding='utf-8').write(apply(t))
    print('wrote', out)


if __name__ == '__main__':
    main()

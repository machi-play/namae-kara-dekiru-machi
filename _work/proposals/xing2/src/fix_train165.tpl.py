#!/usr/bin/env python3
"""fix_train165: the station's train becomes a three-car 国鉄急行形 (after the 165 series) at the scale of the app's people and platform, with visible doors.

Order (train package):  main  ->  main_rail_xing_fix.py (rebased: main_rail_xing_fix_rebased.py)  ->  fix_xing2.py  ->  fix_train165.py
usage:  fix_train165.py IN.html OUT.html      write OUT
        fix_train165.py --check IN.html       check every anchor occurs exactly once (in order), write nothing

 - cars: クハ165 + モハ164 + クハ165 in cream and red, two single-leaf doors a side near the car ends (unpainted stainless leaf, door window, dark frame line),
   two-tier windows, rounded cab with gangway door and roof headlight, the diamond pantograph on the middle car, roof coolers on the others;
   head lights lead and tail lights trail by the run's direction
 - size: cross-section 2.9 m wide, roof 3.76 m and floor 1.25 m over the rails at the app's people scale (1 m = .075; a person 1.7 m);
   was 2.27 m wide and 2.3 m to the roof (the roof at a waiting person's shoulder). Bogies keep the track's gauge.
 - the pantograph's pan sits .2 mm under the contact wire (the wire is unchanged at .468)
 - the platform's edge comes out to 4 mm from the train's widest part; the ballast, bed and sleepers on the plot stop 2 mm short of the platform wall
 - one merged mesh per material: 8 draw calls for the whole train
The car-building code (between /*[train165-begin]*/ and /*[train165-end]*/ markers' replacement) is src/train165.js; regenerate with src/mk_fix_train165.py.
"""
import sys,json
P=json.loads(r'''@@P@@''')


def main():
    a = sys.argv[1:]
    check = '--check' in a
    a = [x for x in a if x != '--check']
    if len(a) != (1 if check else 2):
        sys.exit('usage: fix_train165.py IN.html OUT.html | fix_train165.py --check IN.html')
    t = open(a[0], encoding='utf-8').read()
    for i, (old, new) in enumerate(P):
        n = t.count(old)
        if n != 1:
            sys.exit('anchor %d found %d times: %r' % (i, n, old[:90]))
        t = t.replace(old, new)
    # the old cars' code between the two markers goes
    b0, b1 = t.index('/*[train165-begin]*/'), t.index('/*[train165-end]*/')
    assert t.count('/*[train165-begin]*/') == 1 and t.count('/*[train165-end]*/') == 1
    t = t[:b0] + t[b1 + len('/*[train165-end]*/'):]
    if check:
        print('ok: all %d anchors occur exactly once (nothing written)' % len(P))
        return
    open(a[1], 'w', encoding='utf-8').write(t)
    print('ok', len(P), 'replacements ->', a[1])


if __name__ == '__main__':
    main()

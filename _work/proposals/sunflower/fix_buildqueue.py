#!/usr/bin/env python3
"""A town's build that is cut off before it ends (a new town is asked for while one is still being built: the opening demo town when the name form is sent
in its first seconds, or a town while the next is sent) leaves the tree and bush copies it had queued for instancing (IN) behind; the next town's build
then draws them as its own, so trees of another town stand in its fields, beds, on its streets and half sunk at its terrace edges.
Fix: every build starts with an empty instancing queue.
usage: fix_buildqueue.py --check | [--src IN] -o OUT   (never writes the main file)"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
A = "  R3.buildGen=function*(T){WT.yc=0;RVT=0;"
B = A + "/* a build cut off before its end leaves its queued instances (IN) behind: start from an empty queue */IN=new Map();"

def apply(t):
    if t.count(A) != 1:
        sys.exit('anchor x%d: %s' % (t.count(A), A))
    return t.replace(A, B)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t)
        print('check ok')
        sys.exit()
    if not a.o or os.path.abspath(a.o) == MAIN:
        sys.exit('refusing: give -o OUT, never the main file')
    open(a.o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', a.o)

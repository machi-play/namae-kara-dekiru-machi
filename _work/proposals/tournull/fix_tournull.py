#!/usr/bin/env python3
"""[tournull] Town tour: skip items whose pt() is null (e.g. a faded moon) instead of crashing.

Usage: fix_tournull.py --src IN (-o OUT | --check)
"""
import argparse, os, sys

OLD = "inV=it=>(proj(it.pt())||{}).in"
NEW = "inV=it=>{const p=it.pt();return !!p&&(proj(p)||{}).in}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    n = s.count(OLD)
    if n != 1:
        sys.exit(f'anchor found {n} times (need exactly 1)')
    if a.check:
        print('check ok: 1 anchor')
        return
    if not a.o:
        sys.exit('need -o OUT or --check')
    out = os.path.realpath(a.o)
    if out.startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    open(out, 'w', encoding='utf-8').write(s.replace(OLD, NEW))
    print('wrote', out)


if __name__ == '__main__':
    main()

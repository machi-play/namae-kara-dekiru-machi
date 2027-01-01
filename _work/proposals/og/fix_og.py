#!/usr/bin/env python3
"""[og] Link-card tags for the page: description, Open Graph (title, description, type, url, image with its size
and alt text) and the large-picture card. The picture is a file beside the page (og.png, 1200x630), given by its
full address, as link cards need. Run after title.
Usage: fix_og.py --src IN (--check | -o OUT)"""
import argparse, os, sys
U = 'https://machi-play.github.io/namae-kara-dekiru-machi/'
N = '名前からできる、世界に一つのまち'
D = '名前を入れるだけで、世界に一つのまちができるゲーム。漢字の意味によって、できるまちが変わります。'
A = '<title>%s</title>\n' % N
B = A + ''.join('<meta %s="%s" content="%s">\n' % t for t in [
    ('name', 'description', D), ('property', 'og:title', N), ('property', 'og:description', D), ('property', 'og:type', 'website'),
    ('property', 'og:url', U), ('property', 'og:site_name', N), ('property', 'og:locale', 'ja_JP'), ('property', 'og:image', U + 'og.png'),
    ('property', 'og:image:width', '1200'), ('property', 'og:image:height', '630'), ('property', 'og:image:alt', '空にうかぶ小さなまちと「%s」の文字。まわりに、漢字とまちになるものの札' % N),
    ('name', 'twitter:card', 'summary_large_image')])
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B)); print('ok')
main()

#!/usr/bin/env python3
"""Build next_week.html from next_week.md (for the 来週やること artifact)."""
import html, re
md = open('/home/user/review/next_week.md', encoding='utf-8').read().splitlines()
out, inlist = [], None
def esc(t): return re.sub(r'(https://\S+)', r'<a href="\1" target="_blank">ページを開く</a>', html.escape(t))
def close():
    global inlist
    if inlist: out.append(f'</{inlist}>'); inlist = None
for l in md:
    if l.startswith('# '): close(); out.append(f'<h1>{esc(l[2:])}</h1>')
    elif l.startswith('## '): close(); out.append(f'<h2>{esc(l[3:])}</h2>')
    elif re.match(r'\d+\. ', l):
        if inlist != 'ol': close(); out.append('<ol>'); inlist = 'ol'
        out.append('<li>' + esc(l.split('. ', 1)[1]) + '</li>')
    elif l.strip(): close(); out.append('<p>' + esc(l) + '</p>')
close()
page = ('<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>来週やること</title>'
        '<style>body{font-family:system-ui,sans-serif;max-width:760px;margin:24px auto;padding:0 16px;line-height:1.7;color:#2b2b2b;background:#fbfaf7}h1{font-size:1.5em}h2{font-size:1.15em;margin-top:1.6em;border-bottom:1px solid #ddd}li{margin:.3em 0}a{color:#b5562a}</style></head><body>\n'
        + '\n'.join(out) + '</body></html>')
open('/tmp/claude-0/s/053378638906/scratchpad/next_week.html', 'w', encoding='utf-8').write(page)

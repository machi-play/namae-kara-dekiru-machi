# regenerates ../fix_autumnbirds.py from fix_template.py + autumn.js (the deliverable is self-contained)
D = '/home/user/proposals/autumnbirds/'
js = open(D + 'src/autumn.js', encoding='utf-8').read()
assert "'''" not in js and '\\' not in js
t = open(D + 'src/fix_template.py', encoding='utf-8').read()
assert t.count("r'''__JS__'''") == 1
open(D + 'fix_autumnbirds.py', 'w', encoding='utf-8').write(t.replace("r'''__JS__'''", "r'''" + js + "'''"))
print('ok')

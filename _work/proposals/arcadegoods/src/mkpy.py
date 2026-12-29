D='/home/user/proposals/arcadegoods/'
t=open(D+'src/fix_template.py').read();js=open(D+'src/ag.js').read()
assert "'''" not in js
open(D+'fix_arcadegoods.py','w').write(t.replace('__AGJS__',js));print('py ok')

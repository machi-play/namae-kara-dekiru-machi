D='/home/user/proposals/arcadewin/'
t=open(D+'src/fix_template.py').read();js=open(D+'src/aw.js').read()
assert "'''" not in js
open(D+'fix_arcadewin.py','w').write(t.replace('__AWJS__',js));print('py ok')

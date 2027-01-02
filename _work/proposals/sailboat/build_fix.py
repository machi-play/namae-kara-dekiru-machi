# builds fix_sailboat.py with the old block and the new code embedded
o=open('index_orig.html',encoding='utf8').read().split('\n')
OLD='\n'.join(o[3264:3296])  # lines 3265..3296
assert OLD.startswith('    /* sea boats (animated)') and OLD.endswith('*.015})})}')
NEW=open('new_boats.js',encoding='utf8').read().rstrip('\n')
tpl=open('fix_tpl.py',encoding='utf8').read()
open('fix_sailboat.py','w',encoding='utf8').write(tpl.replace('@@OLD@@',repr(OLD)).replace('@@NEW@@',repr(NEW)))

o=open('../index_orig.html',encoding='utf8').read().split('\n')
OLD1='\n'.join(o[2744:2752]);OLD2='\n'.join(o[2770:2773])
assert OLD1.startswith('      /* a rowing boat:') and OLD1.endswith('*.12})};'),OLD1[-30:]
assert OLD2.startswith('        if(!winter){boat(') and OLD2.endswith('n++}}'),OLD2[-20:]
NEW1=open('new_lakeboat.js',encoding='utf8').read().rstrip('\n');SW=open('swan.js',encoding='utf8').read().rstrip('\n');NEW2=open('place.js',encoding='utf8').read().rstrip('\n')
tpl=open('fix_tpl.py',encoding='utf8').read()
open('/home/user/proposals/lakeboat/fix_lakeboat.py','w',encoding='utf8').write(tpl.replace('@@OLD1@@',repr(OLD1)).replace('@@OLD2@@',repr(OLD2)).replace('@@NEW1@@',repr(NEW1)).replace('@@SW@@',repr(SW)).replace('@@NEW2@@',repr(NEW2)))

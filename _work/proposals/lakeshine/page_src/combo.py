#!/usr/bin/env python3
# page helper only: --variant 1|2 = fix_lakeshine v1|v2 ; 3|4 = fix_lakeshine v1 + fix_lakecolour v1|v2
import argparse,subprocess,os
D='/home/user/proposals/lakeshine/'
p=argparse.ArgumentParser();p.add_argument('--variant',type=int);p.add_argument('--src');p.add_argument('-o');a=p.parse_args()
sv=a.variant if a.variant<3 else 1
subprocess.run(['python3',D+'fix_lakeshine.py','--variant',str(sv),'--src',a.src,'-o',a.o],check=True)
if a.variant>=3:
    subprocess.run(['python3',D+'fix_lakecolour.py','--variant',str(a.variant-2),'--src',a.o,'-o',a.o+'.c'],check=True);os.replace(a.o+'.c',a.o)

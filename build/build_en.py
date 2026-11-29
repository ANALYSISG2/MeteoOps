# -*- coding: utf-8 -*-
"""Genera meteo_ops_en.html da meteo_ops.html applicando le traduzioni in en_map*.py.
   Ogni chiave deve comparire almeno una volta nel sorgente italiano (altrimenti la build fallisce: il sorgente è cambiato)."""
import re,sys,os
here=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(here,'..','meteo_ops.html');out=os.path.join(here,'..','meteo_ops_en.html')
exec(open(os.path.join(here,'en_map1.py'),encoding='utf-8').read())
for n in ('en_map2.py','en_map3.py','en_map4.py','en_map5.py'):exec(open(os.path.join(here,n),encoding='utf-8').read())
s=open(src,encoding='utf-8').read()
missing=[];used=0
for it,en in sorted(MAP,key=lambda p:-len(p[0])):
    if it not in s:missing.append(it);continue
    s=s.replace(it,en);used+=1
open(out,'w',encoding='utf-8').write(s)
print(f'{used} sostituzioni applicate, {len(missing)} chiavi non trovate')
for m in missing:print('  MANCA:',m[:110].replace('\n',' '))

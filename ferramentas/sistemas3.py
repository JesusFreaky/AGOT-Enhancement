"""Tabela de peso por sistema e eventos que ninguem alcanca."""
import os,re
import ck2lib as L, edita as X
from sistemas import SYS
T={}
for d in('events','decisions','common','history/titles','history/characters'):
    for r,_,fs in os.walk(os.path.join(L.MOD,d)):
        if re.search(r'landed_titles|dynasties|cultures',r): continue
        for f in fs:
            if f.endswith('.txt'): T[os.path.relpath(os.path.join(r,f),L.MOD).replace('\\','/')]=X.le(os.path.join(r,f))
cham={}; donos={}; auto=set(); corpo={}
RID=re.compile(r'(?:event|EVENT)\s*=\s*\{?\s*(?:id\s*=\s*)?([\w\-]+\.\d+|\d{3,})')
raiz=set()
for f,t in T.items():
    s=re.sub(r'#[^\n]*','',t)
    if f.startswith('events/'):
        for n in X.arv(t).v:
            i=n.g('id') if n.b() else None
            if not i or not (n.k or '').endswith('event'): continue
            i=i.v; donos[i]=f; b=re.sub(r'#[^\n]*','',t[n.a:n.z]); corpo[i]=n
            cham[i]=set(RID.findall(b)); 
            if not n.g('is_triggered_only'): auto.add(i)
    else:
        raiz|=set(RID.findall(s))
        if 'on_actions' in f: raiz|=set(re.findall(r'(?<![\w.])([\w\-]+\.\d+|\d{3,})(?![\w.])',s))
vis=set(); p=[i for i in(raiz|auto) if i in donos]
while p:
    i=p.pop()
    if i in vis: continue
    vis.add(i); p+= [j for j in cham[i] if j in donos and j not in vis]
fora=[i for i in donos if i not in vis]
print('eventos',len(donos),'fora de alcance',len(fora),fora[:40])
OA=X.arv(T['common/on_actions/00_on_actions.txt']); 
for k,(ef,_,_) in SYS.items():
    fs=[f for f in T if f.startswith('events/') and re.search(ef,f[7:])]; ids=[i for i in donos if donos[i] in fs]
    a=[i for i in ids if i in auto]; larg=[i for i in a if not any(corpo[i].g(x) for x in('only_playable','only_rulers','only_independent','trait','religion','culture','culture_group','has_character_flag','has_global_flag','has_flag','graphical_culture'))]
    print(k,'| linhas',sum(T[f].count('\n') for f in fs),'| eventos',len(ids),'| sozinhos',len(a),'| sem filtro largo',len(larg),'| fora',[i for i in fora if i in ids])

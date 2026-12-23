"""Padroes nas decisoes dos sistemas: custo sem exigencia, ganho sem trava, modificador vazio, nunca usada pela IA."""
import os,re,sys
import ck2lib as L, edita as X
from sistemas import SYS,efeitos
D={}
for f in sorted(os.listdir(os.path.join(L.MOD,'decisions'))):
    if f.endswith('.txt'):
        t=X.le(os.path.join(L.MOD,'decisions',f))
        for g in X.arv(t).v:
            for n in (g.v if g.b() else ()):
                if n.b() and n.k: D[n.k]=(f,n,t)
mods={}
for f in os.listdir(os.path.join(L.MOD,'common','event_modifiers')):
    if f.endswith('.txt'):
        for n in X.arv(X.le(os.path.join(L.MOD,'common','event_modifiers',f))).v:
            if n.b(): mods[n.k]=[x.k for x in n.v if x.k not in('icon','is_visible','stacking','show_only')]
RX='|'.join(v[1]+'|'+v[2] for v in SYS.values())
def corpo(t,n): return re.sub(r'\s+',' ',re.sub(r'#[^\n]*','',t[n.a:n.z])) if n else ''
A,B,C,E,F=[],[],[],[],[]
for k,(f,n,t) in D.items():
    e=n.g('effect'); al=corpo(t,n.g('allow'))+corpo(t,n.g('potential'))+corpo(t,n.g('from_potential')); fx=efeitos(e) if e else []
    if not(re.search(RX,k,re.I) or re.search(RX,f,re.I)): continue
    cu={}
    for a,b,h in fx:
        if a in('wealth','treasury','prestige','piety') and b and re.fullmatch(r'-?[\d.]+',b): cu.setdefault(a,[]).append(float(b))
    for a,v in cu.items():
        if min(v)<0 and not re.search(r'\b(wealth|treasury|scaled_wealth)\b' if a in('wealth','treasury') else r'\b'+a+r'\b',al): A.append((k,f,a,min(v)))
        if max(v)>0 and not re.search(r'(had_character_flag|NOT = \{ ?has_character_(flag|modifier)|had_global_flag|NOT = \{ ?has_global_flag)',al): B.append((k,f,a,max(v)))
    w=n.g('ai_will_do'); 
    if not w: C.append((k,f,'sem ai_will_do'))
    elif (w.g('factor') and w.g('factor').v=='0') or (n.g('ai') and n.g('ai').v=='no'): E.append(k)
print('## custo que a decisao nao exige ter'); [print(x) for x in A]
print('## ganho sem espera'); [print(x) for x in B]
print('## sem ai_will_do'); [print(x) for x in C]
print('## IA nunca usa:',' '.join(E))
T={f:X.le(os.path.join(L.MOD,'events',f)) for f in os.listdir(os.path.join(L.MOD,'events')) if f.endswith('.txt')}
allt=re.sub(r'#[^\n]*','','\n'.join(T.values())+'\n'.join(D[k][2] for k in D))
for m,v in mods.items():
    if not v and re.search(r'name\s*=\s*"?'+re.escape(m)+r'\b',allt) and not re.search(r'has_(character|province|holding|dynasty)_modifier\s*=\s*'+re.escape(m)+r'\b',allt): F.append(m)
print('## modificadores aplicados, sem efeito e que nada consulta:',len(F),' '.join(F))

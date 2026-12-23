import os,sys,hashlib,difflib
MB=sys.argv[1]; O=r'C:/Paradox Workshop/Oficina de Mods - CK2/A Game of Thrones'; N=r'C:/Paradox Workshop/Oficina de Mods - CK2/Repositorio AGOT Enhancement/mod/AGOT Enhancement'
def idx(r): return {os.path.relpath(os.path.join(d,f),r).replace('\\','/').lower():os.path.join(d,f) for d,_,fs in os.walk(r) for f in fs}
m,o,n=idx(MB),idx(O),idx(N); rd=lambda p:open(p,'rb').read()
T=('.txt','.csv','.gui','.gfx','.lua','.map','.asset')
def ln(b): return [x.strip() for x in b.decode('cp1252','replace').replace('\r','').split('\n') if x.strip()]
def dif(a,b):
    x=y=0
    for t,i,j,k,l in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
        if t!='equal': y+=j-i; x+=l-k
    return x,y
import collections
def dc(a,b):
    A,B=collections.Counter(a),collections.Counter(b); return sum((B-A).values()),sum((A-B).values())
new=[k for k in m if k not in o]; print('arquivos',len(m),'novos',len(new),'sobrescrevem',len(m)-len(new))
print('--novos'); 
c=collections.Counter(os.path.dirname(k)+' '+os.path.splitext(k)[1] for k in new)
for k,v in sorted(c.items()): print(v,k)
for k in sorted(new):
    if k.endswith(T): print('N',k,len(ln(rd(m[k]))))
print('--sobrescritos: igual / so espacos / +linhas -linhas vs AGOT | nosso alterado?')
eq=0
for k in sorted(m):
    if k in o:
        a,b=rd(o[k]),rd(m[k])
        noss='nosso=orig' if k in n and rd(n[k])==a else 'NOSSO MUDOU' if k in n else 'NOSSO SEM'
        if a==b: eq+=1; continue
        if not k.endswith(T): print('B',k,noss); continue
        A,B=ln(a),ln(b); p,q=dc(A,B); print('S',k,'+%d -%d de %d'%(p,q,len(A)),noss)
print('identicos ao AGOT',eq)

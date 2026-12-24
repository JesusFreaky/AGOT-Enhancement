"""Resume um save de observador: marcas da historia, destinos, guerras, sociedades, bichos, ambicoes e focos.
Uso: python -B mede_partida.py save.ck2 [...]   (so leitura)"""
import re,sys,collections
from mede_ia import le,bloco,TR,parse,tok,g
K={'Robb':0}
NOMES='''1059 Catelyn|3059 ?|4059 ?|5059 ?|6059 Sansa|7059 ?|8059 ?|9059 Rickon|1002059 Jon|77041 Daenerys|125009 Aegon|4190 Cersei|5190 Tyrion|3190 ?|7190 Kevan|7253 Margaery|2107 Euron|3107 ?|1107 ?|7107 Asha|4107 Aeron|202081092 Qyburn'''
IDS=dict(x.split(' ',1) for x in NOMES.split('|'))
def pessoas(t): return {}
def main(p):
    data,t,C=le(p);print('=====',data,len(t)//10**6,'MB')
    V={i:b for i,b in C.items() if '\td_d=' not in b};print('vivos',len(V),'no save',len(C))
    fl=bloco(t,'flags');print('marcas:',' '.join('%s=%s'%x for x in re.findall(r'(\w+)=([\d.]+)',fl) if re.match('(eu|ln|sd|cd|yg|ls|jw|qt|rw|pw|dp|dn|sv)_|aegon|long|second|dorn|purple|red_w|asoiaf|others|eastern',x[0])))
    # marcas de personagem das cadeias
    c=collections.Counter(f for b in C.values() for f in re.findall(r'\t((?:eu|ln|sd|cd|yg|ls|jw|qt|rw|pw)_\w+)=\d',b));print('marcas de pessoas:',dict(c))
    T={}
    for m in re.finditer(r'(?ms)^\t\t([ekdcb]_[\w-]+)=\n\t\t\{(.*?)^\t\t\}',bloco(t,'title')):
        q=re.search(r'\n\t\t\tholder=(\d+)',m[2]);T[m[1]]=q[1] if q else None
    nm=lambda i:(re.search(r'bn="([^"]*)"',C[i]) or [0,'?'])[1] if i in C else '-'
    print('reinos:',', '.join('%s=%s(%s)'%(k,nm(v),v) for k,v in T.items() if v and k[0] in 'ek' and not re.search('rebel|bank|company|others',k)))
    for i in IDS:
        b=C.get(i)
        if b:
            d=re.search(r'\td_d="([^"]*)"',b);cd=re.search(r'\tcod=(\w+)|\tdeath_reason=(\w+)',b);h=re.search(r'\thost=(\d+)|\temp=(\d+)',b)
            print('  ',i,nm(i),'morreu %s %s'%(d[1],cd[0].strip() if cd else '') if d else 'vivo','preso' if '\tpris' in b else '','em '+nm(h[1] or h[2]) if h else '')
    # tracos nossos
    n=collections.Counter()
    for b in V.values():
        q=re.search(r'\ttr=\{([^}]*)\}',b)
        for x in (q[1].split() if q else []):
            if int(x)-1<len(TR): n[TR[int(x)-1][0]]+=1
    print('tracos:',{k:v for k,v in n.items() if k.startswith(('ae_','direwolf','eagle','shadowcat','snow_bear','skinchanger')) or k in('squire','knight','page','bear','boar','raven','wolf')})
    # sociedades
    for m in re.finditer(r'(?ms)^\t\t\d+=\n\t\t\{(.*?)^\t\t\}',bloco(t,'society')):
        ty=re.search(r'\ttype="(\w+)"',m[1]);r=[(a,int(x),float(y)) for a,x,y in re.findall(r'character=(\d+)\s+society_rank=(\d)\s+society_currency=(-?[\d.]+)',m[1])]
        viv=[x for x in r if x[0] in V];q=re.search(r'leader=(\d+)',m[1])
        print('  sociedade',ty and ty[1],'membros',len(r),'vivos',len(viv),'postos',dict(sorted(collections.Counter(x[1] for x in viv).items())),'moeda max',max([x[2] for x in viv] or [0]),'lider',q and nm(q[1]))
    for x in ('ambition','focus','plot'):
        print(x,dict(collections.Counter(re.findall(r'(?m)^\t\ttype="(\w+)"|^\t\ttype=(\w+)',t) and [a for a in re.findall(r'(?ms)^\tactive_%s=\n\t\{\n\t\ttype="?(\w+)'%x,t)]).most_common(40)))
    m=collections.Counter(re.findall(r'modifier="?((?:af|ko|wc|ae|sd|ln)_\w+|(?:small|normal|grand)_tourny_\w+)',t));print('modificadores:',dict(m))
    print('feitas:',dict(collections.Counter(re.findall(r'\t(obj_ae_\w+_done|ko_\w+|wc_\w+|af_(?!seen)\w+)=\d',t)).most_common(60)))
    gs=re.findall(r'(?ms)^\tactive_war=\n\t\{\n\t\tname="([^"]*)"',t);print('guerras ativas',len(gs),gs[:14],'passadas',len(re.findall(r'(?m)^\tprevious_war=',t)))
if __name__=='__main__':
    for p in sys.argv[1:]: main(p)

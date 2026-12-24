"""Mede num save como a IA administra: ouro parado, obras feitas e conselheiros.
Uso: python -B mede_ia.py save.ck2 [save2.ck2 ...]   (so leitura)"""
import re,sys,os,collections
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mod','AGOT Enhancement')
ATT=['diplomacy','martial','stewardship','intrigue','learning']
JOB={'job_chancellor':0,'job_marshal':1,'job_treasurer':2,'job_spymaster':3,'job_spiritual':4,'job_castellan':2,'job_physician':4}
def tok(t): return re.findall(r'"[^"]*"|[{}=]|[^\s{}="]+',t)
def parse(T,i=0):
    r=[]
    while i<len(T):
        a=T[i]
        if a=='}': return r,i+1
        if a=='{': v,i=parse(T,i+1);r.append((None,v));continue
        if i+1<len(T) and T[i+1]=='=':
            if T[i+2]=='{': v,i=parse(T,i+3)
            else: v=T[i+2];i+=3
            r.append((a,v));continue
        r.append((None,a));i+=1
    return r,i
def tracos():
    L=[]
    for f in sorted(os.listdir(M+'/common/traits')):
        if not f.endswith('.txt'): continue
        t=re.sub(r'#.*','',open(M+'/common/traits/'+f,encoding='cp1252').read())
        for k,v in parse(tok(t))[0]:   # conta tambem os tracos escritos numa linha so
            if k: L.append((k,[sum(int(float(x)) for q,x in v if q==a) for a in ATT]))
    return L
def g(b,k,p=None): return next((v for a,v in b if a==k),p)
def bloco(t,nome):
    i=t.index('\n\t%s=\n\t{'%nome);return t[i:t.index('\n\t}',i)+3]
def le(p):
    t=open(p,encoding='cp1252',errors='replace').read()
    data=re.search(r'date="([\d.]+)"',t)[1]
    C={}
    for m in re.finditer(r'(?ms)^\t\t(\d+)=\n\t\t\{(.*?)^\t\t\}',bloco(t,'character')): C[m[1]]=m[2]
    return data,t,C
def pc(v,q): v=sorted(v);return v[min(len(v)-1,int(len(v)*q))] if v else 0
TR=tracos()
def attr(b):
    q=re.search(r'\tatt=\{([^}]*)\}',b);v=[int(x) for x in q[1].split()] if q else [0]*5
    q=re.search(r'\ttr=\{([^}]*)\}',b)
    for x in (q[1].split() if q else []):
        i=int(x)-1
        if 0<=i<len(TR): v=[a+c for a,c in zip(v,TR[i][1])]
    return v
def mede(p):
    data,t,C=le(p);print('=====',data,os.path.basename(p))
    # titulos: dono e nivel
    dono=collections.defaultdict(list)
    for m in re.finditer(r'(?ms)^\t\t(\w)_([\w-]+)=\n\t\t\{(.*?)^\t\t\}',bloco(t,'title')):
        q=re.search(r'\n\t\t\tholder=(\d+)',m[3])
        if q: dono[q[1]].append(m[1])
    ordem='bcdke'
    G=collections.defaultdict(list);R=collections.defaultdict(list)
    for i,ts in dono.items():
        b=C.get(i)
        if not b or re.search(r'\td_d=',b): continue
        n=max(ts,key=ordem.index)
        w=re.search(r'\twealth=(-?[\d.]+)',b);x=re.search(r'\tlastmonthincome=(-?[\d.]+)',b)
        G[n].append(float(w[1]) if w else 0);R[n].append(float(x[1]) if x else 0)
    for n in 'cdke':
        v=G[n];print(n,'n',len(v),'ouro p25/50/75/90',[round(pc(v,q)) for q in(.25,.5,.75,.9)],'>=250: %d%%'%(100*sum(x>=250 for x in v)/max(1,len(v))),'>=600: %d%%'%(100*sum(x>=600 for x in v)/max(1,len(v))),'divida: %d%%'%(100*sum(x<0 for x in v)/max(1,len(v))),'renda50 %.1f'%pc(R[n],.5),'total',round(sum(v)))
    # construcoes
    pv=t[t.index('\n\tprovinces='):t.index('\n\ttitle=\n')]
    k=collections.Counter(re.findall(r'\n\t+((?:ca|ct|tp|tb)_\w+)=yes',pv));print('construcoes',sum(k.values()))
    f=collections.Counter(re.sub(r'_\d$','',a) for a in k.elements());print({a:c for a,c in f.most_common(45)})
    # conselho. Conselheiro com terra tem emp= ele mesmo: o patrao dele e o suserano do titulo principal
    lig={};hol={}
    for m in re.finditer(r'(?ms)^\t\t(\w_[\w-]+)=\n\t\t\{(.*?)^\t\t\}',bloco(t,'title')):
        h=re.search(r'\tholder=(\d+)',m[2]);q=re.search(r'\n\t\t\tliege=(?:"?(\w[\w-]+)"?|\s*\{\s*title="?([\w-]+))',m[2])
        hol[m[1]]=h and h[1];lig[m[1]]=(q[1] or q[2]) if q else None
    porpes=collections.defaultdict(list)
    for x,h in hol.items():
        if h: porpes[h].append(x)
    def suserano(i):
        for r in 'ekdcb':
            for x in porpes[i]:
                if x[0]==r and lig[x] and hol.get(lig[x]) not in(None,i): return hol[lig[x]]
            if any(x[0]==r for x in porpes[i]): return None
    J=collections.defaultdict(dict);corte=collections.defaultdict(list)
    for i,b in C.items():
        if re.search(r'\td_d=',b): continue
        e=re.search(r'\temp=(\d+)',b);h=re.search(r'\thost=(\d+)',b)
        q=re.search(r'\tjob="(\w+)"',b)
        e=suserano(i) if i in porpes else e and e[1]
        if q and e: J[e][q[1]]=(attr(b)[JOB[q[1]]],i) if q[1] in JOB else (0,i)
        if h and not q and i not in dono and not re.search(r'\tprisoner=|\timprisoned',b): corte[h[1]].append((i,b))
    for j,a in JOB.items():
        vago=fraco=troca=n=0;val=[]
        for i,ts in dono.items():
            if max(ts,key=ordem.index)=='b' or i not in C or re.search(r'\td_d=',C[i]) or not re.search(r'\tgov=',C[i]) or re.search(r'\tgov="?(ruin|wildling_feudal|winter|NW|KG)_government',C[i]): continue # governos sem conselho
            n+=1;x=J[i].get(j)
            cand=max([attr(b)[a] for _,b in corte.get(i,[])]+[0])
            if not x: vago+=1
            else: val.append(x[0]);fraco+=x[0]<8
            if cand>=12 and (not x or x[0]<8): troca+=1
        print(j,'n',n,'vago',vago,'media %.1f'%(sum(val)/max(1,len(val))),'fraco<8',fraco,'havia melhor na corte',troca)
if __name__=="__main__":
    for p in sys.argv[1:]: mede(p)

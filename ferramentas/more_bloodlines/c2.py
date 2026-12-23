import sys,os,re,collections,json,difflib
sys.path.insert(0,'ferramentas'); import edita as X
MB=sys.argv[1]; O='../A Game of Thrones'; N='mod/AGOT Enhancement'
def idx(r): return {os.path.relpath(os.path.join(d,f),r).replace('\\','/').lower():os.path.join(d,f) for d,_,fs in os.walk(r) for f in fs if f.endswith(('.txt','.csv','.gfx'))}
m,o,n=idx(MB),idx(O),idx(N); rd=lambda p:open(p,encoding='cp1252',errors='replace').read()
def titulos(d):
    s=set()
    for k,p in d.items():
        if k.startswith('common/landed_titles/'): s|=set(re.findall(r'(?m)^\s*([ekdcb]_[\w\-]+)\s*=\s*\{',rd(p)))
    return s
over=dict(o); over.update(m)
tA,tN,tM=titulos(o),titulos(n),titulos(over); cut=tA-tN; print('titulos AGOT',len(tA),'nosso',len(tN),'cortados',len(cut),'novos MB',len(tM-tA)); 
nv=tM-tA; print('novos por nivel',collections.Counter(t[0] for t in nv),sorted(t for t in nv if t[0] in 'ekd')[:90])
res=json.load(open('auditoria/etapa6_resultado.json',encoding='utf-8')); evR=set(res['removidos']); scR=set(res['scripts'])
adj=[]
tk=re.compile(r'[\w.\-]+')
hit=collections.defaultdict(collections.Counter); evh=collections.defaultdict(set); sch=collections.defaultdict(set)
for k,p in m.items():
    if not k.endswith('.txt') or k.startswith(('history/','map/','interface/','localisation/')): continue
    L=[re.sub('#.*','',x).strip() for x in rd(p).split('\n')]
    if k in o:
        c=collections.Counter(re.sub('#.*','',x).strip() for x in rd(o[k]).split('\n')); Z=[]
        for x in L:
            if c[x]>0: c[x]-=1
            else: Z.append(x)
        L=Z
    for x in L:
        for t in tk.findall(x):
            if t in cut: hit[k][t]+=1
            if t in evR and ('.' in t or 'id =' in x): evh[t].add(k)
            if t in scR: sch[t].add(k)
print('LINHAS NOVAS QUE CITAM TITULO CORTADO',sum(sum(c.values()) for c in hit.values())); 
for k,c in sorted(hit.items(),key=lambda z:-sum(z[1].values())): print('  ',k,sum(c.values()),c.most_common(6))
print('EVENTO QUE TIRAMOS',{t:sorted(v) for t,v in evh.items()}); print('SCRIPT QUE TIRAMOS',{t:sorted(v) for t,v in sch.items()})
# provincias
T={}
for r,nm in((o,'A'),(n,'N'),(over,'M')): T[nm]={int(re.match(r'history/provinces/(\d+)',k)[1]):k for k in r if re.match(r'history/provinces/\d+',k)}
np=sorted(set(T['M'])-set(T['A'])); cp=set(T['A'])-set(T['N']); print('provincias com historia: AGOT',len(T['A']),'nosso',len(T['N']),'MB novas',len(np)); print('MB altera provincia que cortamos',len([k for k in m if re.match(r'history/provinces/(\d+)',k) and int(re.match(r'history/provinces/(\d+)',k)[1]) in cp]))
for i in np: 
    z=X.arv(X.le(over[T['M'][i]])); t=z.g('title'); print(i,t.v if t else None,(z.g('culture') or z.g('religion') or t).v,end='; ')
print()
# eventos
defs=collections.defaultdict(list); mt=[]; sem=[]
callev=collections.Counter()
for k,p in over.items():
    if not k.endswith('.txt') or not k.startswith('events/'): continue
    for e in X.arv(X.le(p)).v:
        if not e.b() or not e.k or not e.k.endswith('event'): continue
        i=e.g('id'); i=i.v if i else None; defs[i].append(k)
        if k in m and k not in o:
            tr=e.g('is_triggered_only')
            if not(tr and tr.v=='yes'): 
                q=[x.k+'='+str(x.v)[:14] for x in e.v if not x.b() and x.k in('only_rulers','only_playable','only_independent','has_character_flag','culture','religion','min_age','has_global_flag','is_friendly')]
                mb=e.g('mean_time_to_happen'); mt.append((i,k,bool(mb),q))
print('eventos total',len(defs),'novos',sum(all(f in m and f not in o for f in v) for v in defs.values()),'IDs repetidos',[(i,v) for i,v in defs.items() if len(v)>1 and any(f in m for f in v)][:30])
print('rodam sozinhos nos arquivos novos',len(mt),'sem tempo medio',sum(not z[2] for z in mt),'sem filtro de cabecalho',sum(not z[3] for z in mt)); print(collections.Counter(z[1] for z in mt).most_common(20)); print('exemplos sem tempo',[z for z in mt if not z[2]][:12])
bad=collections.defaultdict(set)
for k,p in m.items():
    if not k.endswith('.txt') or not k.startswith(('events/','decisions/','common/')): continue
    for x in X.arv(X.le(p)).anda():
        if x.k=='id' and not x.b() and x.p.k and x.p.k.endswith('event') and x.p.p is not None and x.p.p.k and x.v not in defs: bad[x.v].add(k)
print('chamadas a evento inexistente',len(bad),{a:sorted(b)[:2] for a,b in list(bad.items())[:40]})
bl=set(json.load(open(sys.argv[2]))) if len(sys.argv)>2 else set()

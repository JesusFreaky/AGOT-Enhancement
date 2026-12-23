import sys,os,re,collections,json
sys.path.insert(0,'ferramentas'); import edita as X
MB=sys.argv[1]; O='../A Game of Thrones'; N='mod/AGOT Enhancement'
def chars(r,over=None):
    D={};dup=[]
    fs={f.lower():r+'/history/characters/'+f for f in os.listdir(r+'/history/characters')}
    if over: fs.update({f.lower():over+'/history/characters/'+f for f in os.listdir(over+'/history/characters')})
    for f,p in fs.items():
        for c in X.arv(X.le(p)).v:
            if not c.b() or not c.k or not c.k.isdigit(): continue
            d=dict(f=f,pai=None,mae=None,nas=None,mor=None,bl=[],nome=(c.g('name').v if c.g('name') else ''))
            for x in c.v:
                if x.k in('father','mother') and not x.b(): d['pai' if x.k=='father' else 'mae']=x.v
                if x.b() and x.k and re.match(r'\d+\.\d+\.\d+$',x.k):
                    y=int(x.k.split('.')[0])
                    for z in x.anda():
                        if z.k=='birth': d['nas']=y
                        elif z.k=='death': d['mor']=y
                        elif z.k=='type' and z.p.k=='create_bloodline': d['bl'].append((z.v,y))
            if c.k in D: dup.append((c.k,D[c.k]['f'],f))
            D[c.k]=d
    return D,dup
A,da=chars(O); N_,_=chars(N); M,dm=chars(O,MB)
R=set(A)-set(N_); novos=set(M)-set(A)
print('AGOT',len(A),'nosso',len(N_),'nos tiramos',len(R),'| AGOT+MB',len(M),'novos',len(novos),'sumiram',len(set(A)-set(M)),'dup AGOT',len(da),'dup MB novos',[d for d in dm if d not in da][:20])
print('novos mortos antes de 7898',sum((M[i]['mor'] or 9999)<7898 for i in novos),'nascidos antes de 7000',sum((M[i]['nas'] or 9999)<7000 for i in novos), 'pais dos novos que nos tiramos',sum(M[i]['pai'] in R or M[i]['mae'] in R for i in novos))
print('id novo do MB = id que usamos com outro personagem',[i for i in novos if i in N_][:20])
BK=[7898,7999,8096,8129,8195,8283,8298]
F=collections.defaultdict(list); G=collections.defaultdict(list)
for i,d in M.items():
    for q in(d['pai'],d['mae']):
        if q: G[q].append(i)
    if d['pai']: F[d['pai']].append(i)
def desc(i):
    s={i};p=[i]
    while p:
        for j in G[p.pop()]:
            if j not in s: s.add(j);p.append(j)
    return s
oldbl={t for d in A.values() for t,_ in d['bl']}
cat=collections.Counter(); exc=[]; ti=[]
for i,d in M.items():
    for t,y in d['bl']:
        novo='nova' if t not in oldbl else 'AGOT'
        ds=desc(i); vivos=[j for j in ds if (M[j]['mor'] or 9999)>=7898 and (M[j]['nas'] or 0)<=8300]
        est='fundador vive em ou depois de 7898' if (d['mor'] or 9999)>=7898 else 'fundador morto antes'
        if est.endswith('antes'): est+=' COM descendente' if vivos else ' SEM descendente'
        if i in R: est+=' (nos tiramos o fundador)'
        cat[(novo,est)]+=1
        if 'SEM' in est: ti.append(t)
for k,v in sorted(cat.items()): print(v,k)
print('sem descendente',ti[:80])
print('fundadores mais antigos',sorted((d['nas'] or 0,d['nome'].strip('"'),d['bl'][0][0]) for d in M.values() if d['bl'])[:25])
bf={t for d in M.values() for t,_ in d['bl']}; json.dump(sorted(bf),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bf.json'),'w'))
for q in('greyiron','justman','teague','hyrkoon'): print(q,[(i,d['nome'],d['nas'],t) for i,d in M.items() for t,_ in d['bl'] if q in t.lower()], 'no nosso:',[t for d in N_.values() for t,_ in d['bl'] if q in t.lower()])
for f in sorted({M[i]['f'] for i in novos}): print('  novos em',f,sum(M[i]['f']==f for i in novos),end=';')

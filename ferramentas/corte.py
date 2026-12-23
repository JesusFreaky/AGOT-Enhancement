"""Corte alem das Bone Mountains: titulos, provincias, personagens, culturas, religioes e tudo que cita algo da area."""
import ck2lib as L, fronteira as F, csv, os, re, collections
DT=re.compile(r'^\d+\.\d+\.\d+$'); OUT=os.path.join(L.REPO,'auditoria')
def grava(nome,cab,lin):
    with open(os.path.join(OUT,nome),'w',newline='',encoding='utf-8-sig') as h: w=csv.writer(h,delimiter=';'); w.writerow(cab); w.writerows(lin)
def pers(D):
    C={}
    for f in D:
        if f.startswith('history/characters/'):
            for n in D[f][0].v:
                if n.b() and n.k: C[n.k]=(n,f)
    return C
def main():
    r,nom=F.defs(); ef,D,pais,prov=F.base(); cut={p for p,(t,_,_) in prov.items() if F.cortado(pais,t)}
    ct={t for t in pais if F.cortado(pais,t)}
    cap={}
    for f in D:
        if f.startswith('common/landed_titles/'):
            for n,c in D[f][0].anda():
                if n.k in pais and n.b() and n.g('capital') and not n.g('capital').b(): cap[n.k]=(int(n.g('capital').v),f,n.l)
    tit=sorted(t for t,(p,_,_) in cap.items() if p in cut and t not in ct)
    grava('corte_titulos.csv',['titulo','pais_de_jure','situacao'],[(t,' > '.join(pais[t]),'dentro da area') for t in sorted(ct)]+[(t,' > '.join(pais[t]),'titular com capital na area: %s:%d'%cap[t][1:]) for t in tit])
    dest=ct|set(tit)
    cul=collections.defaultdict(set); rel=collections.defaultdict(set)
    for p,(t,n,f) in prov.items():
        for x,_ in n.anda():
            if x.k in('culture','religion') and not x.b(): (cul if x.k=='culture' else rel)[x.v].add(p)
    cc={c for c,s in cul.items() if s<=cut}; cr={c for c,s in rel.items() if s<=cut}
    C=pers(D); ho=collections.defaultdict(set)
    for f in D:
        if f.startswith('history/titles/'):
            t=f[15:-4]
            for x,_ in D[f][0].anda():
                if x.k=='holder' and not x.b() and x.v!='0': ho[x.v].add(t)
    cand=set()
    for i,(n,f) in C.items():
        h=ho.get(i,set()); c=n.g('culture'); fora=h-dest
        if fora: continue
        if h or (c and c.v in cc): cand.add(i)
    # parentes sem titulo fora, das mesmas familias e arquivos
    arq={f for f,q in collections.Counter(C[i][1] for i in cand).items() if q>=20}
    muda=True
    while muda:
        muda=False
        for i,(n,f) in C.items():
            if i in cand or ho.get(i,set())-dest or f not in arq: continue
            if any(x.k in('father','mother') and not x.b() and x.v in cand for x,_ in n.anda()) or f.split('/')[-1] in('yi_ti.txt','leng.txt','moraq.txt','asshai.txt','jogos_nhai.txt','nghai.txt','asabhad.txt'): cand.add(i); muda=True
    laco=[]
    for i,(n,f) in C.items():
        if i in cand: continue
        for x,_ in n.anda():
            if x.k in('father','mother','employer','add_spouse','add_consort','real_father') and not x.b() and x.v in cand: laco.append((i,n.g('name').v if n.g('name') else '',f,x.l,x.k,x.v))
    grava('corte_personagens.csv',['id','nome','cultura','arquivo','linha','titulos'],[(i,C[i][0].g('name').v if C[i][0].g('name') else '',C[i][0].g('culture').v if C[i][0].g('culture') else '',C[i][1],C[i][0].l,' '.join(sorted(ho.get(i,())))) for i in sorted(cand,key=lambda i:(C[i][1],C[i][0].l))])
    grava('corte_lacos.csv',['personagem_que_fica','nome','arquivo','linha','relacao','personagem_que_sai'],laco)
    dyn=collections.defaultdict(set)
    for i,(n,f) in C.items():
        if n.g('dynasty'): dyn[n.g('dynasty').v].add(i)
    dc={d for d,s in dyn.items() if d not in('0','none','NONE') and s<=cand}
    # regioes geograficas
    reg={n.k:n for n in D['map/geographical_region.txt'][0].v}; memo={}
    def provs(k):
        if k in memo: return memo[k]
        memo[k]=set(); n=reg.get(k); s=set()
        for x in (n.v if n else ()):
            for y in x.v if x.b() else ():
                if x.k=='regions': s|=provs(y.v)
                elif x.k=='provinces': s.add(int(y.v)) if y.v.isdigit() else 0
                else: s|={p for p,(t,_,_) in prov.items() if t==y.v or y.v in pais.get(t,[])}
        memo[k]=s; return s
    rcut={k for k in reg if provs(k)&prov.keys() and provs(k)&prov.keys()<=cut}; rpar={k for k in reg if provs(k)&cut and k not in rcut}
    # locais sagrados
    hs=[]; todos=collections.Counter()
    for f in D:
        if f.startswith('common/landed_titles/'):
            for x,c in D[f][0].anda():
                if x.k=='holy_site':
                    t=next((p.k for p in reversed(c) if p.k),None); todos[x.v]+=1
                    if t in ct: hs.append((x.v,t,f,x.l))
    hsc=collections.Counter(h[0] for h in hs)
    grava('corte_locais_sagrados.csv',['religiao','titulo','arquivo','linha','restam_fora_da_area'],[h+(todos[h[0]]-hsc[h[0]],) for h in sorted(hs)])
    # citacoes
    ref=[]
    for f in D:
        if f.startswith(('common/landed_titles/','history/titles/','history/characters/','history/provinces/','map/','interface/')) : continue
        tp='/'.join(f.split('/')[:2]) if f.startswith('common') else f.split('/')[0]
        for x,c in D[f][0].anda():
            v=None if x.b() else x.v; q=None
            if x.k in dest: q=('titulo',x.k)
            elif v in dest: q=('titulo',v)
            elif x.k=='region' and v in rcut: q=('regiao',v)
            elif x.k in('province_id','capital','location','province') and v and v.isdigit() and int(v) in cut: q=('provincia',v)
            elif x.k and x.k.isdigit() and x.b() and int(x.k) in cut and f.startswith(('events','decisions','common/scripted','common/cb','common/obj')): q=('provincia',x.k)
            elif f.startswith('common/trade_routes') and x.k is None and v and v.isdigit() and int(v) in cut: q=('provincia',v)
            elif x.k in('culture','graphical_culture','true_culture') and v in cc: q=('cultura',v)
            elif x.k in('religion','true_religion','secret_religion','set_holy_site','remove_holy_site') and v in cr: q=('religiao',v)
            elif x.k and x.k[:2]=='c_' and x.k[2:] in cand: q=('personagem',x.k[2:])
            elif x.k in('character','holder','id','who') and v in cand and not(x.k=='id' and f.startswith('events')): q=('personagem',v)
            elif x.k=='dynasty' and v in dc: q=('dinastia',v)
            if q:
                top=next((p for p in c if p.k),x); 
                if len(c)>1 and c[1].k in('decisions','targetted_decisions','targeted_decisions','settlement_decisions','title_decisions') and len(c)>2: top=c[2]
                i=top.g('id') if top.b() and f.startswith('events') else None
                ref.append((tp,f,x.l,i.v if i and not i.b() else top.k,q[0],q[1]))
    grava('corte_referencias.csv',['tipo','arquivo','linha','bloco','especie','citado'],ref)
    print('titulos na area',collections.Counter(t[0] for t in ct),'titulares',tit)
    print('provincias',len(cut),'culturas so da area',{c:len(s) for c,s in cul.items() if c in cc}); print('culturas divididas',{c:(len(s&cut),len(s-cut)) for c,s in cul.items() if s&cut and s-cut})
    print('religioes so da area',{c:len(s) for c,s in rel.items() if c in cr}); print('religioes divididas',{c:(len(s&cut),len(s-cut)) for c,s in rel.items() if s&cut and s-cut})
    print('personagens',len(cand),'de',len(C),collections.Counter(C[i][1].split('/')[-1] for i in cand).most_common(30)); print('lacos',len(laco),collections.Counter(l[4] for l in laco)); m=[(i,C[i][0].g('name').v if i in C and C[i][0].g('name') else '?',sorted(ho[i]&dest)[:3],sorted(ho[i]-dest)[:3]) for i in ho if ho[i]&dest and ho[i]-dest]; print('titulares fora+dentro',len(m),m)
    print('dinastias so da area',len(dc)); print('regioes inteiras',sorted(rcut)); print('regioes parciais',sorted(rpar))
    print('sagrados',len(hs),{k:(v,todos[k]-v) for k,v in hsc.items()})
    print('citacoes',len(ref),collections.Counter(r[0] for r in ref).most_common()); print(collections.Counter(r[4] for r in ref)); print('por bloco');
    for t in sorted({r[0] for r in ref}): print(' ',t,len({r[3] for r in ref if r[0]==t}),collections.Counter(r[1].split('/')[-1] for r in ref if r[0]==t).most_common(12))
    print('CB',sorted({r[3] for r in ref if r[0]=='common/cb_types'})); print('DEC',sorted({r[3] for r in ref if r[0]=='decisions'})); print('OA',sorted({(r[3],r[5]) for r in ref if r[0]=='common/on_actions'})); print('BM',[r for r in ref if r[0]=='common/bookmarks'])
    gu=[]
    for f in D:
        if f.startswith('history/wars/'):
            for x,_ in D[f][0].anda():
                if not x.b() and (x.v in dest or x.v in cand): gu.append((f,x.l,x.k,x.v))
    print('guerras historicas',len({g[0] for g in gu}),sorted({g[0] for g in gu})[:40])
if __name__=='__main__': main()

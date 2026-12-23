"""Poda do history: quem morre antes de 7898, tres geracoes de antepassados, linhagens e personagens antigos citados por ID."""
import ck2lib as L, corte as K, csv, re, collections
DT=re.compile(r'^\d+\.\d+\.\d+$'); d=lambda s:tuple(map(int,s.split('.'))); INI=(7898,1,1)
def conjuntos(D):
    C=K.pers(D); P={}
    for i,(n,f) in C.items():
        b=m=None
        for x in n.v:
            if x.k and DT.match(x.k) and x.b():
                if x.g('birth') and not b: b=d(x.k)
                if x.g('death'): m=min(m or d(x.k),d(x.k))
        g=lambda k:n.g(k).v if n.g(k) and not n.g(k).b() else None
        P[i]=dict(b=b or (0,),m=m or (99999,),f=g('father'),mo=g('mother'),n=g('name'),dy=g('dynasty'),arq=f,l=n.l)
    vivos={i for i,p in P.items() if p['b']<=INI<p['m']}; depois={i for i,p in P.items() if p['b']>INI}; velhos=set(P)-vivos-depois
    anc=set(); fr=set(vivos)
    for _ in range(3):
        fr={P[i][k] for i in fr for k in('f','mo') if P[i][k] in P}; anc|=fr
    # posteriores cujo pai ou mae morreu antes de 7898
    post={P[i][k] for i in depois for k in('f','mo') if P[i][k] in velhos}
    fica=vivos|depois|anc|post; sai=set(P)-fica
    # quem morreu mais de 200 anos antes nao e antepassado plausivel de gente viva em 7898
    fica-={i for i in fica if P[i]['m']<(7698,)}|{'450998'}; fica.add('450998'); sai=set(P)-fica
    return P,C,vivos,depois,anc,velhos,post,fica,sai
def main():
    ef,D=L.scripts('efetivo'); P,C,vivos,depois,anc,velhos,post,fica,sai=conjuntos(D)
    print('total',len(P),'vivos em 7898',len(vivos),'nascidos depois',len(depois),'mortos antes',len(velhos),'antepassados mantidos',len(anc&velhos),'pais de nascidos depois, ja mortos',len(post-anc),'FICAM',len(fica),'SAEM',len(sai))
    rel=collections.Counter()
    for i in fica:
        for x,_ in C[i][0].anda():
            if x.k in('father','mother','add_spouse','employer','killer','real_father','guardian','add_consort') and not x.b() and x.v in sai: rel[x.k]+=1
    print('citacoes de quem fica para quem sai',rel)
    ht=collections.Counter(); th=set(); tot=0; anc_h=collections.Counter()
    for f in D:
        if f.startswith('history/titles/'):
            ds=[(d(x.k),x) for x in D[f][0].v if x.k and DT.match(x.k) and x.b()]; ds.sort(key=lambda z:z[0]); a=[z for z in ds if z[0]<=INI]; ht['datas']+=len(ds); ht['datas ate 7898']+=len(a)
            if a: ht['titulos com mudancas antigas']+=1
            # o estado em 7898 precisa virar um unico bloco inicial
            est={}
            for _,x in a:
                for y in x.v: est[y.k]=y
            if len(a)>1: ht['titulos que precisam condensar o estado']+=1
            h=est.get('holder')
            if h and h.v in sai: anc_h[f]+=1
            for _,x in ds:
                for y in x.v:
                    if y.k=='holder' and y.v in sai and _>INI: ht['dono podado depois de 7898']+=1
    print('titulos',dict(ht),'dono em 7898 seria podado',len(anc_h),list(anc_h)[:12])
    gu=[f for f in D if f.startswith('history/wars/')]; gv=[f for f in gu if max([d(x.k) for x in D[f][0].v if x.k and DT.match(x.k)] or [(0,)])<=INI]; print('guerras',len(gu),'encerradas antes',len(gv))
    # fundadores
    filhos=collections.defaultdict(list)
    for i,p in P.items():
        if p['f']: filhos[p['f']].append(i)
        if p['mo']: filhos[p['mo']].append(i)
    bl={}
    for f in D:
        if f.startswith('common/bloodlines'):
            for n in D[f][0].v:
                if n.b(): bl[n.k]=(n.g('inheritance').v if n.g('inheritance') else 'all_descendants',n.g('allow_bastards').v if n.g('allow_bastards') else 'no')
    bms=[]
    for f in D:
        if f.startswith('common/bookmarks'):
            for n in D[f][0].v:
                if n.b() and n.g('date'): bms.append((n.k,d(n.g('date').v)))
    bms.sort(key=lambda z:z[1]); fund=[]
    for f in D:
        for n,c in D[f][0].anda():
            if n.k=='create_bloodline' and n.b() and n.g('type'):
                q=[p.k for p in c if p.k]; i=None
                if f.startswith('history/characters'): i=q[0]
                else: i=next((k[2:] for k in reversed(q) if re.match(r'^c_\d+$',k)),None)
                if i: fund.append((n.g('type').v,i,f,n.l))
    fund+= [('targaryen (alternativa Aenar)','77001','events/roberts_rebellion_events.txt',3759),('targaryen (alternativa Aegon I)','77000','events/roberts_rebellion_events.txt',3759)]
    lin=[]; print('LINHAGENS com fundador fixo; vivos por bookmark:',[b[1][0] for b in bms])
    for t,i,f,l in fund:
        if i not in P: print('  fundador inexistente',t,i,f,l); continue
        her=bl.get(t.split()[0],('?','?')); s={i}; p=[i]; prof={i:0}
        while p:
            x=p.pop()
            for y in filhos[x]:
                if y in s: continue
                if her[0]=='patrilineal' and P[y]['f']!=x: continue
                if her[0]=='matrilineal' and P[y]['mo']!=x: continue
                s.add(y); prof[y]=prof[x]+1; p.append(y)
        cas={y for y,z in P.items() if z['dy'] and z['dy']==P[i]['dy']}
        v=[sum(1 for y in s if P[y]['b']<=b<P[y]['m']) for _,b in bms]; vd=[sum(1 for y in cas if P[y]['b']<=b<P[y]['m']) for _,b in bms]
        topo=[y for y in s&fica if not(P[y]['f'] in s&fica or (her[0]!='patrilineal' and P[y]['mo'] in s&fica))]
        st='fica' if i in fica else 'SAI'
        lin.append((t,i,P[i]['n'],'.'.join(map(str,P[i]['b'])),'.'.join(map(str,P[i]['m'])),st,her[0],her[1],f,l,len(s)-1,len(topo),' '.join(topo[:40]),' '.join(map(str,v)),' '.join(map(str,vd))))
        print(' ',t,i,P[i]['n'],P[i]['b'][0],P[i]['m'][0],st,her,'desc',len(s)-1,'topos',len(topo),'vivos',v,'casa',vd)
    K.grava('poda_linhagens.csv',['linhagem','fundador','nome','nasce','morre','situacao','heranca','bastardos','arquivo','linha','descendentes','descendentes_mais_antigos_que_ficam','ids_destes','vivos_por_bookmark_descendencia','vivos_por_bookmark_casa'],lin)
    ref=[]
    for f in D:
        if f.startswith(('history/characters/','history/titles/','history/provinces/','map/','interface/')): continue
        for x,c in D[f][0].anda():
            i=None
            if x.k and re.match(r'^c_\d+$',x.k): i=x.k[2:]
            elif not x.b() and re.match(r'^c_\d+$',x.v): i=x.v[2:]
            elif x.k in('character','holder','add_to_bloodline','historical_character','creator','father','mother','original_owner','from','portrait') and not x.b() and x.v.isdigit() and len(x.v)>2: i=x.v
            if i in sai:
                top=next((p for p in c if p.k),x); e=top.g('id') if top.b() and f.startswith('events') else None
                ref.append((i,P[i]['n'],P[i]['m'][0],f,x.l,e.v if e and not e.b() else top.k,x.k))
    for f in D:
        if f.startswith('common/dynasties') :
            for x,c in D[f][0].anda():
                if not x.b() and x.k in('founder','head') : print('dinastia com fundador',f,x.l)
    K.grava('poda_citados.csv',['id','nome','morre','arquivo','linha','bloco','como'],ref)
    print('citados por ID',len({r[0] for r in ref}),'em',len(ref),'pontos',collections.Counter(r[3] for r in ref).most_common(25)); print(collections.Counter((r[0],r[1]) for r in ref).most_common(40))
    K.grava('poda_personagens_saem.csv',['id','nome','nasce','morre','dinastia','arquivo','linha'],[(i,P[i]['n'],P[i]['b'][0],P[i]['m'][0],P[i]['dy'],P[i]['arq'],P[i]['l']) for i in sorted(sai,key=lambda i:(P[i]['arq'],P[i]['l']))])
    efe=[(i,P[i]['n'],x.l) for i in sai for x,_ in C[i][0].anda() if x.k=='effect']; print('podados com efeitos no history',len({e[0] for e in efe}))
if __name__=='__main__': main()

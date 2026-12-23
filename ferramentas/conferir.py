"""Conferencia depois de cada etapa: compara a auditoria com a da base e confere titulos, linhagens e provincias nos bookmarks."""
import os, csv, sys, subprocess, tempfile, collections, re, bisect
import ck2lib as L, fronteira as F, corte as K
def rows(p): return list(csv.reader(open(p,encoding='utf-8-sig'),delimiter=';'))[1:]
D8=lambda s: tuple(map(int,s.split('.'))); DT=re.compile(r'^\d+\.\d+\.\d+$')
def compara():
    o=os.path.join(L.REPO,'auditoria','depois'); os.makedirs(o,exist_ok=True)
    r=subprocess.run([sys.executable,'-B',os.path.join(L.REPO,'ferramentas','auditar.py')],env=dict(os.environ,AUDIT_OUT=o),capture_output=True,text=True,encoding='utf-8',errors='replace')
    if r.returncode: print(r.stdout[-800:],r.stderr[-1500:])
    for n in('erros.csv','avisos.csv'):
        limpa=lambda x:(x[1],x[2],x[4],re.sub(r':\d+','',x[5])[:90])
        a=collections.Counter(map(limpa,rows(os.path.join(L.REPO,'auditoria',n)))); b=rows(os.path.join(o,n)); c=collections.Counter(map(limpa,b)); nov=c-a
        print('==',n,'antes',sum(a.values()),'depois',len(b),'novos',sum(nov.values()),collections.Counter(k[0] for k in nov.elements()).most_common(15))
        for k in list(nov)[:60 if n=='erros.csv' else 45]: print('   ',k)
def mundo():
    ef,D,pais,prov=F.base(); C=K.pers(D); erros=[]
    for f in D:
        if D[f][1] and ef[f.lower()][2]=='mod': erros.append((f,D[f][1][:2]))
    print('erros de sintaxe',len(erros),erros[:10])
    vida={}
    for i,(n,f) in C.items():
        a=z=None
        for x in n.v:
            if x.k and DT.match(x.k) and x.b():
                if x.g('birth'): a=D8(x.k)
                if x.g('death'): z=D8(x.k)
        vida[i]=(a,z)
    bm=sorted({x.v for x in [y for f in D if f.startswith('common/bookmarks/') for n in D[f][0].v for y in n.todos('date')]},key=D8); print('bookmarks',len(bm),bm[0],bm[-1])
    sel=[(n.k,x.g('id').v) for f in D if f.startswith('common/bookmarks/') for n in D[f][0].v for x in n.todos('selectable_character')]; print('personagens de bookmark',len(sel),'faltando',[s for s in sel if s[1] not in C])
    H={f[15:-4]:D[f][0] for f in D if f.startswith('history/titles/')}
    print('historico sem titulo definido',[t for t in H if t not in pais][:12]); print('provincia com titulo inexistente',[p for p,(t,_,_) in prov.items() if t not in pais][:9]); cn={t for t in pais if t[:2]=='c_'}; pt={t for t,_,_ in prov.values()}; print('condados sem provincia',sorted(cn-pt)[:20])
    ruim=collections.Counter(); ex={}; sem={}
    for d in bm:
        dd=D8(d); s=0
        for t,n in H.items():
            h=None
            for b in sorted((x for x in n.v if x.k and DT.match(x.k)),key=lambda x:D8(x.k)):
                if D8(b.k)>dd: break
                for x in b.v:
                    if x.k=='holder' and not x.b(): h=x.v
                    if x.k in('liege','de_jure_liege') and not x.b() and x.v not in('0','') and x.v not in pais: ruim['liege inexistente']+=1; ex['liege']=(t,x.v)
            if not h or h in('0','-'): s+=t[:2]=='c_'; continue
            if h not in C: ruim[d,'dono inexistente']+=1; ex[d,'inex']=(t,h); continue
            a,z=vida[h]
            if not a or a>dd or (z and z<=dd): ruim[d,'dono morto ou nao nascido']+=1; ex[d,'m']=(t,h)
        sem[d]=s+len([t for t in pt if t not in H])
    print('donos',dict(ruim)); print('exemplos',ex); print('condados sem dono por bookmark',sem)
    r,nom=F.defs(); A,cen,tr,w=F.adj(r); v=set(); q=[p for p in prov if p==663]; mar=set(range(1,1201))-set(prov)
    print('provincias sem vizinho nenhum que nao seja ermo',[ (p,nom[p]) for p in prov if cen[p][0] and not any(x in prov or x>=877 for x in A[p])])
    print('provincias',len(prov),'titulos',len(pais),collections.Counter(t[0] for t in pais),'personagens',len(C))
    for i,(n,f) in C.items():
        for x,_ in n.anda():
            if x.k in('father','mother','employer','add_spouse','add_consort','real_father','killer','add_lover','add_betrothal') and not x.b() and x.v not in C and x.v not in('0','none'): ruim['laco '+x.k]+=1; ex['laco '+x.k]=(i,f,x.l,x.v)
    print('lacos quebrados',{k:v for k,v in ruim.items() if str(k).startswith('laco')},{k:v for k,v in ex.items() if str(k).startswith('laco')})
if __name__=='__main__':
    compara() if 'c' in sys.argv[1:] else mundo()

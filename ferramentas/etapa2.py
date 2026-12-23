"""Etapa 2: poda do history sobre o commit da etapa 1. Uso: python etapa2.py [--grava]"""
import os, re, sys, collections, json, csv
import edita as X, ck2lib as L, poda as Q, etapa1 as E
TX=E.TX; M=L.MOD; d=Q.d; INI=Q.INI
# fundador antigo -> membro mais antigo que fica na mesma casa
NOVO={'88151':'88101254','821059':'805059','9001190':'8003190','900178':'225178','41544':'3041544','2000001':'6077001','355066':'192066','600174399':'173174399','319197':'300197',
      '80270190':'8003190','500107':'343107','61000253':'340253','155001':'6079001','2100001':'6077001','11443':'3411443','550187':'3601187','114059':'805059'}
SOLTA={'600174432','600174435','5001508'}                       # linhagens sem ninguem vivo
CASAS={'5231508','612174435','617174430','619174432','550881801','550881800','25174406'}   # casas extintas do personalizador
def main():
    E.carrega(); ef,D=L.scripts('efetivo'); P,C,vi,de,anc,ve,po,fica,sai=Q.conjuntos(D); rel=collections.Counter()
    pontes={i for i in fica if P[i]['b']<(7750,) and P[i]['m'][0]-P[i]['b'][0]>105 and P[i]['n'].startswith('Line') and P[i]['m'][0]<9000}
    fica-=pontes; sai|=pontes; print('saem',len(sai),'dos quais pontes',len(pontes))
    for a,b in NOVO.items():
        assert b in fica and P[b]['b']<INI,(a,b); 
    assert (set(NOVO)-{'319197'})<=set(P)
    # arquivos com fim de linha so CR: um comentario engolia o resto do arquivo
    for f in list(TX):
        if f.startswith('history/') and re.search(r'\r(?!\n)',TX[f]): TX[f]=re.sub(r'\r(?!\n)','\r\n',TX[f].replace('\r\r\n','\r\n')); rel['fim de linha corrigido']+=1; print('CR',f)
    # personagens
    for f in list(TX):
        if not f.startswith('history/characters/'): continue
        R=X.arv(TX[f]); ed=[]
        for n in R.v:
            if n.k in sai: ed.append((n.a,n.z,None)); rel['personagens']+=1; continue
            for x in (n.anda() if n.b() else ()):
                if not x.b() and x.v in sai:
                    if x.k in('father','mother','real_father','killer','add_spouse','add_consort','employer','guardian','add_lover'):
                        rel['laco '+x.k]+=1; q=x.p
                        ed.append((q.a,q.z,None) if q is not n and len(q.v)==1 else (x.a,x.z,None))
                    elif x.k: print('  outro uso',f,x.l,x.k,x.v)
                if x.k and re.match(r'^c_\d+$',x.k) and x.k[2:] in sai: print('  efeito de personagem',f,n.k,x.l,x.k)
        if ed: TX[f]=X.aplica(TX[f],ed); 
        if ed and not X.arv(TX[f]).v: E.APAGA.add(f)
    # titulos
    gr={}
    for f in D:
        if f.startswith('common/laws'):
            for n in D[f][0].v:
                for m in n.v:
                    gr[m.k]=(m.g('group').v if m.b() and m.g('group') else n.k)
    for f in list(TX):
        if not f.startswith('history/titles/'): continue
        t=TX[f]; R=X.arv(t); bl=sorted([(d(x.k),x.a,x) for x in R.v if x.k and Q.DT.match(x.k) and x.b()],key=lambda z:z[:2])
        v=[z for z in bl if z[0]<=INI]; H=max([z[0] for z in v if any(y.k=='holder' for y in z[2].v)],default=None)
        if not H: continue
        v=[z for z in v if z[0]<=H]
        if len(v)<2 and not(len(v)==1 and v[0][2].g('holder').v in('0','-') ): continue
        est=collections.OrderedDict(); ef_=[]
        for _,_,x in v:
            for y in x.v:
                k=y.k
                if k=='effect': ef_.append(t[y.a:y.z]); continue
                if k=='law': k=('law',gr.get(y.v.strip('"'),y.v))
                est.pop(k,None); est[k]=t[y.a:y.z]
        hol=next(y.v for _,_,x in reversed(v) for y in reversed(x.v) if y.k=='holder')
        assert hol in('0','-') or hol in fica or hol not in sai,(f,hol)
        if hol in('0','-') and set(est)<={'holder','liege'} and not ef_:
            novo=None; rel['titulos vagos sem bloco antigo']+=1
            if hol in ('0','-') and 'liege' in est and not re.search(r'=\s*"?(0|-+)"?\s*$',est['liege']): novo=[est['liege']]
        else:
            o=['holder','liege','de_jure_liege']; novo=[est[k] for k in o if k in est]+[est[k] for k in est if k not in o]+ef_
        nl='\r\n' if '\r\n' in t else '\n'; ed=[(x.a,x.z,None) for _,_,x in v[:-1]]; u=v[-1][2]
        ed.append((u.a,u.z,'.'.join(map(str,H))+' = {'+nl+nl.join('\t'+s for s in novo)+nl+'}' if novo else None))
        TX[f]=limpa(X.aplica(t,ed),t,v[-1][2].a); rel['titulos condensados']+=1; rel['blocos retirados']+=len(v)-(1 if novo else 0)
        if not X.arv(TX[f]).v: E.APAGA.add(f)
    # os 9 arquivos de guerra sem data ativa estao comentados pelos autores (guerra vem de outro lugar): ficam
    # fundadores, donos de artefato e demais citacoes
    for f in list(TX):
        if not f.startswith(('events/','common/','decisions/','history/titles/','history/provinces/')) or f.startswith('common/dynasties'): continue
        if not any('c_'+i in TX[f] for i in sai): continue
        R=X.arv(TX[f]); ed=[]
        for x in R.anda():
            for s,a in ((x.k,x.a),(None if x.b() else x.v,x.va)):
                m=re.match(r'^c_(\d+)$',s or '')
                if not m or m[1] not in sai or m[1]=='450998': continue
                i=m[1]
                if 'on_action_events' in f:      # heranca de Nymeria: so valia com ela viva
                    q=x
                    while not(q.k=='if' and q.g('limit') and [y.k for y in q.g('limit').v]==['ai'] and any(y.k=='if' for y in q.v)): q=q.p
                    ed.append((q.a,q.z,None)); rel['heranca de Nymeria']+=1
                elif i in CASAS or i in SOLTA or ('cb_types' in f and i=='2000001'): ed.append((x.a,x.z,None)); rel['bloco retirado '+i]+=1
                elif i in NOVO: ed.append((a,a+len(s),'c_'+NOVO[i])); rel['fundador trocado']+=1
                else: print('  SEM REGRA',f,x.l,s)
        TX[f]=X.aplica(TX[f],sorted(set(ed),key=lambda e:(e[0],-e[1])))
    mud=[f for f in TX if TX[f]!=E.ORIG[f] and f not in E.APAGA]; print(dict(rel)); print('alterados',len(mud),'apagados',len(E.APAGA))
    if '--grava' in sys.argv:
        for f in mud: X.grava(os.path.join(M,f),TX[f])
        for f in E.APAGA: os.remove(os.path.join(M,f))
        with open(os.path.join(L.REPO,'auditoria','etapa2_personagens.csv'),'w',newline='',encoding='utf-8-sig') as h:
            w=csv.writer(h,delimiter=';'); w.writerow(['id','nome','nasce','morre','dinastia','arquivo']); w.writerows((i,P[i]['n'],P[i]['b'][0],P[i]['m'][0],P[i]['dy'],P[i]['arq']) for i in sorted(sai,key=lambda i:(P[i]['arq'],P[i]['b'])))
    else:
        for f in ('history/titles/c_winterfell.txt','history/titles/b_storms_drum.txt','history/titles/c_volantis.txt','history/titles/c_harrenhal.txt','history/titles/k_dreadfortTK.txt','history/titles/c_karhold.txt'): print('-----',f,'APAGA' if f in E.APAGA else ''); print(TX[f][:900].replace('\r',''))
def limpa(t,orig,_):
    """tira comentarios que sobraram antes do primeiro bloco e linhas vazias repetidas"""
    i=re.search(r'(?m)^[ \t]*\d+\.\d+\.\d+',t); 
    if not i: return t if not all(l.strip()[:1] in('','#') for l in t.split('\n')) else ''
    return re.sub(r'(\r?\n)([ \t]*\r?\n){2,}',r'\1\1',t[i.start():])
if __name__=='__main__': main()

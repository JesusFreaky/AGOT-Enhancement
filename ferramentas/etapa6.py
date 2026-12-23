"""Remove eventos, efeitos, gatilhos e decisoes sem uso e poe filtros que nao mudam o resultado. Le as listas de auditoria/. Uso: python etapa6.py [--grava]"""
import csv, os, sys, re, json, collections
import alvo, ck2lib as L
alvo.le=lambda: dict(provincias=[],titulos=[],regioes=[],personagens=[])
import edita as X, cortar as C, etapa1 as E
C.TIT.clear(); TX=E.TX
R=lambda n:list(csv.DictReader(open(os.path.join(L.REPO,'auditoria',n),encoding='utf-8-sig'),delimiter=';'))
FORA={'slavery.12':'slavery.13 olha menos construcoes que slavery.12: juntar mudaria o resultado','slavery.13':'idem','mega_wars.901':'o cabecalho ja e o mais barato possivel','valyria.158':'evento de provincia: nao ha exemplo de culture no cabecalho'}
# nomes achados no CK2game.exe: o motor chama sem passar por script. 6910 e 6911 aparecem la como inteiros
MOTOR={'rename_character_effect','fit_to_lead_troops','will_add_kinslayer','pagan_baptism_trigger','can_rename_character_trigger','needs_coronation_trigger','valid_exile_court_trigger','6910','6911'}
# tem peso em random_events: tirar poderia mudar a chance dos outros eventos do mesmo sorteio
SORTEIO={'sothoryos.15','sothoryos.16','sothoryos.17'}
vivas=[]
nl=lambda f:'\r\n' if '\r\n' in TX[f] else '\n'
def bloco(f,i): return next(n for n in X.arv(TX[f]).v if n.b() and n.g('id') and n.g('id').v==i and n.k.endswith('event'))
def remove(ev,sc):
    """apaga definicoes e chamadas; devolve o que sobrou para conferir"""
    n=collections.Counter(); vivas.clear(); C.manual.clear()
    for f in list(TX):
        if not f.endswith('.txt') or f.startswith('map/'): continue
        ed=[]; tem=any(m in TX[f] for m in ev) if f.startswith(('events/','common/','decisions/')) else False
        if f.startswith(('common/scripted_effects/','common/scripted_triggers/')):
            for x in X.arv(TX[f]).v:
                if x.k in sc and x.b(): ed.append((x.a,x.z,None)); n[sc[x.k]]+=1
        if f.startswith('decisions/'):
            for g in X.arv(TX[f]).v:
                for x in g.v if g.b() else ():
                    if sc.get(x.k)=='decisao': ed.append((x.a,x.z,None)); n['decisao']+=1
        if tem and f.startswith('events/'):
            for x in X.arv(TX[f]).v:
                if x.b() and x.k.endswith('event') and x.g('id') and x.g('id').v in ev: ed.append((x.a,x.z,None)); n['evento']+=1
        if tem:
            for x in X.arv(TX[f]).anda():
                if x.b() or x.v not in ev: continue
                p=x.p; topo=p.p is None or p.p.k is None and p.p.p is None
                if x.k=='id' and p.k and p.k.endswith('event') and p.p is not None and p.p.k: 
                    top=(p.pais() or [p])[-1]; dono=top.g('id').v if f.startswith('events/') and top.g('id') else top.k
                    if dono in ev or dono in sc: continue
                    ed.append((p.a,p.z,None)); C.vazio(p,ed); n['chamada']+=1; vivas.append((f.split('/')[-1],x.l,dono,x.v))
                elif f.startswith('common/on_actions') or f.startswith('common/job_actions') and x.k is None: ed.append((x.a,x.z,None)); n['chamada em lista']+=1
        if ed: TX[f]=X.aplica(TX[f],ed)
    return n
def recua(ev,sc):
    """tira da lista o efeito, gatilho ou decisao que codigo mantido ainda cita"""
    cit=collections.defaultdict(set)
    for f in TX:
        if not f.endswith('.txt') or f.startswith('map/'): continue
        for top in X.arv(TX[f]).v:
            if not top.b(): continue
            for d in (top.v if f.startswith('decisions/') else [top]):
                dono=d.g('id').v if f.startswith('events/') and d.b() and d.g('id') and not d.g('id').b() else d.k
                for x in ([d] if not d.b() else d.anda()):
                    for q in(x.k,None if x.b() else x.v):
                        if q in sc and q!=dono: cit[q].add(dono)
    fora=set()
    while True:
        n={q for q in sc if q not in fora and any(c not in ev and (c not in sc or c in fora) for c in cit[q])}
        if not n: return fora
        fora|=n
def recua_eventos(ev,sc,imp):
    """tira da lista o evento que codigo mantido chama, salvo o de gatilho impossivel (a chamada sai junto)"""
    fora=set()
    while True:
        n=set()
        for f in TX:
            if not f.startswith(('events/','common/','decisions/')) or not any(m in TX[f] for m in ev): continue
            for top in X.arv(TX[f]).v:
                if not top.b(): continue
                for d in (top.v if f.startswith('decisions/') else [top]):
                    if not d.b(): continue
                    dono=d.g('id').v if f.startswith('events/') and d.g('id') else d.k
                    if dono in ev-fora or dono in sc: continue
                    for x in d.anda():
                        if x.k=='id' and not x.b() and x.v in ev and x.v!=dono and x.v not in imp and x.v not in fora and x.p.k and x.p.k.endswith('event'): n.add(x.v)
        if not n: return fora
        fora|=n
def filtra(li):
    feito=[]
    for x in li:
        i,f=x['evento'],x['arquivo']
        if i in FORA: continue
        k=next(z for z in TX if z.lower()==f.lower()); b=bloco(k,i); t=b.g('trigger'); T=TX[k]; q=nl(k)
        if x['motivo'].startswith('por no cabecalho'):
            fs=[z for z in x['motivo'].split(': ',1)[1].split(', ') if z!='is_patrician = no']
            for z in fs: assert b.g(z.split(' ')[0]) is None,(i,z)
            ls=T.rfind('\n',0,t.a)+1; ind=T[ls:t.a]; assert not ind.strip(),(i,ind)
            TX[k]=T[:t.a]+''.join(z+q+ind for z in fs)+T[t.a:]; feito.append((i,', '.join(fs)))
        else:
            def antes(sel,novo=None):
                """leva para o comeco do trigger as condicoes escolhidas (o trigger e um E: a ordem nao muda o resultado)"""
                if novo: TX[k]=T[:t.va+1]+q+'\t\t'+novo+T[t.va+1:]; return
                mv=[y for y in t.v if sel(y)]; assert mv,i
                txt=''.join(q+'\t\t'+re.sub(r'#[^\n]*','',T[y.a:y.z]) for y in mv); TX[k]=X.aplica(T,[(t.va+1,t.va+1,txt)]+[(y.a,y.z,None) for y in mv])
            if i=='dynasty.100': antes(0,'any_claim = { always = yes }'); d='any_claim antes'
            elif i=='MNM.70030': antes(0,'OR = {%s\t\t\tcheck_variable = { which = visibility_value value = 1 }%s\t\t\thas_character_modifier = highly_suspect%s\t\t\thas_character_modifier = under_suspicion%s\t\t}'%(q,q,q,q)); d='visibilidade antes'
            elif i=='66000': antes(lambda y:y.k in('OR','NOT') and not any(z.k in('any_dynasty_member',) for z in y.anda()) or y.k=='is_ruler'); d='testes baratos antes da familia'
            elif i=='78010': antes(lambda y:y.k=='any_ward'); d='any_ward antes'
            elif i=='wildling.1': antes(lambda y:y.k=='NOT'); d='tracos antes da cultura'
            else: raise SystemExit('sem regra '+i)
            feito.append((i,d))
    return feito
def main():
    E.carrega(); ev={x['evento'] for x in R('eventos_todos.csv') if x['classe']=='remover com seguranca'}; sc={x['nome']:x['tipo'] for x in R('eventos_decisoes_e_scripts.csv') if x['classe']=='remover com seguranca'}
    ev-=MOTOR|SORTEIO; sc={k:v for k,v in sc.items() if k not in MOTOR}; fi=[x for x in R('eventos_todos.csv') if x['classe']=='juntar ou filtrar']; fo=recua(ev,sc); print('recuam',fo); sc={k:v for k,v in sc.items() if k not in fo}; imp={x['evento'] for x in R('eventos_todos.csv') if x['motivo'].startswith('gatilho impossivel')}; fe=recua_eventos(ev,sc,imp); print('eventos que recuam',fe); ev-=fe; n=remove(ev,sc); print('chamadas vivas',vivas); print(dict(n),'pedidos',len(ev),collections.Counter(sc.values()),'manual',[(m[0].l,m[0].k,m[1]) for m in C.manual])
    ft=filtra(fi); print('filtros',len(ft),ft)
    al=ev|set(sc); sobra=[]
    for f in TX:
        if not f.endswith('.txt') or f.startswith('map/'): continue
        for x in X.arv(TX[f]).anda():
            if x.k in sc or not x.b() and x.v in al and not(x.v.isdigit()): sobra.append((f,x.l,x.k,x.v if not x.b() else '{'))
            if not x.b() and x.v in ev and x.v.isdigit() and (x.k=='id' or f.startswith('common/on_actions')): sobra.append((f,x.l,x.k,x.v))
    print('SOBRA',len(sobra),sobra[:40]); mud=[f for f in TX if TX[f]!=E.ORIG[f]]; print('alterados',len(mud),'linhas a menos',sum(E.ORIG[f].count('\n')-TX[f].count('\n') for f in mud))
    if '--grava' in sys.argv:
        for f in mud: X.grava(os.path.join(L.MOD,f),TX[f])
        json.dump(dict(removidos=sorted(ev),scripts=sc,filtros=ft,fora=FORA,recuaram=sorted(fo|fe),motor=sorted(MOTOR),sorteio=sorted(SORTEIO)),open(os.path.join(L.REPO,'auditoria','etapa6_resultado.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
if __name__=='__main__': main()

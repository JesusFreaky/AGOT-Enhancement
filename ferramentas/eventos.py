"""Levantamento de eventos, decisoes e efeitos inuteis ou pesados. Escreve auditoria/eventos_*.csv. Nao altera o mod."""
import alcance as A, pulsos as P, ck2lib as L, corte as K, collections, re, os, csv, hashlib, sys
REAL=re.compile(r"\b(Popes?|Papal|Papacy|Christ|Christians?|Christianity|Jesus|Muslims?|Islam|Islamic|Allah|Quran|Koran|Mosques?|Jews?|Jewish|Rabbi|Catholics?|Constantinople|Byzantine|Byzantium|Rome|Jerusalem|China|Chinese|Mongols?|Norse|Odin|Vikings?|Crusades?|Crusaders?|Imam|Caliph|Satan|Lucifer|Bible|Europe|France|Greek|Hermes|India|Indian|Buddhas?|Buddhist|Karma|Silk Road|Sultan|Bishops?|Templars?|Saint|Mecca|Hajj|Ramadan|Latin|Hindu|Brahmin|Emperor of China|Zoroastrian)\b")
RAROS={'is_part_of_plot','friends','rivals','is_patrician','religion','religion_group','culture','culture_group','has_character_flag','has_global_flag','in_command','is_in_society','has_job_title','only_independent','is_sick','lover'}
ROT={'c':'remover com seguranca','j':'juntar ou filtrar','f':'trocar de frequencia','m':'manter','d':'duvidoso'}
# propostas lidas a mao no codigo; valem sobre a regra automatica
MAO={'dynasty.100':('j','todas as 16 opcoes do trigger pedem reivindicacao: testar any_claim antes'),
'MNM.70030':('j','o efeito nao faz nada sem visibilidade acumulada: testar visibility_value e os dois modificadores de suspeita antes'),
'66000':('j','testar diplomacia, intriga e traco antes de varrer filhos e dinastia; mesmo resultado'),
'78010':('j','testar any_ward antes de any_child: quase ninguem e tutor'),
'slavery.12':('j','juntar com slavery.13: os dois acertam o traco slave_owner do mesmo governante'),
'slavery.13':('j','juntar com slavery.12: os dois acertam o traco slave_owner do mesmo governante'),
'TOG.1299':('m','cria os aventureiros; falta so tirar o ramo yi_ti'),
'1999':('m','da tracos as criancas; so olha de 1 a 16 anos'),
'maintenance.6':('m','casamento da IA; ja comeca pelos testes baratos'),
'traditional_claims.14':('m','so serve a Bracken e Blackwood; peso superestimado, o resto sai no segundo teste'),
'traditional_claims.2':('m','so passa quem tem ou reivindica o Trono de Ferro; peso superestimado, o resto sai no inicio'),
'dragon.8':('m','so os dragoes passam; o peso e do efeito neles'),
'200000':('m','estilo de vida de quem nao pode ter foco; testes ja baratos'),'200005':('m','estilo de vida de quem nao pode ter foco; testes ja baratos'),
'200009':('m','estilo de vida de quem nao pode ter foco; testes ja baratos'),
'unoccupied.203':('m','limpa baronias em ruina; so governantes')}
def txt(n): return ' '.join((x.k+' '+x.o+' ' if x.k else '')+('{ '+txt(x)+' }' if x.b() else str(x.v)) for x in n.v)
def corpo(n): return ' '.join((x.k+x.o if x.k else '')+('{'+txt(x)+'}' if x.b() else str(x.v)) for x in n.v if x.k!='id')
def efeito(n):
    """ha algum efeito de verdade?"""
    p=[x for x in n.v if x.k in('immediate','option','after','fail_trigger_effect')]
    while p:
        x=p.pop()
        for y in x.v if x.b() else ():
            if (y.k in A.TRG and y.b()) or y.k in('name','tooltip','custom_tooltip','show_portrait','log','tooltip_info','highlight_portrait','text','desc','break','weight','days','hidden'): continue
            if not y.b(): return True
            p.append(y)
    return False
def cabeca(e):
    """filtros de cabecalho que o proprio trigger ja exige (mesmo resultado)"""
    t=e.g('trigger'); tem={x.k for x in e.v}; o=[]
    for x in t.v if t and t.b() else ():
        if x.b(): continue
        k,v=x.k,x.v
        if (k=='is_ruler' and v=='yes') or k in('demesne_size','has_landed_title','is_landed') and v!='no' and v!='0' or k in('higher_tier_than','tier','higher_real_tier_than'):
            if not tem&{'only_rulers','only_playable','only_independent'}: o.append('only_rulers = yes')
        elif k=='age' and v.isdigit() and 'min_age' not in tem: o.append('min_age = '+v)
        elif k=='is_female' and not tem&{'only_men','only_women'}: o.append('only_women = yes' if v=='yes' else 'only_men = yes')
        elif k in('religion','religion_group','culture','culture_group','has_character_flag','has_global_flag','war','prisoner','is_married','in_command','is_patrician') and k not in tem and v not in('ROOT','FROM'): o.append('%s = %s'%(k,v))
        elif k=='ai' and 'ai' not in tem: o.append('ai = '+v)
    return list(dict.fromkeys(o))
def bruto():
    """todo o texto dos scripts e textos, sem comentarios, para procurar IDs que a leitura nao ligou"""
    c=collections.Counter(); tk=re.compile(r'[A-Za-z_0-9][\w.+\-]*')
    ef=L.efetivos()
    for k,(r,p,o) in ef.items():
        if k.endswith(('.txt','.gui','.gfx','.lua','.info')) and k.split('/')[0] in('common','events','decisions','history','interface','map','gfx','tutorial','music') or k.startswith('localisation/customizable'):
            for li in L.ler(p).split('\n'):
                c.update(tk.findall(li.split('#')[0]))
    return c
def textos():
    ef=L.efetivos(); t={}
    for o in('jogo','mod'):
        for k,(r,p,q) in ef.items():
            if q==o and k.startswith('localisation/') and k.endswith('.csv'):
                for li in L.ler(p).split('\n'):
                    a=li.split(';')
                    if len(a)>1 and a[0] and a[0][0]!='#' and (o=='mod' or a[0] not in t): t.setdefault((o,a[0]),a[1])
    r={k:v for (o,k),v in t.items() if o=='jogo'}; r.update({k:v for (o,k),v in t.items() if o=='mod'}); return r
def orfas(m):
    """culturas e religioes sem ninguem nas 3 datas e sem provincia"""
    c=set(); r=set()
    for d in P.DATAS+((7974,1,1),(8043,1,1),(8211,1,1),(8282,1,1)):
        for p in P.foto(m.D,d): c.add(p.get('culture')); r.add(p.get('religion'))
    for f in m.D:
        if f.startswith('history/provinces/'):
            for x,_ in m.D[f][0].anda():
                if x.k=='culture': c.add(x.v)
                if x.k=='religion': r.add(x.v)
    return set(m.cpais)-c,set(m.pais)-r
def main():
    m,ef=A.carrega(); pop=P.foto(m.D,P.DATAS[2]); pl=P.pulsos(m); LT=textos(); oc,or_=orfas(m); br=bruto()
    og=lambda pais,v,orf:v in pais.values() and all(k in orf for k,g in pais.items() if g==v)
    jev={n.g('id').v:(f,n) for f in m.J if f.startswith('events/') for n in m.J[f][0].v if n.k in A.EVT and n.b() and n.g('id')}
    jcit=set()
    for f in m.J:
        for x,_ in m.J[f][0].anda():
            if not x.b() and x.v in jev and not(f.startswith('events/') and len(_)==2 and x.k=='id'): jcit.add(x.v)
    mt=[i for i,(f,n) in m.ev.items() if not(n.g('is_triggered_only') and n.g('is_triggered_only').v=='yes')]
    r=P.medir(m,pop,mt+[x[0] for x in pl]); pul=collections.defaultdict(list)
    for x in pl: pul[x[0]].append(x)
    ger=len(pop); gov=sum(p['tier']>=1 for p in pop); vez=(gov*365/20+(ger-gov)*365/50)/ger
    def ano(i):
        a,b,c,cus,im,op=r[i]
        if m.ev[i][1].k=='province_event': return cus*365/20
        if i in mt: return cus*vez
        s=0
        for _,o,l,w in pul.get(i,()): s+=P.FREQ[o]*(cus+(c*(im+op) if l=='sempre' else 0))
        return s
    h=collections.defaultdict(list)
    for i,(f,n) in m.ev.items(): h[hashlib.md5(corpo(n).encode()).hexdigest()].append(i)
    rep={i:v for v in h.values() if len(v)>1 for i in v if len(corpo(m.ev[i][1]))>120}
    lin=[]; cont=collections.Counter()
    for i,(f,n) in m.ev.items():
        k='e'+i; imp=m.imposs(n); viv=k in m.viv; cl='m'; mo='e chamado e pode acontecer'; pr=''
        tag=[]; fr=('roda sozinho em provincias (MTTH)' if n.k=='province_event' else 'roda sozinho (MTTH)') if i in mt else ', '.join(sorted({x[1]+(' sorteio' if x[2]!='sempre' else '') for x in pul.get(i,())})) or 'chamado'
        jb=jev.get(i); ig='igual' if jb and corpo(jb[1])==corpo(n) else 'mudado' if jb else 'so do AGOT'
        ch=[c for c in m.cit[k] if c!=k]
        usos=br[i]-1-sum(1 for x,_ in n.anda() if not x.b() and x.v==i and x is not n.g('id'))
        if not viv:
            if imp: mo='gatilho impossivel: '+'; '.join(imp); cl='c'
            elif not ch and k not in m.direto: mo='nenhum script chama'; cl='c'
            else: mo='so e chamado por codigo que nunca roda: '+', '.join(sorted(x[1:] for x in ch)[:4]); cl='c'
            if not imp and not ch and usos>0 and not i.isdigit(): cl='d'; mo+='; mas o ID aparece %d vez(es) em outro lugar'%usos
            elif not imp and jb and i not in jcit: cl='d'; mo+='; no jogo original tambem ninguem chama: o motor pode chamar'
            elif 'tutorial' in f or n.g('triggered_from_code'): cl='d'; mo+='; arquivo de tutorial ou chamado pelo motor'
            elif 'submod' in f or 'freehold_submod' in mo: cl='d'; mo+='; gancho para submod'
        else:
            t=n.g('trigger'); req=[]
            for x in list(n.v)+(t.v if t and t.b() else []):
                if x.b(): continue
                if x.k=='culture' and x.v in oc or x.k=='religion' and x.v in or_ or x.k=='culture_group' and og(m.cpais,x.v,oc) or x.k=='religion_group' and og(m.pais,x.v,or_): req.append(x.k+' '+x.v)
            cb=cabeca(n) if (i in mt or i in pul) else []
            if n.g('hide_window') and n.g('hide_window').v=='yes' and not efeito(n): cl='d'; mo='janela escondida e nenhum efeito; so ocupa lugar no sorteio'
            elif req: cl='d'; mo='exige '+', '.join(req)+', que ninguem tem no history depois do corte; so se um evento criar'
            elif i in mt and n.k!='province_event':
                mb=n.g('mean_time_to_happen'); hd={x.k for x in n.v}&RAROS; c=ano(i)
                me=0
                for x in mb.v if mb and mb.b() else ():
                    if x.k in('months','days','years') and not x.b() and re.match(r'^[\d.]+$',x.v): me+=float(x.v)*{'months':1,'days':1/30,'years':12}[x.k]
                if mb and me>=12 and not hd and c>=20000: cl='f'; mo='conferido em %d pessoas a cada 20 ou 50 dias, com tempo medio de %d meses; passar para %s, com is_triggered_only'%(r[i][1],me,'on_yearly_pulse' if me<=240 else 'on_bi_yearly_pulse' if me<=600 else 'on_five_year_pulse')
                elif cb and not hd: cl='j'; mo='por no cabecalho o que o trigger ja exige: '+', '.join(cb)
                elif not mb and c>=100000: cl='j'; mo='sem tempo medio: tenta a cada conferencia; pede uma marca ou filtro raro no cabecalho'
            elif cb: cl='j'; mo='por no cabecalho o que o trigger ja exige: '+', '.join(cb)
            if cl=='j' and ano(i)<5000: cl='m'; tag.append('ganho pequeno: '+mo); mo='e chamado e pode acontecer'
            if i in rep and cl=='m': tag.append('corpo identico a '+', '.join(x for x in rep[i] if x!=i)[:90])
        if i in MAO and viv: cl,mo=MAO[i]; mo='lido: '+mo
        lo=[]
        if jb:
            for x,_ in n.anda():
                if x.k in('desc','name','text') and not x.b() and x.v in LT: lo+=REAL.findall(LT[x.v])
        if lo: tag.append('texto cita o mundo real: '+', '.join(sorted(set(lo))[:5]))
        cont[cl]+=1
        lin.append((i,f,n.l,ROT[cl],mo,fr,ig,'; '.join(tag),*(r[i][:4] if i in r else ('','','','')),round(ano(i)) if i in r else ''))
    lin.sort(key=lambda x:(list(ROT.values()).index(x[3]),-(x[12] or 0)))
    K.grava('eventos_todos.csv',['evento','arquivo','linha','classe','motivo','como_roda','jogo_original','observacao','vivos_na_amostra','passam_no_cabecalho','podem_passar_no_trigger','condicoes_por_conferencia','peso_por_ano'],lin)
    q=[]
    for i,o,l,w in pl:
        if i not in m.ev: q.append((o,l,w,i,'','','evento nao existe','','','','','','','')); continue
        f,n=m.ev[i]; a=r[i]
        g=collections.Counter(y.k for y,_ in n.anda() if y.b() and y.k in P.W or y.k in('any_playable_ruler','random_playable_ruler','any_character','random_character','any_independent_ruler','random_independent_ruler'))
        q.append((o,l,w,i,f,n.l,' '.join(y.k+'='+y.v for y in n.v if not y.b() and y.k in RAROS|{'only_playable','only_rulers','min_age','max_age','only_men','only_women','capable_only','only_capable','prisoner','ai','war','has_dlc','lacks_dlc','is_married'}),a[1],a[2],a[3],round(a[4]),a[5],round(P.FREQ[o]*(a[3]+(a[2]*(a[4]+a[5]) if l=='sempre' else 0))),', '.join('%s x%d'%z for z in g.most_common(4))))
    d={x[0]:(x[3],x[4],x[6]) for x in lin}; q=[x+(d.get(x[3],('','',''))) for x in q]; q.sort(key=lambda x:(-1)*(x[12] or 0))
    K.grava('eventos_pulsos.csv',['pulso','lista','chance','evento','arquivo','linha','filtro_no_cabecalho','passam_no_cabecalho','podem_passar_no_trigger','condicoes_do_trigger','peso_do_immediate','peso_medio_da_opcao','peso_por_ano','varreduras','classe','motivo','jogo_original'],q)
    # decisoes e scripts
    ds=[]
    for x,(f,n,g) in m.dec.items():
        imp=m.dimp(n)
        if imp: ds.append(('decisao',x,f,n.l,ROT['d' if 'submod' in ' '.join(imp) else 'c'],'nunca aparece: '+'; '.join(imp)))
    for x,(f,n) in m.sc.items():
        k='s'+x
        if k in m.viv: continue
        ci=[c for c in m.cit[k] if c!=k]; u=br[x]-1; t='gatilho' if x in m.st else 'efeito'
        if not ci: ds.append((t,x,f,n.l,ROT['c' if u<=0 else 'd'],'nenhum script usa' if u<=0 else 'ninguem chama, mas o nome aparece %d vez(es)'%u))
        else: ds.append((t,x,f,n.l,ROT['c' if u<=len(ci)+9 else 'd'],'so usado por codigo que nunca roda: '+', '.join(sorted(y[1:] for y in ci)[:3])))
    K.grava('eventos_decisoes_e_scripts.csv',['tipo','nome','arquivo','linha','classe','motivo'],ds)
    vis=set(); du=[]
    for i,v in rep.items():
        if v[0] in vis: continue
        vis.add(v[0]); du.append((len(v),' '.join(v),m.ev[v[0]][0],m.ev[v[0]][1].l))
    K.grava('eventos_repetidos.csv',['quantos','eventos','arquivo','linha'],sorted(du,reverse=True))
    print('eventos',len(lin),{ROT[k]:v for k,v in cont.items()}); print('decisoes e scripts',len(ds),collections.Counter((x[0],x[4]) for x in ds)); print('repetidos',len(du))
    print('nunca/imposs',collections.Counter(re.split(r'[:;]',x[4])[0] for x in lin if x[3] in(ROT['c'],ROT['d']))); print('mundo real',sum('mundo real' in x[7] for x in lin),'igual',collections.Counter(x[6] for x in lin))
    print('peso anual: sozinhos',round(sum(ano(i) for i in mt)),'pulsos',round(sum(x[12] or 0 for x in q)),'vezes/ano',round(vez,1)); print('culturas orfas',sorted(oc)[:60]); print('religioes orfas',sorted(or_)[:60])
if __name__=='__main__': main()

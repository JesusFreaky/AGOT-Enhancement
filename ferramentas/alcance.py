"""Quais eventos, decisoes, efeitos e gatilhos podem acontecer. Ponto fixo: comeca pelo que o motor chama; um gatilho so e impossivel
se depende de algo que nenhum codigo alcancavel cria. Conservador: o que nao reconhece conta como possivel."""
import ck2lib as L, corte as K, collections, re, pickle, os
EVT={'character_event','letter_event','narrative_event','long_character_event','province_event','diploresponse_event','unit_event','society_quest_event'}
TRG={'trigger','limit','potential','allow','modifier','ai_will_do','ai_chance','mean_time_to_happen','weight_multiplier','major_trigger','from_potential','third_party_potential','NOT','NOR','NAND','is_valid','chance','factor','conditions','can_use_title','active','show_as_potential','crownlaw_title'}
FL={}
for t in('character','global','province','title','dynasty','artifact','bloodline','wonder','wonder_upgrade','society','offmap'):
    for p in('has','had'): FL['%s_%s_flag'%(p,t)]=t
FL['has_flag']=FL['had_flag']='*'
SETS={'set_%s_flag'%t:t for t in('character','global','province','title','dynasty','artifact','bloodline','wonder','wonder_upgrade','society','offmap')}; SETS['set_flag']='*'
LOG={'AND','OR','NOT','NOR','NAND','calc_true_if','trigger_if','trigger_else','trigger_else_if','if','else','else_if','custom_tooltip','hidden_trigger','hidden_tooltip','conditional_tooltip','custom_description'}
class M:
    def __init__(s,D,J):
        s.D=D; s.J=J; s.ev={}; s.dup=[]; s.sc={}; s.st=set(); s.dec={}
        for f in D:
            for n in D[f][0].v:
                if f.startswith('events/') and n.k in EVT and n.b() and n.g('id'):
                    if n.g('id').v in s.ev: s.dup.append((n.g('id').v,f,n))
                    else: s.ev[n.g('id').v]=(f,n)
                elif f.startswith('common/scripted_effects/') and n.b() and n.k: s.sc[n.k]=(f,n)
                elif f.startswith('common/scripted_triggers/') and n.b() and n.k: s.sc[n.k]=(f,n); s.st.add(n.k)
                elif f.startswith('decisions/') and n.b():
                    for x in n.v:
                        if x.b() and x.k: s.dec[x.k]=(f,x,n.k)
        tp=lambda p:[n for f in D if f.startswith('common/'+p+'/') for n in D[f][0].v if n.b() and n.k]
        g=lambda p:{x.k for n in tp(p) for x in n.v if x.b() and x.k}
        s.tr={n.k for n in tp('traits')}; s.rg={n.k for n in tp('religions')}; s.re=g('religions'); s.cg={n.k for n in tp('cultures')}; s.cu=g('cultures')
        s.soc={n.k:n for n in tp('societies')}; s.gov=g('governments')|{n.k for n in tp('governments')}; s.bld=g('buildings'); s.art={n.k for n in tp('artifacts')}; s.obj={n.k for n in tp('objectives')}
        s.reg={n.k for f in D if 'geographical_region' in f for n in D[f][0].v}; s.law=g('laws')|{y.k for n in tp('laws') for x in n.v if x.b() for y in x.v}
        s.tit={x.k for f in D if f.startswith('common/landed_titles/') for x,_ in D[f][0].anda() if x.b() and x.k and re.match(r'^[ekdcb]_',x.k)}
        s.gr={n.k:{o.g('name').v for o in n.v if o.k=='option' and o.g('name')} for n in tp('game_rules')}
        s.regj={n.k for f in J if 'geographical_region' in f for n in J[f][0].v}
        s.pais={}
        for n in tp('religions'):
            for x in n.v:
                if x.b() and x.k: s.pais[x.k]=n.k
        s.cpais={x.k:n.k for n in tp('cultures') for x in n.v if x.b() and x.k}
        # flags que o motor pode gravar: o jogo base le e tambem nunca grava
        le=collections.defaultdict(set); gr=collections.defaultdict(set)
        for f in J:
            for x,_ in J[f][0].anda():
                v=x.v if not x.b() else (x.g('flag').v if x.g('flag') else None)
                if x.k in FL: le[FL[x.k]].add(v)
                elif x.k in SETS: gr[SETS[x.k]].add(v)
        s.motor={(t,v) for t in le for v in le[t]-gr[t]}
        s.per=set(K.pers(D)); s.vivorel=set(); s.vivocul=set(); s.ganho=set(); s.fl=set(); s.mods=set(); s.et=set(); s.artd=set(); s.motivo={}
    def flag(s,t,v):
        if v is None: return True
        v=v.split('@')[0] if '@' in v else v
        if not v or (t,v) in s.motor: return True
        return any((q,v) in s.fl for q in ([t,'*'] if t!='*' else [x for x in list(SETS.values())]))
    def folha(s,x):
        """False = nunca verdadeiro, True = sempre, None = depende"""
        k=x.k; v=x.v
        if k in FL:
            if x.b(): v=x.g('flag').v if x.g('flag') else None
            return None if s.flag(FL[k],v) else s.nao(x,'flag nunca gravada: %s'%v)
        if x.b(): return None
        if k=='always': return v=='yes'
        if v in('ROOT','FROM','PREV','THIS','yes','no') or 'event_target' in str(v): return None
        if k=='trait': return None if v in s.ganho else s.nao(x,('traco inexistente: ' if v not in s.tr else 'traco que ninguem recebe: ')+v)
        if k=='religion_group': return None if v in s.rg and any(s.pais.get(r)==v for r in s.vivorel) else s.nao(x,('grupo de religiao inexistente: ' if v not in s.rg else 'grupo de religiao sem fieis: ')+v)
        if k in('religion','true_religion','secret_religion'):
            if v in s.pais: return None if v in s.vivorel else s.nao(x,'religiao sem fieis: '+v)
            return s.nao(x,'religiao inexistente: '+v) if re.match(r'^[a-z_]+$',v) and v not in('root','from','prev','liege') else None
        if k=='culture_group': return None if v in s.cg and any(s.cpais.get(r)==v for r in s.vivocul) else s.nao(x,('grupo de cultura inexistente: ' if v not in s.cg else 'grupo de cultura sem ninguem: ')+v)
        if k=='culture':
            if v in s.cpais: return None if v in s.vivocul else s.nao(x,'cultura sem ninguem: '+v)
            return s.nao(x,'cultura inexistente: '+v) if re.match(r'^[a-z_]+$',v) and v not in('root','from','prev','liege') else None
        if k in('has_landed_title','has_title','title','primary_title','real_primary_title') and re.match(r'^[ekdcb]_\w+$',v): return None if v in s.tit else s.nao(x,'titulo inexistente: '+v)
        if k in('society_member_of','is_in_society_of'): return None if v in s.soc else s.nao(x,'sociedade inexistente: '+v)
        if k in('has_building',): return None if v in s.bld else s.nao(x,'construcao inexistente: '+v)
        if k=='has_artifact': return None if v in s.art and v in s.artd else s.nao(x,'artefato que ninguem recebe: '+v)
        if k=='region': return None if v in s.reg or v in s.regj or not v.startswith(('world','custom')) else s.nao(x,'regiao inexistente: '+v)
        if k=='government': return None if v in s.gov else s.nao(x,'governo inexistente: '+v)
        if k in('has_character_modifier','has_province_modifier','has_holding_modifier','has_dynasty_modifier'): return None if v in s.mods else s.nao(x,'modificador nunca aplicado: '+v)
        if k=='year' and v.isdigit(): return True if int(v)<=7898 and x.o in('=','>=') else None
        return None
    def nao(s,x,m): s.motivo[id(x)]=m; return False
    def av(s,x,pilha=()):
        k=x.k
        if k in('NOT','NOR') and x.b():
            r=[s.av(y,pilha) for y in x.v]; return False if any(a is True for a in r) else True if r and all(a is False for a in r) else None
        if k=='NAND': r=s.todos(x,pilha); return None if r is None else not r
        if k=='OR' and x.b():
            r=[s.av(y,pilha) for y in x.v]; return True if any(a is True for a in r) else (False if r and all(a is False for a in r) else None)
        if k in('trigger_if','trigger_else','trigger_else_if','if','else','else_if','calc_true_if','conditional_tooltip'): return None
        if k in s.st and not x.b():
            if k in pilha: return None
            if (k,'g') not in s.memo: s.memo[k,'g']=None; s.memo[k,'g']=s.todos(s.sc[k][1],pilha+(k,))
            r=s.memo[k,'g']; return r if x.v!='no' else (None if r is None else not r)
        if x.b() and k not in FL:
            if k is None: return None
            m=re.match(r'^(persistent_)?event_target:(\S+)$',k)
            if m and m[2] not in s.et: return s.nao(x,'alvo de evento nunca gravado: '+m[2])
            if re.match(r'^[ekdcb]_\w+$',k) and k not in s.tit and k[2:] not in s.per: return s.nao(x,'titulo ou personagem inexistente: '+k)
            if k.startswith('offmap_') or k in('any_offmap_power','random_offmap_power'): return s.nao(x,'nao ha potencia fora do mapa')
            if k=='has_game_rule':
                a,b=x.g('name'),x.g('value')
                if a and a.v not in s.gr or (a and b and s.gr.get(a.v) and b.v not in s.gr[a.v]): return s.nao(x,'regra de jogo inexistente: %s'%(a and a.v))
                return None
            if any(y.k in('count','amount','text','name','type','who','value','percentage','date','flag','days') for y in x.v if not y.b()) and k not in('custom_tooltip','hidden_trigger','AND'):
                if not k.startswith(('any_','AND')): return None
            r=s.todos(x,pilha); return False if r is False else (r if k in('AND','hidden_trigger','custom_tooltip','hidden_tooltip') else None)
        return s.folha(x)
    def todos(s,n,pilha=()):
        r=[s.av(y,pilha) for y in n.v if y.k not in('text','factor','count')] if n.b() else [None]
        return False if any(a is False for a in r) else True if all(a is True for a in r) else None
    PRE={'religion','religion_group','culture','culture_group','has_character_flag','has_global_flag','trait','has_flag'}
    def motivos(s,n):
        """explica por que o bloco e falso"""
        o=[]
        def r(x,prof=0,p=()):
            if prof>12 or len(o)>4: return
            if s.av(x,p) is False:
                if id(x) in s.motivo: o.append(s.motivo[id(x)]); return
                if x.k=='always': o.append('always = no'); return
                if x.k in s.st and not x.b():
                    if x.k in p: return
                    o.append('via '+x.k)
                    for y in s.sc[x.k][1].v: r(y,prof+1,p+(x.k,))
                elif x.b() and x.k in('NOT','NOR'): o.append('nega algo sempre verdadeiro (linha %d)'%x.l)
                elif x.b():
                    for y in x.v: r(y,prof+1,p)
        for y in n.v if n.b() else (): r(y)
        return list(dict.fromkeys(o))[:5]
    def imposs(s,n):
        """evento impossivel? devolve o no culpado"""
        for x in n.v:
            if x.k in s.PRE and s.folha(x) is False: return [s.motivo.get(id(x),x.k)]
        t=n.g('trigger')
        if t and t.b() and s.todos(t) is False: return s.motivos(t) or ['condicoes que nunca valem']
        return None
    def dimp(s,d):
        for p in('potential','allow','from_potential'):
            t=d.g(p)
            if t and t.b() and s.todos(t) is False: return s.motivos(t) or ['condicoes que nunca valem']
        return None
    def colhe(s,n,trig):
        """anda pelo que pode executar; junta o que o codigo cria e o que ele chama"""
        p=[(n,trig,None)]
        while p:
            x,t,pai=p.pop()
            for y in x.v if x.b() else ():
                k=y.k; v=y.v; tt=t or (k in TRG and y.b())
                if k in SETS and not tt: s.fl.add((SETS[k],(v if not y.b() else y.g('flag').v if y.g('flag') else y.g('name').v if y.g('name') else '').split('@')[0]))
                if k in('flags','flag') and y.b(): s.fl|={('artifact',z.v) for z in y.v if z.k is None}|{('bloodline',z.v) for z in y.v if z.k is None}
                if not y.b():
                    if k in('flags','flag') and not tt: s.fl|={(q,v) for q in set(SETS.values())}
                    if v in s.ev and (k in('id','event',None) or k.isdigit() or 'event' in (k or '')): s.novo.add('e'+v)
                    if k in s.sc and (k in s.st or not tt or True): s.novo.add('s'+k)
                    if not tt:
                        if v in s.tr and k not in('remove_trait','opposites'): s.ganho.add(v)
                        if v in s.pais: s.vivorel.add(v)
                        if v in s.cpais: s.vivocul.add(v)
                        if k in('add_artifact','artifact','type','spawn_artifact','name'): s.artd.add(v)
                        if k in('name','modifier') or (k or '').startswith('add_') or (k or '').endswith('modifier'): s.mods.add(v)
                        if k in('save_event_target_as','save_global_event_target_as','persistent_event_target','save_persistent_event_target','target'): s.et.add(v)
                    elif k in('save_event_target_as','save_global_event_target_as'): s.et.add(v)
                    if k in s.dec: s.novo.add('d'+k)
                    if k is None and v in s.dec: s.novo.add('d'+v)
                    continue
                if k in s.sc: s.novo.add('s'+k)
                if k in('save_persistent_event_target','create_character','spawn_unit') and y.g('name') and not y.g('name').b(): s.et.add(y.g('name').v)
                if not tt:
                    q=y.g('limit')
                    if q and s.todos(q) is False: continue
                    q=y.g('trigger')
                    if q and q.b() and (k=='option' or (k or '').isdigit() or k in('desc','picture','title')) and s.todos(q) is False: continue
                    if (k or '').startswith('offmap_') or (re.match(r'^[ekdcb]_\w+$',k or '') and k not in s.tit and k[2:] not in s.per): continue
                p.append((y,tt,x))
    def roda(s,cort=None):
        C=K.pers(s.D); ini=(7898,1,1); dt=lambda z:tuple(map(int,z.split('.')))
        # quem vive no periodo jogavel
        for i,(n,f) in C.items():
            z=None
            for x in n.v:
                if x.b() and x.k and K.DT.match(x.k) and x.g('death'): z=dt(x.k)
            if z and z<ini: continue
            for x,c in n.anda():
                if x.b(): continue
                if x.k in('religion','secret_religion') : s.vivorel.add(x.v)
                elif x.k=='culture': s.vivocul.add(x.v)
                elif x.k in('add_trait','trait'): s.ganho.add(x.v)
        for f in s.D:
            if f.startswith('history/provinces/'):
                for x,_ in s.D[f][0].anda():
                    if x.k=='religion': s.vivorel.add(x.v)
                    elif x.k=='culture': s.vivocul.add(x.v)
        for f in s.D:
            if f.startswith('common/traits/'):
                for n in s.D[f][0].v:
                    if n.b():
                        g=lambda k:n.g(k) and n.g(k).v
                        if g('random')!='no' or g('birth') or g('inherit_chance') or g('education')=='yes' or g('leadership_traits') or g('is_epidemic') or g('is_illness') or g('both_parent_has_trait_inherit_chance') or g('pilgrimage'): s.ganho.add(n.k)
        raiz=[f for f in s.D if not f.startswith(('events/','common/scripted_effects/','common/scripted_triggers/','decisions/','common/traits/','common/religions/','common/cultures/','history/characters/'))]
        s.memo={}; s.novo=set(); viv=set()
        for i,(n,f) in C.items(): s.colhe(n,False)
        for f in s.D:
            if f.startswith(('common/religions/','common/cultures/','common/traits/')):
                a,b,c=set(s.vivorel),set(s.vivocul),set(s.ganho); s.colhe(s.D[f][0],False); s.vivorel,s.vivocul,s.ganho=a,b,c
        for f in raiz: s.colhe(s.D[f][0],False)
        base=set(s.novo)|{'e'+i for i,(f,n) in s.ev.items() if not(n.g('is_triggered_only') and n.g('is_triggered_only').v=='yes')}|{'d'+d for d in s.dec}
        s.direto=set(base); fila=set(base)
        def no(k): return {'e':s.ev,'s':s.sc,'d':s.dec}[k[0]].get(k[1:])
        # ponto fixo: refaz enquanto surgirem coisas novas
        volta=0; cham=set(base)
        while True:
            volta+=1; foto=(len(s.fl),len(s.ganho),len(s.vivorel),len(s.vivocul),len(s.mods),len(s.et),len(s.artd),len(viv),len(cham)); s.memo={}
            for f in raiz: s.novo=set(); s.colhe(s.D[f][0],False); cham|=s.novo
            fila=list(cham); vis=set(fila)
            while fila:
                k=fila.pop(); q=no(k)
                if not q: continue
                n=q[1]
                if k[0]=='e' and s.imposs(n): continue
                if k[0]=='d' and s.dimp(n): continue
                viv.add(k); s.novo=set(); s.colhe(n,k[1:] in s.st); cham|=s.novo; fila+=s.novo-vis; vis|=s.novo
            if foto==(len(s.fl),len(s.ganho),len(s.vivorel),len(s.vivocul),len(s.mods),len(s.et),len(s.artd),len(viv),len(cham)): break
        s.memo={}; s.viv=viv; s.cham=cham; s.voltas=volta
        # quem cita quem, sem olhar condicao
        s.cit=collections.defaultdict(set)
        for pre,m in(('e',s.ev),('s',s.sc),('d',s.dec)):
            for i,q in m.items():
                s.novo=set(); a=(s.fl,s.mods,s.et,s.ganho,s.vivorel,s.vivocul,s.artd); s.fl,s.mods,s.et,s.ganho,s.vivorel,s.vivocul,s.artd=[set(z) for z in a] if False else (set(),set(),set(),set(),set(),set(),set())
                for x,_ in q[1].anda():
                    if not x.b():
                        if x.v in s.ev and x.k in('id',None) or (x.v in s.ev and x.k and (x.k.isdigit() or 'event' in x.k)): s.cit['e'+x.v].add(pre+i)
                    if x.k in s.sc: s.cit['s'+x.k].add(pre+i)
                s.fl,s.mods,s.et,s.ganho,s.vivorel,s.vivocul,s.artd=a
        return s
def carrega():
    ef,D=L.scripts('efetivo'); J=L.scripts('jogo')[1]; return M(D,J).roda(),ef
if __name__=='__main__':
    import time; t=time.time(); s,ef=carrega()
    print('voltas',s.voltas,'%.0fs'%(time.time()-t)); c=collections.Counter(); mo=collections.Counter()
    for i,(f,n) in s.ev.items():
        k='e'+i; imp=s.imposs(n)
        r='vivo' if k in s.viv else 'impossivel' if imp else 'nunca chamado' if not (s.cit[k]-{k}) and k not in s.direto else 'so por codigo morto'
        c[r]+=1
        if imp: mo[re.sub(r' \(linha.*','',imp[-1])]+=1
    print(c); print(mo.most_common(60)); print('decisoes',len(s.dec),'impossiveis',[(d,s.dimp(q[1])[-1]) for d,q in s.dec.items() if s.dimp(q[1])][:80])
    for i,(f,n) in s.ev.items():
        if s.imposs(n): print(i,f[7:],n.l,s.imposs(n))

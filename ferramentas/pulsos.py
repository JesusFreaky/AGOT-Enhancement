"""Peso dos eventos de pulso e dos que rodam sozinhos: avalia o gatilho em uma amostra dos vivos do history (3 valores).
'custo' = condicoes avaliadas por ano no mundo inteiro, com o que nao se sabe contado como verdadeiro, salvo estados raros (preso, gravida, marcas). Estimativa, nao medicao."""
import alcance as A, ck2lib as L, corte as K, collections, random, csv, os, sys, re
from concurrent.futures import ProcessPoolExecutor
DATAS=((7898,1,1),(8129,4,1),(8299,3,3)); dt=lambda z:tuple(map(int,z.split('.')))
OR={'b':1,'c':2,'d':3,'k':4,'e':5}; TN={'BARON':1,'COUNT':2,'DUKE':3,'KING':4,'EMPEROR':5}
RARO={'prisoner','in_command','is_pregnant','has_character_flag','had_character_flag','has_character_modifier','is_ill','is_incapable','has_plot','is_plot_active','has_regent','war','is_exiled_or_in_hiding','has_ambition','has_focus','has_global_flag','had_global_flag','has_opinion_modifier','is_in_society','society_member_of','has_artifact','has_minor_title','preparing_invasion','has_job_title','is_reincarnated','has_concubinage','has_epidemic','is_inaccessible_trigger','has_any_opinion_modifier','has_dynasty_flag','is_tribal','controls_religion','num_of_artifacts','has_artifact_flag','has_law','is_voter','is_councillor','has_lover','is_consort','is_devil_worshiper_trigger','government','is_patrician','is_republic','is_merchant_republic','is_nomadic','mercenary','holy_order','is_theocracy','is_offmap_governor','society_is_criminal','is_devil_worshiper_trigger','has_earmarked_regiments','is_reincarnated','is_vice_royalty'}
W={'any_province':716,'random_province':716,'any_title':4666,'any_landed_title':4666,'random_title':4666,'any_bloodline':60,'any_society_member':60,'any_realm_character':60,'random_realm_character':60,'any_dynasty_member':20,'any_realm_lord':12,'any_realm_province':10,'any_courtier':10,'any_vassal':6,'any_society':20}
def foto(D,ini):
    C=K.pers(D); P={}
    for i,(n,f) in C.items():
        o={'tr':set()}; b=z=None
        for x in n.v:
            if not x.b():
                if x.k in('religion','culture','dynasty','female','father','mother'): o[x.k]=x.v
                elif x.k in('add_trait','trait'): o['tr'].add(x.v)
        for x in sorted((x for x in n.v if x.b() and x.k and K.DT.match(x.k)),key=lambda x:dt(x.k)):
            q=dt(x.k)
            if x.g('birth'): b=q
            if x.g('death'): z=min(z or q,q)
            if q>ini: continue
            for y in x.v:
                if y.b(): continue
                if y.k in('religion','culture','employer'): o[y.k]=y.v
                elif y.k in('add_trait','trait'): o['tr'].add(y.v)
                elif y.k=='remove_trait': o['tr'].discard(y.v)
                elif y.k in('add_spouse','add_consort'): o['cas']=1
                elif y.k=='remove_spouse': o.pop('cas',0)
        if not b or b>ini or (z and z<=ini): continue
        o['id']=i; o['age']=ini[0]-b[0]; o['tier']=0; o['ind']=False; P[i]=o
    hold=collections.defaultdict(set); lie={}
    for f in D:
        if not f.startswith('history/titles/'): continue
        t=f[15:-4]; h=l=None
        for x in sorted((x for x in D[f][0].v if x.b() and x.k and K.DT.match(x.k)),key=lambda x:dt(x.k)):
            if dt(x.k)>ini: break
            for y in x.v:
                if y.k=='holder': h=y.v
                if y.k=='liege': l=y.v
        if h in P: hold[h].add(t); lie[t]=l
    for h,t in hold.items():
        p=max(t,key=lambda q:OR[q[0]]); P[h]['tier']=OR[p[0]]; P[h]['tit']=t; P[h]['ind']=lie.get(p) in(None,'0')
    return list(P.values())
class V:
    def __init__(s,m,pop):
        s.m=m; s.id={p['id']:p for p in pop}; s.gv=[p for p in pop if p['tier']>=2]; s.n=len(pop); s.jog=sum(1 for p in pop if p['tier']>=2); s.ind=sum(1 for p in pop if p['ind'] and p['tier']>=2); s.memo={}
        s.w=dict(W,any_character=s.n,random_character=s.n,any_playable_ruler=s.jog,random_playable_ruler=s.jog,any_independent_ruler=s.ind,random_independent_ruler=s.ind,any_player=3)
    def gfx(s,cu):
        if not hasattr(s,'gf'):
            s.gf={}
            for f in s.m.D:
                if f.startswith('common/cultures/'):
                    for g in s.m.D[f][0].v:
                        q=lambda n:{z.v for y in n.v if y.b() and y.k in('graphical_cultures',) for z in y.v}
                        for y in g.v if g.b() else ():
                            if y.b(): s.gf[y.k]=q(y) or q(g)
        return s.gf.get(cu,())
    def peso(s,n,pil=()):
        """condicoes/efeitos de um bloco, com as varreduras"""
        t=0
        for y in n.v if n.b() else ():
            if y.k in s.m.sc and y.k not in pil:
                if y.k not in s.memo: s.memo[y.k]=0; s.memo[y.k]=min(s.peso(s.m.sc[y.k][1],pil+(y.k,)),20000)
                t+=s.memo[y.k] if y.k not in s.m.st else min(s.memo[y.k],6+s.memo[y.k]/3); continue
            if y.b() and y.k and y.k.startswith(('any_','random_')) and y.k!='random_list':
                q=y.g('limit') or y; t+=s.w.get(y.k,6)*(1+min(s.peso(q,pil),4))+(s.peso(y,pil) if y.g('limit') else 0)
            else: t+=1+(s.peso(y,pil) if y.b() else 0)
        return t
    def f(s,x,c,pil=()):
        """(valor, custo). valor None = nao se sabe"""
        k=x.k; v=x.v; m=s.m
        if k in('AND','hidden_trigger','custom_tooltip','ROOT'):
            return s.todos(x,c,pil) if x.b() else (None,1)
        if k=='OR':
            r=False; t=0
            for y in x.v:
                a,b=s.f(y,c,pil); t+=b
                if a is True: return True,t
                if a is None: r=None
            return r,t
        if k in('NOT','NOR'):
            r=True; t=0
            for y in x.v:
                a,b=s.f(y,c,pil); t+=b
                if a is True: return False,t
                if a is None: r=None
            return r,t
        if k=='NAND': a,b=s.todos(x,c,pil); return (None if a is None else not a),b
        if k in m.st and not x.b():
            if k in pil: return None,1
            a,b=s.todos(m.sc[k][1],c,pil+(k,)); return (a if v!='no' else None if a is None else not a),b+1
        if x.b():
            if k in RARO: return False,1
            if k in('liege','employer') or k=='primary_title' and x.g('title'):
                if k=='primary_title': a,b=s.todos(x,c,pil) if len(x.v)==1 else (None,s.peso(x)); return a,b
                l=s.id.get(c.get('employer')) if not c['tier'] else None
                if not l and not c['ind']:   # suserano desconhecido: usa um governante qualquer, sempre o mesmo
                    l=s.gv[int(re.sub(r'\D','',c['id']) or 0)*7919%len(s.gv)]
                if l and l is not c: a,b=s.todos(x,l,pil); return (False if a is False else None),b+1
                return (False if c['ind'] else None),s.peso(type(x)(None,None,[x],x.l))
            return None,s.peso(type(x)(None,None,[x],x.l))
        sim=v=='yes'
        def b(q): return (q==sim),1
        def cmp(q,w): o=x.o; return ({'<':q<w,'<=':q<=w,'>':q>w,'>=':q>=w}.get(o,q>=w)),1
        if k=='always': return b(True)
        if k=='ai': return b(True)
        if k=='has_dlc': return True,1
        if k=='age': return cmp(c['age'],float(v)) if re.match(r'^[\d.]+$',v) else (None,1)
        if k=='trait': return v in c['tr'],1
        if k=='graphical_culture': return v in s.gfx(c.get('culture')),1
        if k=='title' and re.match(r'^[ekdcb]_\w+$',v): return v in c.get('tit',()),1
        if k in('demesne_size','num_of_vassals') and not c['tier']: return False,1
        if k=='is_female': return b(c.get('female')=='yes')
        if k=='is_adult': return b(c['age']>=16)
        if k=='is_ruler': return b(c['tier']>0)
        if k in('is_landed','is_playable'): return b(c['tier']>=2)
        if k=='independent': return b(c['ind'])
        if k in('is_alive',): return b(True)
        if k=='is_married': return b('cas' in c)
        if k=='culture' and v in m.cpais: return c.get('culture')==v,1
        if k=='culture_group' : return m.cpais.get(c.get('culture'))==v,1
        if k in('religion','true_religion') and v in m.pais: return c.get('religion')==v,1
        if k=='religion_group': return m.pais.get(c.get('religion'))==v,1
        if k in('higher_tier_than','higher_real_tier_than') and v in TN: return c['tier']>TN[v],1
        if k in('lower_tier_than','lower_real_tier_than') and v in TN: return c['tier']<TN[v],1
        if k in('tier','real_tier') and v in TN: return c['tier']==TN[v],1
        if k in('has_landed_title','has_title') and re.match(r'^[ekdcb]_\w+$',v): return v in c.get('tit',()),1
        if k=='dynasty' and v.isdigit(): return c.get('dynasty')==v,1
        if k in RARO: return (not sim if v in('yes','no') else False),1
        return None,1
    def todos(s,n,c,pil=()):
        r=True; t=0
        for y in n.v if n.b() else ():
            if y.k=='text': continue
            a,b=s.f(y,c,pil); t+=b
            if a is False: return False,t
            if a is None: r=None
        return r,t
    def pre(s,e,c):
        for x in e.v:
            k=x.k; v=x.v
            if x.b(): continue
            if k=='lacks_dlc': return False   # supoe todas as DLCs
            if (k=='only_playable' and v=='yes' and c['tier']<2) or (k=='only_rulers' and v=='yes' and not c['tier']) or (k=='only_independent' and v=='yes' and not c['ind']) or (k=='only_men' and v=='yes' and c.get('female')=='yes') or (k=='only_women' and v=='yes' and c.get('female')!='yes'): return False
            if (k=='min_age' and c['age']<int(v)) or (k=='max_age' and c['age']>=int(v)) or (k=='ai' and v=='no'): return False
            if k in('is_part_of_plot','friends','rivals','is_patrician') and v=='yes': return False
            if k in('religion','religion_group','culture','culture_group','trait','has_character_flag','has_global_flag','prisoner','in_command','war','is_in_society','is_sick','is_married','has_job_title','is_part_of_plot') and s.f(x,c)[0] is False: return False
        return True
def um(a): return a
FREQ={'on_yearly_pulse':1,'on_bi_yearly_pulse':.5,'on_five_year_pulse':.2,'on_decade_pulse':.1,'on_yearly_childhood_pulse':1,'on_focus_pulse':1,'on_society_bi_yearly_pulse':.5,'on_startup':0}
def pulsos(m):
    """[(evento, pulso, lista, peso)]"""
    o=[]
    for f in m.D:
        if not f.startswith('common/on_actions/'): continue
        for n in m.D[f][0].v:
            if n.k not in FREQ: continue
            for y in n.v:
                if y.k=='events': o+=[(x.v,n.k,'sempre',0) for x in y.v if not x.b()]
                elif y.b() and y.k!='effect':
                    for x in y.v:
                        if x.b(): o+=[(z.v,n.k,'sorteio '+x.k,z.k) for z in x.v if not z.b() and z.k.isdigit() and z.v!='0']
                        elif x.k and x.k.isdigit() and x.v!='0': o.append((x.v,n.k,'sorteio' if y.k=='random_events' else 'sorteio '+y.k,x.k))
    return o
G=None
def ini():
    global G; m,_=A.carrega(); G=(m,)
def medir(m,pop,lista):
    random.seed(7); v=V(m,pop); gov=[p for p in pop if p['tier']>=2]; out=[p for p in pop if p['tier']<2]
    am=[(p,max(1,len(gov)/250)) for p in random.sample(gov,min(250,len(gov)))]+[(p,max(1,len(out)/450)) for p in random.sample(out,min(450,len(out)))]
    r={}
    for i in lista:
        if i not in m.ev: continue
        f,e=m.ev[i]; tr=e.g('trigger')
        if e.k=='province_event':   # provincias: sem estado conhecido, conta um terco das condicoes em cada uma das 716
            r[i]=(716,716,716,round(716*(.2+(v.peso(tr) if tr and tr.b() else 0)/3)),0,0); continue
        pf=ps=0; cus=cor=0.
        for c,w in am:
            cus+=.2*w; a0=cus
            if not v.pre(e,c): continue
            pf+=w; a,b=v.todos(tr,c) if tr and tr.b() else (True,0); cus+=b*w
            if a is not False: ps+=w
        im=sum(v.peso(x) for x in e.v if x.k=='immediate')
        op=[v.peso(x) for x in e.v if x.k=='option' and x.b()]
        r[i]=(len(pop),round(pf),round(ps),round(cus),im,round(sum(op)/len(op)) if op else 0)
    return r

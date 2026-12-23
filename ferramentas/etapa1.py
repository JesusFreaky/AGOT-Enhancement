"""Etapa 1 completa: corte de regioes sobre mod/ limpo (igual a v0.1.0). Uso: python etapa1.py [--grava]"""
import os, re, sys, glob, json, collections, subprocess
import edita as X, ck2lib as L, cortar as C
M=L.MOD; TX={}; ORIG={}; APAGA=set(); rel=collections.OrderedDict()
def carrega():
    for sub in('common','events','decisions','history','localisation/customizable_localisation','map'):
        for d,_,fs in os.walk(os.path.join(M,sub)):
            for f in fs:
                if f.lower().endswith('.txt'): p=os.path.join(d,f); k=os.path.relpath(p,M).replace(os.sep,'/'); TX[k]=X.le(p)
    for f in glob.glob(os.path.join(M,'localisation','*.csv')): k='localisation/'+os.path.basename(f); TX[k]=X.le(f)
    ORIG.update(TX)
def sub(f,a,b,n=1):
    nl='\r\n' if '\r\n' in TX[f] else '\n'; a=a.replace('\n',nl); b=b.replace('\n',nl)
    assert TX[f].count(a)==n,(f,a[:80],TX[f].count(a)); TX[f]=TX[f].replace(a,b)
SAG={'rhllor':['c_myr'],'starry_wisdom':['c_lorath','c_pyke'],'many_faced_god':['c_lys'],'gods_bone_mountains':['c_matakur'],'gods_bone_mountains_reformed':['c_matakur'],'moonsingers':['c_norvos'],'moonsingers_reformed':['c_norvos'],'corsair':['c_bloodstone','c_velos'],'pagan':['c_qohor'],'ruin_rel':['c_qohor'],'aztec':['c_oldvolantis'],'aztec_reformed':['c_oldvolantis']}
CAB=['d_yiti_gods_reformed','d_lion_night_reformed','d_shadowbinders_reformed','d_gods_nghai_reformed','d_stone_cow_reformed','d_jogos_pagan_reformed','d_nath_pagan_reformed']
MERC={'d_e_merc_inf_%d'%i for i in range(4,14)}; C.TIT|=MERC|{'k_fenqui','k_fujin','k_hezyin','k_hidden_city','k_nanqi','k_shadowlands','k_wan_ti'}   # titulares so da area
MORTOS={'essos.201','essos.203','essos.151','essos.154','invasions.609'}; DEC=set()
def antes():
    e='events/cold_winds_rising_events.txt'   # os Outros passam a entrar em Essos por Kayakayanaya
    assert len(re.findall(r'(?m)^\t\t820 = \{',TX[e]))==2; TX[e]=re.sub(r'(?m)^(\t\t)820( = \{)',r'\g<1>680\2',TX[e])
    f='common/landed_titles/zzz_winter_titles.txt'; assert TX[f].count('capital = 820 #The Five Forts')==1; TX[f]=TX[f].replace('capital = 820 #The Five Forts','capital = 680 #Kayakayanaya')
    w='events/wikid.txt'; R=X.arv(TX[w]); ed=[]
    novo={'touring_summer_sea':{'short_tour':['505','531'],'medium_tour':['505','531','515','526','368'],'long_tour':['505','515','526','531','368','625','613','606']},'touring_black_stone':{None:['162','471','419']}}
    n=0
    for x in R.anda():
        if x.k and x.k.isdigit() and x.b() and len(x.v)==1 and x.v[0].k=='save_event_target_as' and x.v[0].v=='tour_destination' and x.p.k=='if':
            fl=[]; st=None
            for q in [x.p]+x.p.pais():
                l=q.g('limit') if q.b() else None
                for y in (l.v if l else ()):
                    if y.k=='has_character_flag': fl.append(y.v)
                    if y.k=='check_variable': st=int(y.g('value').v)
            t=next((k for k in novo if k in fl),None)
            if t and st:
                li=novo[t][next((k for k in novo[t] if k in fl),None)]; n+=1
                if st<=len(li): ed.append((x.a,x.a+len(x.k),li[st-1]))
                else: ed.append((x.p.a,x.p.z,None))
    assert n==21,n
    for x in R.anda():   # o passeio pelo Mar de Jade sai do menu
        if x.k=='option' and x.g('name') and x.g('name').v=='EVTOPTEwikid.295': ed.append((x.a,x.z,None))
        if x.k=='check_variable' and x.p.k=='limit' and any(y.k=='has_character_flag' and y.v=='touring_black_stone' for y in x.p.v) and x.g('value').v=='7': ed.append((x.g('value').va,x.g('value').z,'4'))
    TX[w]=X.aplica(TX[w],ed)
    sub(w,'''	desc = { # Toad Isle
''','''	desc = { # Volantis
		text = EVTDESCwikid.306LONGBRIDGE
		picture = GFX_mazemakers
		trigger = { event_target:tour_destination = { province_id = 419 } has_character_flag = touring_black_stone }
	}
	desc = { # Toad Isle
''')
    def loc(f,ch,tr):
        ls=TX[f].split('\n'); ok=0
        for i,l in enumerate(ls):
            if l.split(';')[0]==ch:
                ok=1
                for a,b in tr:
                    a=a.encode('cp1252').decode('latin-1'); b=b.encode('cp1252').decode('latin-1')
                    assert a in l,(ch,a); l=l.replace(a,b)
                ls[i]=l
        assert ok,ch; TX[f]='\n'.join(ls)
    k='localisation/00_wikid_loc.csv'
    loc(k,'TOOLTIPwikid_summer_sea_s',[('Lotus Point, Naath and the Isle of Flies','Lotus Point, Heartvale and Goldenheart'),('Pointe-Lotus, Naath et l\'Ile des Taons','Pointe-Lotus, Valcoeur et Cœur-Dorée'),('Puerto del Loto, Naath y la Isla de las Moscas','Puerto del Loto, Heartvale y Aurocorazón')])
    loc(k,'TOOLTIPwikid_summer_sea_m',[('Goldenheart, Naath, the Isle of Flies and Ax Isle','Goldenheart, Moluu, Red Flower Bay and Lys'),('Cœur-Dorée, Naath, l\'Ile des Taons et l\'Ile de la Hache','Cœur-Dorée, Moluu, Val-aux-Pivoines et Lys'),('Puerto del Loto, Naath, Aurocorazón, Heartvale, la Isla de las Moscas y la Isla Hacha','Puerto del Loto, Heartvale, Aurocorazón, Moluu, el Valle de la Flor Roja y Lys')])
    loc(k,'TOOLTIPwikid_summer_sea_l',[('Naath, the Isle of Flies, Ax Isle and Talon','Lys, New Ghis, Astapor and Meereen'),('Naath, l\'Ile des Taons l\'Ile de la Hache et la Serre','Lys, la Nouvelle-Ghis, Astapor et Meereen'),('Moluu, Naath, Aurocorazón, el Valle de la Flor Roja, Heartvale, la Isla de las Moscas, Isla Hacha y la Isla Garra','Heartvale, Moluu, el Valle de la Flor Roja, Aurocorazón, Lys, Nuevo Ghis, Astapor y Meereen')])
    k='localisation/00_cold_winds.csv'
    for f,ch in((k,'EVTDESCcold_winds.702'),(k,'EVTDESCcold_winds.798B'),(k,'EVTDESCcold_winds.798D'),('localisation/00_chronicle_entries.csv','CHRONICLE_OTHERS_SPAWN_ESSOS'),('localisation/00_chronicle_entries.csv','CHRONICLE_OTHERS_DEFEATED_ESSOS')):
        ls=TX[f].split('\n'); ok=0
        for i,l in enumerate(ls):
            if l.split(';')[0]==ch:
                l2=re.sub(r"[Tt]he Five Forts",'Kayakayanaya',l); l2=l2.replace('des Cinq Forts','de Kayakayanaya').replace('les Cinq Forts','Kayakayanaya'); l2=re.sub(r'(de )?(los |Los |las )?Cinco (Fuertes|Fortalezas)',lambda m:(m[1] or '')+'Kayakayanaya',l2); assert l2!=l; ls[i]=l2; ok=1
        assert ok,ch; TX[f]='\n'.join(ls)
def ids(R):
    r={}
    for n in R.v:
        if n.k and n.k.endswith('event') and n.b() and n.g('id') and not n.g('id').b(): r.setdefault(n.g('id').v,[]).append(n)
    return r
def grafo(T):
    """eventos alcancaveis: raiz = citado fora de eventos, ou sem is_triggered_only"""
    E={}; A={}
    for f in T:
        if f.startswith('events/'): A[f]=X.arv(T[f]); [E.setdefault(i,[]).extend(v) for i,v in ids(A[f]).items()]
    raiz={i for i,v in E.items() if any(not(n.g('is_triggered_only') and n.g('is_triggered_only').v=='yes') for n in v)}
    for f in T:
        if f.startswith(('common/','decisions/','history/characters','history/titles','history/provinces')):
            for m in X.TOK.finditer(T[f]):
                s=m.group().strip('"')
                if s in E: raiz.add(s)
    ar={i:{x.v for n in v for x in n.anda() if not x.b() and x.v in E and x is not n.g('id')} for i,v in E.items()}
    vis=set(raiz); p=list(raiz)
    while p:
        for j in ar[p.pop()]:
            if j not in vis: vis.add(j); p.append(j)
    return set(E),vis
def eventos():
    """edita tudo que cita a area e remove eventos e decisoes que nao podem mais ocorrer"""
    base=dict(TX); E0,V0=grafo(ORIG)
    fs=[f for f in TX if f.startswith(('common/','events/','decisions/','localisation/custom')) and not f.startswith(('common/dynasties','common/trade_routes','common/bookmarks','common/alternate_start/x'))]
    mortos=set(MORTOS); dec=set()
    for volta in range(12):
        C.manual.clear(); C.mortos.clear(); C.feito.clear(); antes_n=(len(mortos),len(dec)); nova={}
        for f in fs:
            t=base[f]
            if volta and f not in tocar and not any(m in t for m in mortos): nova[f]=t; continue
            R=X.arv(t); ed=[]; ne=f.startswith('events/')
            if f.startswith('common/landed_titles'):
                for n in R.anda():
                    if n.k in C.TIT and n.b(): ed.append((n.a,n.z,None))
            if 'scripted_triggers' in f:
                for c in R.v:
                    if c.b(): C.cond(c,ed,f)
            else: C.efeito(R,ed,f)
            if ne:
                for i,v in ids(R).items():
                    if i in mortos: ed+=[(n.a,n.z,None) for n in v]
            for n in R.anda():
                if not n.b() and n.v in mortos:
                    if n.k=='id' and n.p.p is not None and n.p.p.k is not None or (n.k=='id' and not ne): ed.append((n.p.a,n.p.z,None)); C.vazio(n.p,ed)
                    elif n.k is None or f.startswith('common/on_actions'): ed.append((n.a,n.z,None))
                if n.k in dec and n.b() and n.p.k and n.p.k.endswith('decisions'): ed.append((n.a,n.z,None))
            for a in C.mortos:
                if a[1]=='evento': mortos.add(a[2])
                elif a[1]=='decisao': dec.add(a[2])
            nova[f]=X.aplica(t,ed) if ed else t
        tocar={f for f in fs if nova[f]!=base[f]}
        T=dict(TX); T.update(nova); E1,V1=grafo(T); orf=(V0-V1)-mortos; mortos|=orf
        print('volta',volta,'eventos',len(mortos),'orfaos novos',len(orf),'decisoes',len(dec))
        if (len(mortos),len(dec))==antes_n: break
    TX.update(nova); rel['eventos removidos']=sorted(mortos); rel['decisoes removidas']=sorted(dec); rel['feito']=dict(C.feito)
    rel['manual']=[(m[0].l,m[0].k,m[1],(m[0].pais() or [m[0]])[-1].g('id').v if (m[0].pais() or [m[0]])[-1].b() and (m[0].pais() or [m[0]])[-1].g('id') else '') for m in C.manual]
    rel['nunca valem']=sorted({(a[0],a[2]) for a in C.mortos if a[1]=='nunca vale'})
def resto():
    for f in list(TX):
        if f.startswith('common/landed_titles'):
            R=X.arv(TX[f]); ed=[]
            for n in R.anda():
                if n.k in CAB and n.b() and n.g('capital'): c=n.g('capital'); ed.append((c.va,c.z,'663'))
                for r,ts in SAG.items():
                    if n.k in ts and n.b() and n.p is not None and n.p.k: ed.append((n.va+1,n.va+1,('\r\n' if '\r\n' in TX[f] else '\n')+'\t\t\t\tholy_site = %s'%r))
            j=collections.defaultdict(list); fim=[]
            for a,z,n in ed: (j[a].append(n) if a==z else fim.append((a,z,n)))
            TX[f]=X.aplica(TX[f],fim+[(a,a,''.join(v)) for a,v in j.items()])
        if f.startswith('history/titles/') and f[15:-4] in C.TIT: APAGA.add(f)
        if f.startswith('history/provinces/') and re.match(r'\d+',f[18:]) and re.match(r'\d+',f[18:])[0] in C.PROV: APAGA.add(f)
        if f.startswith('history/characters/'):
            R=X.arv(TX[f]); ed=[(n.a,n.z,None) for n in R.v if n.k in C.PER]
            if ed:
                TX[f]=X.aplica(TX[f],ed)
                if len(ed)==len(R.v): APAGA.add(f)
    for f in('7898- Lengi Independence','8157- Yi Ti vs Leng','8282- Yi Ti - Three Emperors'): APAGA.add('history/wars/%s.txt'%f)
    f='history/technology/AGOT_technology.txt'; R=X.arv(TX[f]); TX[f]=X.aplica(TX[f],[(n.a,n.z,None) for n in R.anda() if n.k is None and not n.b() and n.v in C.TIT])
    f='common/bookmarks/00_bookmarks.txt'; R=X.arv(TX[f]); ed=[(n.a,n.z,None) for n in R.anda() if n.k=='selectable_character' and n.g('id').v in C.PER]; assert len(ed)==2; TX[f]=X.aplica(TX[f],ed)
    f='map/geographical_region.txt'; R=X.arv(TX[f]); ed=[]
    for r in R.v:
        if r.k in C.REG: ed.append((r.a,r.z,None)); continue
        for b in r.v:
            q=[x for x in b.v if x.v in C.TIT or x.v in C.REG or x.v in C.PROV]
            ed+=[(b.a,b.z,None)] if q and len(q)==len(b.v) else [(x.a,x.z,None) for x in q]
    TX[f]=X.aplica(TX[f],ed)
    f='common/trade_routes/essos_trade_routes.txt'; R=X.arv(TX[f]); ed=[]
    fe=next(r for r in R.v if r.k=='far_east_trade_route')
    for b in fe.v:
        if b.k=='start': ed.append((b.va,b.z,'{				# Start provinces of trade route\n\t\t674 # Bayasabhad\n\t\t678 # Samyriana\n\t\t680 # Kayakayanaya\n\t}'.replace('\n','\r\n' if '\r\n' in TX[f] else '\n')))
        if b.k=='path':
            v=[x.v for x in b.v]
            if set(v)&C.PROV or v[0] in('1101','1102','790','1100','1019','1110'): ed.append((b.a,b.z,None))
    so=next(r for r in R.v if r.k=='southern_trade_route')
    for b in so.v:
        if b.k=='start': ed+=[(x.a,x.z,None) for x in b.v if x.v in C.PROV]
        if b.k=='path' and {x.v for x in b.v}&C.PROV: ed.append((b.a,b.z,None))
    TX[f]=X.aplica(TX[f],ed)
    f='common/alternate_start/01_spread.txt'; R=X.arv(TX[f]); ad=next(n for n in R.v if n.k=='adjacencies'); TX[f]=X.aplica(TX[f],[(n.a,n.z,None) for n in ad.v if n.k in C.PROV or n.v in C.PROV])
    for f in list(TX):   # sobras sem efeito
        if f.startswith('common/artifact_spawns/') or f=='events/unoccupied_province_events.txt':
            ed=[(n.a,n.z,None) for n in X.arv(TX[f]).anda() if n.b() and (n.k=='NOT' and not n.v or n.k=='if' and [x.k for x in n.v]==['limit'])]
            if ed: TX[f]=X.aplica(TX[f],ed); print('sobras',f,len(ed))
    f='events/roberts_rebellion_events.txt'   # linhagem de Khiara, fundadora que sai
    assert 'type = khiara_the_great' not in TX[f]; f='common/bloodlines/00_bloodlines.txt'; R=X.arv(TX[f]); TX[f]=X.aplica(TX[f],[(n.a,n.z,None) for n in R.v if n.k=='khiara_the_great'])
    assert 'khiara_the_great' not in TX[f] or not re.search(r'c_15055963\s*=',TX[f])
def main():
    assert not subprocess.run(['git','diff','--quiet','v0.1.0','--','mod'],cwd=L.REPO).returncode,'mod/ ja alterado'
    carrega(); antes(); eventos(); resto()
    sobra=[]
    for f in TX:
        if f in APAGA or not f.endswith('.txt') or f.startswith(('common/dynasties','map/')): continue
        for n in X.arv(TX[f]).anda():
            if C.cita(n) and not(f.startswith('common/alternate_start') and n.k and n.k.isdigit()): sobra.append((f,n.l,n.k,n.v if not n.b() else '{'))
    print(json.dumps(rel,indent=0,ensure_ascii=False)[:9000]); print('SOBRA',len(sobra),sobra[:40]); mud=[f for f in TX if TX[f]!=ORIG[f] and f not in APAGA]; print('alterados',len(mud),'apagados',len(APAGA))
    if '--grava' in sys.argv:
        for f in mud: X.grava(os.path.join(M,f),TX[f])
        for f in APAGA: os.remove(os.path.join(M,f))
        json.dump(rel,open(os.path.join(L.REPO,'auditoria','etapa1_resultado.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
if __name__=='__main__': main()

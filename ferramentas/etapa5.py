"""Segundo corte: Kayakayanaya, Samyriana e Bayasabhad; Yinishar passa a The Skahazadhan e k_hyrkoon sai. Uso: python etapa5.py [--grava]"""
import os, re, sys, json, csv
import alvo, ck2lib as L, fronteira as F
BASE={'d_kayakayanaya','d_samyriana','d_bayasabhad'}; ARQ=os.path.join(L.REPO,'auditoria','corte2_alvo.json')
def congela():
    ef,D,pais,prov=F.base(); dentro=lambda t: t=='k_hyrkoon' or t in BASE or bool(BASE&set(pais.get(t,[])))
    donos={}
    for f in D:
        if f.startswith('history/titles/'):
            for x,_ in D[f][0].anda():
                if x.k=='holder' and not x.b(): donos.setdefault(x.v,set()).add(f[15:-4])
    C={n.k:(n,f) for f in D if f.startswith('history/characters/') for n in D[f][0].v if n.b() and n.k}
    T={t for t in pais if dentro(t)}; cul={'kayakayanayan','bayasabhadi'}
    P={i for i in C if donos.get(i,set())&T and donos[i]<=T or C[i][0].g('culture') and C[i][0].g('culture').v in cul and donos.get(i,set())<=T}
    while True:
        n={i for i,(c,f) in C.items() if i not in P and f.endswith('bone mountains.txt') and not donos.get(i,set())-T and any(x.k in('father','mother') and not x.b() and x.v in P for x,_ in c.anda())}
        if not n: break
        P|=n
    P.discard('999006666')   # o rei dos Outros fica
    json.dump(dict(provincias=sorted(p for p,(t,_,_) in prov.items() if dentro(t)),titulos=sorted(T),regioes=[],personagens=sorted(P)),open(ARQ,'w',encoding='utf-8'),indent=0)
if not os.path.exists(ARQ): congela()
A=json.load(open(ARQ,encoding='utf-8')); alvo.le=lambda: A
import edita as X, cortar as C, etapa1 as E
TX=E.TX; YIN='660'
def nl(f): return '\r\n' if '\r\n' in TX[f] else '\n'
def titulos():
    f='common/landed_titles/essos_titles.txt'; R=X.arv(TX[f]); hy=next(n for n in R.v if n.k=='k_hyrkoon'); y=hy.g('d_adakhakileki'); sk=next(n for n in R.anda() if n.k=='k_skahazadhan'); ult=sk.v[-1]
    t=TX[f][TX[f].rfind('\n',0,y.a)+1:y.z]; assert t.startswith('\td_adakhakileki')
    t=''.join('\t'+l if l.strip() else l for l in t.splitlines(True))
    TX[f]=X.aplica(TX[f],[(ult.z,ult.z,nl(f)+nl(f)+t),(hy.a,hy.z,None)])
    R=X.arv(TX[f]); ed=[]
    for r in('c_yinishar','c_w_stoneroad','c_saaleq','c_hubreq'):   # c_adakhakileki ja era sagrado
        n=next(n for n in R.anda() if n.k==r and n.b()); ed.append((n.va+1,n.va+1,''.join(nl(f)+'\t\t\t\tholy_site = '+g for g in('gods_bone_mountains','gods_bone_mountains_reformed'))))
    TX[f]=X.aplica(TX[f],ed)
    k=0
    for f in('common/landed_titles/merc_titles.txt','common/landed_titles/special_titles.txt','common/landed_titles/zzz_winter_titles.txt'):
        ed=[]
        for n in X.arv(TX[f]).v:
            c=n.g('capital') if n.b() else None
            if c is not None and c.v in C.PROV:
                z=TX[f].find('\n',c.z); z=z-1 if TX[f][z-1]=='\r' else z; ed.append((c.va,z,YIN+' #Yinishar')); k+=1; print('capital',n.k)
        TX[f]=X.aplica(TX[f],ed)
    assert k==8,k
def outros():
    f='events/cold_winds_rising_events.txt'; TX[f],n=re.subn(r'(?m)^(\t\t)680( = \{)',r'\g<1>%s\2'%YIN,TX[f]); assert n==2,n
    for f,chs in(('localisation/00_cold_winds.csv',('EVTDESCcold_winds.702','EVTDESCcold_winds.798B','EVTDESCcold_winds.798D')),('localisation/00_chronicle_entries.csv',('CHRONICLE_OTHERS_SPAWN_ESSOS','CHRONICLE_OTHERS_DEFEATED_ESSOS'))):
        ls=TX[f].split('\n')
        for ch in chs:
            i=next(i for i,l in enumerate(ls) if l.split(';')[0]==ch); assert 'Kayakayanaya' in ls[i],ch; ls[i]=ls[i].replace('Kayakayanaya','Yinishar')
        TX[f]='\n'.join(ls)
def else_solto(t):
    """o ultimo ramo do lider de revolta das Bone Mountains passa a valer sempre"""
    ed=[]
    for n in X.arv(t).anda():
        if n.k=='else' and n.p.k=='else_if' and n.p.v[0].k=='limit' and n.p.v[0].g('region') and n.p.v[0].g('region').v=='world_bone_mountains' and n.p.v[1] is n: ed+=[(n.a,n.va+1,None),(n.z-1,n.z,None)]
    assert len(ed)==2; return X.aplica(t,ed)
def resto():
    for f in list(TX):
        if f.startswith('history/titles/') and f[15:-4] in C.TIT: E.APAGA.add(f)
        m=re.match(r'history/provinces/(\d+)',f)
        if m and m[1] in C.PROV: E.APAGA.add(f)
        if f.startswith('history/characters/'):
            R=X.arv(TX[f]); ed=[(n.a,n.z,None) for n in R.v if n.k in C.PER]
            if ed:
                TX[f]=X.aplica(TX[f],ed)
                if len(ed)==len(R.v): E.APAGA.add(f)
    f='history/technology/AGOT_technology.txt'; TX[f]=X.aplica(TX[f],[(n.a,n.z,None) for n in X.arv(TX[f]).anda() if n.k is None and not n.b() and n.v in C.TIT])
    f='map/geographical_region.txt'; ed=[]
    for r in X.arv(TX[f]).v:
        for b in r.v:
            q=[x for x in b.v if x.v in C.TIT or x.v in C.PROV]
            if 'k_hyrkoon' in {x.v for x in q}: ed+=[(x.a,x.z,'d_adakhakileki') if x.v=='k_hyrkoon' else (x.a,x.z,None) for x in q]; print('regiao',r.k)
            else: ed+=[(b.a,b.z,None)] if q and len(q)==len(b.v) else [(x.a,x.z,None) for x in q]
    TX[f]=X.aplica(TX[f],ed)
    f='common/trade_routes/essos_trade_routes.txt'; ed=[]
    for r in X.arv(TX[f]).v:
        for b in r.v:
            v=[x.v for x in b.v] if b.b() else []
            if r.k=='far_east_trade_route' and b.k=='start': ed.append((b.va,b.z,'{				# Start provinces of trade route\n\t\t660 # Yinishar\n\t\t665 # Saaleq\n\t}'.replace('\n',nl(f))))
            elif b.k=='path' and set(v)&C.PROV:
                if v==['674','671','665','664','663']: ed.append((b.a,b.z,'path = { # Saaleq - Qarth\n\t\t665 664 663\n\t}'.replace('\n',nl(f))))
                else: ed.append((b.a,b.z,None)); print('rota sai',v)
    TX[f]=X.aplica(TX[f],ed)
    f='common/alternate_start/01_spread.txt'; ad=next(n for n in X.arv(TX[f]).v if n.k=='adjacencies'); TX[f]=X.aplica(TX[f],[(n.a,n.z,None) for n in ad.v if n.k in C.PROV or n.v in C.PROV])
def main():
    E.carrega(); E.MORTOS.clear(); titulos(); outros(); E.eventos(); TX['events/rebel_events_the_old_gods.txt']=else_solto(TX['events/rebel_events_the_old_gods.txt']); resto(); sobra=[]
    for f in TX:
        if f in E.APAGA or not f.endswith('.txt') or f.startswith('common/dynasties'): continue
        for n in X.arv(TX[f]).anda():
            if C.cita(n): sobra.append((f,n.l,n.k,n.v if not n.b() else '{'))
    mud=[f for f in TX if TX[f]!=E.ORIG[f] and f not in E.APAGA]
    print(json.dumps(E.rel,indent=0,ensure_ascii=False)[:5000]); print('SOBRA',len(sobra),sobra[:40]); print('alterados',len(mud),mud,'apagados',len(E.APAGA),'personagens',len(C.PER),'titulos',len(A['titulos']),'provincias',A['provincias'])
    if '--grava' in sys.argv:
        for f in mud: X.grava(os.path.join(L.MOD,f),TX[f])
        for f in E.APAGA: os.remove(os.path.join(L.MOD,f))
        json.dump(E.rel,open(os.path.join(L.REPO,'auditoria','etapa5_resultado.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
if __name__=='__main__': main()

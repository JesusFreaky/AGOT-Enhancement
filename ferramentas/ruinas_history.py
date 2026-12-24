"""Donos de ruina: de unoccupied.1 (dia 0) para o history, no modelo que o AGOT ja usa em 123456 a 123460.

aplica            move (uma vez so)
confere <ref>     compara com o evento do commit de antes, nas 22 datas dos cenarios, em toda virada e em todo ano de 7898 a 8305
As ruinas da peninsula valiriana e c_qal ficam no evento. Quem fica com o que veio do save de 8299.3.4 (os 90 donos criados batem um a um):
em c_ghozai, c_sar_mell e c_tyvis o segundo dono criado fica com o condado e o primeiro morre no dia seguinte.
"""
import sys,re,os,glob,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import edita as X
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M='mod/AGOT Enhancement/'; EV=M+'events/unoccupied_province_events.txt'; CH=M+'history/characters/unoccupied.txt'; TI=M+'history/titles/'
VAL={'dalos','telyria','anogaria','velos','elos','qal'}; HERDA={'c_ghozai','c_sar_mell','c_tyvis'}; ID0=123461
FICA={'b_essaria1','b_ghardaq2'}  # o history delas muda o governo do dono (comando militar) no carregamento
MIN=(7898,1,1)
d=lambda s:tuple(map(int,s.split('.'))) if '.' in s else (int(s),1,1)
sd=lambda q:'%d.%d.%d'%q
def linhas(t):
    """(no criador, no new_character, de, ate, no pai)"""
    ev=next(n for n in X.arv(t).v if n.b() and n.g('id') and n.g('id').v=='unoccupied.1'); L=[]
    def anda(n,de,ate,alt):
        for i,x in enumerate(n.v):
            if x.k in('if','else') and x.b():
                a,z,al=de,ate,alt; l=x.g('limit')
                for y in l.v if l else []:
                    if y.k=='is_alternate_start': al=True
                    elif y.k=='NOT':
                        assert len(y.v)==1 and y.v[0].k in('year','start_date'),y.v[0].k; z=min(z,d(y.v[0].v))
                    else: assert y.k in('year','start_date'),y.k; a=max(a,d(y.v))
                anda(x,a,z,al)
            elif x.k=='create_character': assert n.v[i+1].k=='new_character'; L.append((x,n.v[i+1],de,ate,n))
    anda(ev.g('option'),(1,1,1),(9999,1,1),False); return L
alvo=lambda nw:next(y for y in nw.v if re.match(r'[cb]_',y.k or ''))
def condado(L,i):
    """condado a que a linha pertence: ela mesma ou a ultima c_ antes dela no mesmo bloco"""
    for j in range(i,-1,-1):
        if L[j][4] is not L[i][4]: return None
        k=alvo(L[j][1]).k
        if k.startswith('c_'): return k
    return None
def escolhe(t):
    L=linhas(t); r=[]
    for i,(c,nw,de,ate,p) in enumerate(L):
        if ate<=MIN: continue
        k=alvo(nw).k; sub=k.startswith('b_') and alvo(nw).g('add_building') is not None; co=None if sub else condado(L,i)
        if co and co[2:] in VAL or k in FICA: continue
        r.append(dict(c=c,nw=nw,de=max(de,(7000,1,1)),ate=ate,t=k,sub=sub,co=co))
    return r
def donos(r):
    """personagens finais: titulos, efeitos"""
    s=[]
    for x in r:
        if x['t'] in HERDA: x['morto']=True; continue
        y=dict(x); y['tit']=[x['t']]
        if x['co'] in HERDA and x['t'].startswith('b_') and not any(q['co']==x['co'] for q in s): y['tit']=[x['co'],x['t']]; y['ef']=next(q for q in r if q['t']==x['co'])
        s.append(y)
    return s
def aplica():
    p=os.path.join(R,EV); t=X.le(p); r=escolhe(t); s=donos(r); out=''; N='\r\n'
    fl=lambda nw:re.findall(r'set_province_flag = (\w+)',t[nw.a:nw.z])
    for i,x in enumerate(s):
        cid=ID0+i; nas=(x['de'][0]-30,1,1); e=x.get('ef',x); nw=e['nw']; a=alvo(nw); E=[]
        if a.k.startswith('c_'): E=['%s = { location = { set_province_flag = %s } }'%(a.k,fl(nw)[0]),'character_event = { id = unoccupied.101 }']
        elif x['sub']:
            b=a.g('add_building').v; g=a.g('set_title_flag').v; E=['%s = {'%a.k,'\tlocation = { set_province_flag = %s }'%fl(nw)[0],'\tadd_building = '+b,'\tset_title_flag = '+g,'}']
        if a.k.startswith('c_') or x['sub']: E=['set_defacto_liege = THIS']+E
        if x['sub']: E.append('recalc_succession = yes')
        L=['#'+' '.join(x['tit']),'%d = {'%cid,'\tname = " "','\treligion="ruin_rel"','\tculture="ruin"','\t%s = {'%sd(nas),'\t\tbirth="%s"'%sd(nas),'\t\teffect = {','\t\t\tif = {','\t\t\t\tlimit = { is_ruler = no }','\t\t\t\tdeath = yes','\t\t\t}','\t\t\tif = {','\t\t\t\tlimit = { is_ruler = yes }','\t\t\t\tadd_trait = ruin']+['\t\t\t\t'+q for q in E]+['\t\t\t}','\t\t}','\t}','}']
        out+=N.join(L)+N
        for k in x['tit']:
            f=os.path.join(R,TI+k+'.txt'); h=X.le(f) if os.path.exists(f) else ''; nl='\r\n' if '\r\n' in h or not h else '\n'
            lg='0' if k.startswith('c_') or x['sub'] else '"%s"'%x['co']
            h=h.rstrip()+(nl if h.strip() else '')
            # em ordem de data: entra depois da ultima data <= de
            ns=[n for n in X.arv(h).v if n.k and re.match(r'\d+\.\d+\.\d+$',n.k)]; dep=[n for n in ns if d(n.k)>x['de']]; pos=h.rfind('\n',0,dep[0].a)+1 if dep else len(h)
            bl='%s = { holder=%d liege=%s } #ruin%s'%(sd(x['de']),cid,lg,nl)
            if x['ate']<(9999,1,1) and not any(d(n.k)==x['ate'] and n.g('holder') for n in ns): bl+='%s = { holder=0 }%s'%(sd(x['ate']),nl)
            X.grava(f,h[:pos]+bl+h[pos:])
    f=os.path.join(R,CH); h=X.le(f).rstrip(); X.grava(f,h+N+'#AGOT Enhancement: owners that unoccupied.1 used to create on day 0'+N+out)
    # tira do evento, de tras para a frente
    for x in reversed(r):
        a=t.rfind('\n',0,x['c'].a)+1; z=t.index('\n',x['nw'].z)+1; assert not t[a:x['c'].a].strip() and not t[x['nw'].z:z].strip(),t[a:z][-80:]; t=t[:a]+t[z:]
    # blocos if que ficaram so com limit
    while True:
        ev=next(n for n in X.arv(t).v if n.b() and n.g('id') and n.g('id').v=='unoccupied.1'); vz=[n for n in ev.anda() if n.k=='if' and n.b() and [q.k for q in n.v]==['limit']]
        if not vz: break
        n=vz[-1]; a=t.rfind('\n',0,n.a)+1; z=t.index('\n',n.z)+1; t=t[:a]+t[z:]
    X.grava(p,t); print('comandos tirados',len(r),'personagens no history',len(s),'ids',ID0,ID0+len(s)-1)
def estado(ev,hist,q):
    """titulo -> (dono de ruina, bandeira da provincia, construcao, vassalo de) na data q; hist: id -> texto, titulos"""
    e={}
    r=[x for x in ev if x['de']<=q<x['ate']]
    for x in donos(r):
        w=x.get('ef',x); g=lambda p:tuple(re.findall(p,w['tx']))
        for k in x['tit']: e[k]=(g(r'set_province_flag = (\w+)') if k[0]=='c' or x['sub'] else (),g(r'add_building = (\w+)'),g(r'set_title_flag = (\w+)'),None if k[0]=='c' or x['sub'] else x['co'],k[0]=='c' and 'unoccupied.101' in w['tx'])
    T,C=hist
    for k,ns in T.items():
        h=l=None
        for n in ns:
            if d(n.k)<=q:
                if n.g('holder'): h=n.g('holder').v
                if n.g('liege'): l=n.g('liege').v
        if h in C:
            nas,tx=C[h]; assert nas<=q and 'add_trait = ruin' in tx and k not in e,(k,h,q); g=lambda p:tuple(re.findall(p,tx)); sub='add_building' in tx
            assert not(sub or k[0]=='c') or 'set_defacto_liege = THIS' in tx
            e[k]=(g(r'set_province_flag = (\w+)') if k[0]=='c' or sub else (),g(r'add_building = (\w+)'),g(r'set_title_flag = (\w+)'),None if l=='0' else l,k[0]=='c' and 'unoccupied.101' in tx)
    return e
def confere(ref):
    g=lambda p:subprocess.run(['git','show',ref+':'+p],cwd=R,capture_output=True).stdout.decode('latin-1'); nov=X.le(os.path.join(R,EV)); ant=g(EV)
    def ev(t):
        r=escolhe(t)
        for x in r: x['tx']=t[x['nw'].a:x['nw'].z]
        return r
    A,B=ev(ant),ev(nov); ch=X.le(os.path.join(R,CH)); C={n.k:(d(next(y.k for y in n.v if y.b() and y.g('birth'))),ch[n.a:n.z]) for n in X.arv(ch).v if n.k and int(n.k)>=ID0}
    T={}
    for f in glob.glob(os.path.join(R,TI,'*.txt')):
        h=X.le(f)
        if '#ruin' in h and re.search(r'holder=1234[6-9]\d|holder=1235\d\d',h): T[os.path.basename(f)[:-4]]=[n for n in X.arv(h).v if n.k and re.match(r'\d+\.\d+\.\d+$',n.k)]
    bm=[d(x) for x in re.findall(r'(?m)^[^#\n]*\bdate = (\d+\.\d+\.\d+)',X.le(os.path.join(R,M+'common/bookmarks/00_bookmarks.txt')))]
    D=set(bm)|{(y,m,1) for y in range(7898,8306) for m in(1,7)}
    for x in A:
        for q in(x['de'],x['ate']): D|={q,(q[0]-1,12,31),(q[0],q[1],max(1,q[2]-1))}
    for ns in T.values():
        for n in ns: q=d(n.k); D|={q,(q[0],q[1],max(1,q[2]-1))}
    D=sorted(q for q in D if (7898,1,1)<=q<=(8305,12,31)); ruim=[(q,set(a.items())^set(b.items())) for q in D for a,b in [(estado(A,({},{}),q),estado(B,(T,C),q))] if a!=b]
    fora=lambda t:[alvo(x[1]).k for x in linhas(t)]; ca,cb=fora(ant),fora(nov); mov={x['t'] for x in A}
    print('evento antes',len(ca),'depois',len(cb),'| nao movidos iguais',[k for k in ca if k not in mov]==cb,'| ainda por mover',len(B))
    print('cenarios',len(set(bm)),'datas',len(D),'diferentes',len(ruim),ruim[:2]); print('titulos com ruina por cenario',[(sd(q),len(estado(B,(T,C),q))) for q in sorted(set(bm))])
    usados={n.g('holder').v for ns in T.values() for n in ns if n.g('holder')}; print('personagens sem titulo',set(C)-usados,'| repetidos no history',[k for k in C if sum(len(re.findall(r'(?m)^%s\s*='%k,X.le(f))) for f in glob.glob(os.path.join(R,M,'history/characters/*.txt')))!=1])
if __name__=='__main__': aplica() if sys.argv[1]=='aplica' else confere(sys.argv[2])

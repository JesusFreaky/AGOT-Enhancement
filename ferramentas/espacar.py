"""Move eventos de tempo medio para pulsos, mantendo a frequencia. Uso: espacar.py GRUPO aplica; espacar.py tabela mostra os numeros.
Conta: o jogo da 50% de chance de o evento ocorrer dentro do tempo medio M. Em um pulso de T meses, chance = 1-2^(-T/M).
Cada modificador f vira k = (2^(T/(M*f))-1)/(2^(T/M)-1), que multiplica o peso do evento contra o peso de 'nada'."""
import sys,os,glob,random,json
import ck2lib as L, edita as X
A,B,C=12,24,60; NOME={A:'on_yearly_pulse',B:'on_bi_yearly_pulse',C:'on_five_year_pulse'}
G={'religiao':{'religious.2':B,'religious.201':B,'religious.4':A,'SoA.4030':A,'SoA.3000':C,'cold_winds.10':B,'essos.184':A,'essos.9':C,'warlock.0':C,'red_priest.1':A,'ironborn_events.10':B,'high_valyrian.15':C,'high_valyrian.20':C,'RIP.21000':C,'635099':C,'TOG.3250':B},
'familia':{'WoL.1160':A,'WoL.1150':A,'WoL.1000':A,'WoL.1100':A,'64200':A,'64080':A,'190046':B,'69039':A,'69038':A,'69064':A,'89015':A,'89020':A,'89030':A,'widowed.5':A,'REP.160':A,'REP.162':A},
'amizade':{**{'friends_rivals.%d'%i:A for i in(200,202,204,206,208,216,218,220,226,228)},'2480':A},
'corte':{'75000':B,'75001':B,'75002':B,'75003':B,'105075':A,'105100':A,'105150':A,'105200':A,'105250':A,'73560':A,'maester.3':A,'court.50':B,'50010':A,'slavery.1100':A,'TOG.168':B},
'regioes':{'mountain_clans.17':B,'words_events.1':B,'words_events.5':B,'words_events.8':B,'nightswatch.14':B,'nightswatch.25':C,'nightswatch.92':C,'nightswatch.97':C,'nightswatch.98':C,'volantis.118':B,'volantis.120':B,'skinchanger.15':B,'55010':A,'fire_obsessed.1':A,'250281':B,'dragon.2696':A,'dragon.1099':B,'dragon.66':A}}
AMANTE={'WoL.1160','69039','64080'}   # has_lover = yes antes de percorrer amantes
SAIDA=os.path.join(L.MOD,'common/on_actions/01_agot_enhancement_pulses.txt'); DADOS=os.path.join(L.REPO,'auditoria','espacados.json')
def odds(T,M): return 2**(T/M)-1
def acha():
    R={}
    for p in glob.glob(L.MOD+'/events/*.txt'):
        t=X.le(p)
        for n in X.arv(t).v:
            if n.b() and n.g('id') is not None and 'mean_time_to_happen' in t[n.a:n.z]: R[n.g('id').v]=(p,n)
    return R
def num(x): return ('%.4f'%x).rstrip('0').rstrip('.') if x>=.01 else ('%.5f'%x).rstrip('0')
def dados(n,T):
    m=n.g('mean_time_to_happen'); y,o,d=m.g('years'),m.g('months'),m.g('days'); assert (y or o) and not d
    M=float(y.v)*12 if y else float(o.v); mods=[x for x in m.v if x.k=='modifier']; assert all(x.k in('modifier','years','months') for x in m.v),[x.k for x in m.v]
    return m,(y or o),M,[(x.g('factor'),float(x.g('factor').v)) for x in mods]
def pesos(T,M):
    p=1-2**(-T/M); tot=100000 if p>=.01 else 200000; e=max(1,round(p*tot)); return p,e,tot-e
def fatores(T,M,fs,e,z):
    """entre 1/f e a conta exata de um modificador so, escolhe a mistura com menor erro quando varios se somam"""
    def ks(t): return [(1/f)**(1-t)*(odds(T,M*f)/odds(T,M))**t for f in fs]
    if not fs: return []
    return min((ks(t/10) for t in range(11)),key=lambda k:erro(dict(T=T,M=M,f=fs,k=k,peso=e,nada=z),600))
def aplica(g):
    R=acha(); J=json.load(open(DADOS)) if os.path.exists(DADOS) else {}; por={}
    for i,T in G[g].items():
        p,n=R[i]; m,b,M,fs=dados(n,T); q,e,z=pesos(T,M); ks=[]
        assert n.g('is_triggered_only') is None
        ed=por.setdefault(p,[]); ed+= [(m.a,m.a+len('mean_time_to_happen'),'weight_multiplier'),(b.a,b.z,'days = 1')]
        ks=fatores(T,M,[f for _,f in fs],e,z)
        for (x,f),k in zip(fs,ks): ed.append((x.va,x.z,num(k)))
        t=X.le(p); nl='\r\n' if '\r\n' in t else '\n'; ind=t[t.rfind('\n',0,n.g('id').a)+1:n.g('id').a]; ed.append((n.g('id').z,n.g('id').z,nl+ind+'is_triggered_only = yes'))
        if i in AMANTE:
            tr=n.g('trigger'); f0=tr.v[0]; ed.append((f0.a,f0.a,'has_lover = yes'+nl+t[t.rfind('\n',0,f0.a)+1:f0.a]))
        J[i]=dict(grupo=g,arquivo=os.path.basename(p),T=T,M=M,p=q,peso=e,nada=z,f=[f for _,f in fs],k=ks)
    for p,ed in por.items():
        t=X.le(p); out=[]; pos=0
        for a,z,s in sorted(ed): assert a>=pos,(p,a); out+=[t[pos:a],s]; pos=z
        X.grava(p,''.join(out)+t[pos:])
    json.dump(J,open(DADOS,'w'),indent=1); s=['# Eventos que antes o jogo testava em cada pessoa a cada 20 ou 50 dias. Ver auditoria/ESPACADOS.md.','# Cada lista sorteia sozinha: o peso do evento contra o peso de nada acontecer.']
    for T in (A,B,C):
        E=[(i,d) for i,d in J.items() if d['T']==T]
        if E:
            s+=['',NOME[T]+' = {','\trandom_events = {']
            for i,d in E: s+=['\t\tae_'+i.replace('.','_')+' = {','\t\t\t%d = %s'%(d['peso'],i),'\t\t\t%d = 0'%d['nada'],'\t\t}']
            s+=['\t}','}']
    X.grava(SAIDA,'\r\n'.join(s)+'\r\n'); print(g,len(G[g]),'movidos; total',len(J))
def erro(d,n=4000,media=False):
    """maior diferenca, em pontos, entre a chance certa e a do pulso, com 0 a 4 modificadores ao acaso"""
    random.seed(1); w=0; som=0; r=d['peso']/(d['peso']+d['nada'])
    for _ in range(n):
        I=random.sample(range(len(d['f'])),min(len(d['f']),random.randint(0,3))); M=d['M']; k=1
        for i in I: M*=d['f'][i]; k*=d['k'][i]
        c=1-2**(-d['T']/M); a=d['peso']*k/(d['peso']*k+d['nada']); w=max(w,abs(a-c)); som+=abs(a-c)
    return som/n if media else w
if __name__=='__main__':
    if sys.argv[1]!='tabela': aplica(sys.argv[1])
    else:
        J=json.load(open(DADOS))
        for i,d in sorted(J.items(),key=lambda x:-erro(x[1])): print(i,d['T'],d['M'],round(100*d['p'],2),'erro max',round(100*erro(d),1),'medio',round(100*erro(d,media=True),2))

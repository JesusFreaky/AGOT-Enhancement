"""Organiza o comeco em fases (auditoria/INICIO.md, secao 7) e junta varreduras do mundo.

fases | junta     aplica (uma vez cada, nesta ordem)
confere <ref>     prova que cada bloco juntado mantem condicao e efeito, e conta as varreduras antes e depois
"""
import sys,re,os,subprocess
import edita as X
from dia0_mp import bloco,um
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); EV='mod/AGOT Enhancement/events/roberts_rebellion_events.txt'; N='\r\n'
def tira(t,marca,cab):
    x,y=bloco(t,marca,cab); m=t.rfind(N,0,x-2)+2; assert t[m:x].strip().startswith(marca),t[m:x]; y=t.index('\n',y)+1
    return t[:m]+t[y:],t[x:y]
def ev(t,i):
    p=re.search(r'(?m)^\tid = roberts_rebellion\.%s\b'%i,t).start(); a=t.rfind('character_event',0,p); return a,p+re.search(r'(?m)^\}',t[p:]).end()
def fases(t):
    A,Z=ev(t,'1'); a=t[A:Z]; b0,b1=ev(t,'160'); velho=t[b0:b1]
    # meistre e sacerdote: um codigo so, no .161
    x,y=bloco(a,'#random_playable_ruler = {','any_playable_ruler = {'); cp=a[x:y].replace('limit = { multiplayer = no','limit = {',1)
    a=a[:x]+N.join(['\t\t#Maester and priest of each player: day 0 in single player, day 1 in multiplayer','\t\tif = {','\t\t\tlimit = { multiplayer = no }','\t\t\tcharacter_event = { id = roberts_rebellion.161 }','\t\t}','\t\telse = { character_event = { id = roberts_rebellion.161 days = 1 } }'])+a[y:]
    for m,c in(('#AI job action control','any_playable_ruler = {'),('#Fear calculation','any_playable_ruler = {'),('#Cadet opinion','any_playable_ruler = {'),('#Royal Proclamations','any_independent_ruler = {'),('#Nomadic marriage setup','any_independent_ruler = {'),('#Syncretic Faith','any_playable_ruler = {')): a,_=tira(a,m,c)
    a=um(r'\t\t#Populate Alchemists Guild\r\n\t\tcharacter_event = \{ id = wildfire\.40 \}\r\n','',a)
    a=um(r'\t\tif = \{ #multiplayer: whatever depends on who is a player waits one day\r\n.*\r\n(\t\t)\tcharacter_event = \{ id = roberts_rebellion\.160 days = 1 \}\r\n\t\t\}',r'\1character_event = { id = roberts_rebellion.160 days = 1 } #Whatever depends on who is a player',a)
    # .160: IA e jogador, no dia 1, nos dois modos, numa varredura so
    s=velho[bloco(velho,'#Syncretic Faith','any_playable_ruler = {')[0]:bloco(velho,'#Syncretic Faith','any_playable_ruler = {')[1]]; q0=s.index('OR = {'); q1=bloco('\n'+s[s.rfind('\n',0,q0)+1:],'OR','OR = {'); cond=('\n'+s[s.rfind('\n',0,q0)+1:])[q1[0]:q1[1]]; cond=re.sub(r'(?m)^','\t\t',cond)
    pega=lambda m,c:velho[slice(*bloco(velho,m,c))]
    tit=velho[velho.index('\t\t#Titles that .1 gives'):velho.index('\t\t#Active regions, again')]; tit=tit.replace('limit = { ai = no }','limit = { multiplayer = yes ai = no }',1).replace('on day 0','on day 0, for those hired on day 1')
    L=['#Day 1: the parts of the setup that depend on who is a player or AI, and what nobody reads on day 0','character_event = {','\tid = roberts_rebellion.160','','\tis_triggered_only = yes','\thide_window = yes','','\timmediate = {',
     '\t\t#Active regions, again','\t\tif = {','\t\t\tlimit = { multiplayer = yes }','\t\t\tany_player = {','\t\t\t\tcharacter_event = { id = maintenance.59 }','\t\t\t}','\t\t}',
     '\t\tany_playable_ruler = {','\t\t\tcharacter_event = { id = faction_event_new.90 } #Fear calculation','\t\t\tif = { #Cadet opinion','\t\t\t\tlimit = {','\t\t\t\t\tOR = {','\t\t\t\t\t\thas_dynasty_flag = has_cadet_house','\t\t\t\t\t\thas_dynasty_flag = is_cadet_house','\t\t\t\t\t}','\t\t\t\t}','\t\t\t\tcharacter_event = { id = cadet.10 }','\t\t\t}',
     '\t\t\tif = {','\t\t\t\tlimit = { ai = yes }','\t\t\t\tif = { #AI job action control','\t\t\t\t\tlimit = { demesne_size = 1 }','\t\t\t\t\tcharacter_event = { id = maintenance.49 }','\t\t\t\t}','\t\t\t\tif = { #Syncretic Faith','\t\t\t\t\tlimit = {',cond.rstrip(),'\t\t\t\t\t}','\t\t\t\t\tcharacter_event = { id = religious.65 }','\t\t\t\t}','\t\t\t}','\t\t}',
     '\t\t#Royal Proclamations',pega('#Royal Proclamations','any_independent_ruler = {'),'\t\t#Nomadic marriage setup',pega('#Nomadic marriage setup','any_independent_ruler = {'),
     '\t\t#Populate Alchemists Guild','\t\tcharacter_event = { id = wildfire.40 }','\t}','}',
     '#Maester and priest of each player who has none','character_event = {','\tid = roberts_rebellion.161','','\tis_triggered_only = yes','\thide_window = yes','','\timmediate = {',cp,tit.rstrip(),'\t}','}']
    c=velho; i=t.rfind('#Multiplayer only, day 1',0,b0); assert not t[i:b0].count('\n')>1
    return t[:A]+a+t[Z:i]+N.join(L)+t[b1:]
ind=lambda s,k=1:re.sub(r'(?m)^(?=[^\r\n])','\t'*k,s)
def lacos(s):
    """os any_character de um trecho, cada um com margem de dois tabs"""
    r=[]; k=0
    while (m:=re.compile(r'(?m)^(\t+)any_character = \{').search(s,k)):
        x,y=bloco(s[m.start():],'any_character','any_character = {'); b=s[m.start():][:y]; r.append(re.sub(r'(?m)^\t{%d}'%(len(m[1])-2),'',b)); k=m.start()+y
    return r
def se(b,k=1):
    """o laco vira um if dentro do laco novo, com a mesma condicao e o mesmo efeito"""
    assert b.startswith('\t\tany_character = {'); return ind(re.sub(r'any_character = \{','if = {',b,count=1),k)
def junta(t):
    A,Z=ev(t,'1'); a=t[A:Z]
    def troca(ini,fim,n,novo):
        nonlocal a
        x=a.index(ini); y=a.index(fim,x); L=lacos(a[x:y]); assert len(L)==n,(ini,len(L)); a=a[:x]+N.join(novo(L))+N+a[y:]
    ou=lambda c,xs:['\t\t#'+c,'\t\tany_character = {','\t\t\tlimit = {','\t\t\t\tOR = {']+['\t\t\t\t\t'+x for x in xs]+['\t\t\t\t}','\t\t\t}']
    troca('\t\t#Add ser title to all knights','\t\t#Distribute fighting/knight traits',4,lambda L:ou('Titles of knights, maesters, septons and septas, one pass',['trait = '+x for x in('knight','maester','septon','septa')])+[se(b) for b in L]+['\t\t}'])
    troca('\t\t#Childhood trait removal',"\t\t# Fix Valyrian priests",4,lambda L:ou('Children and decay timers, one pass',['is_adult = no','check_variable = { which = "tyrant" value = 0.9 }','check_variable = { which = "dishonorable" value = 0.9 }'])
        +['\t\t\tif = { #Childhood traits and level of education, for Conclave','\t\t\t\tlimit = { is_adult = no has_dlc = "Zeus" }',se(L[0],2),se(L[3],2),'\t\t\t}','\t\t\t#Tyranny decays every 5 years, dishonor every 10',se(L[1]),se(L[2]),'\t\t}'])
    troca("\t\tif = { # Change AGOT disfigured into","\t\t# Add prosperity modifiers",2,lambda L:ou('Disfigured trait, and characters who somehow end up in court of unlanded/dead characters, one pass',['trait = disfigured_AGOT','AND = {','\tis_ruler = no','\tliege = { is_ruler = no }','}'])
        +['\t\t\tif = { # Change AGOT disfigured into Reaper\'s Due disfigured','\t\t\t\tlimit = { has_dlc = "Reapers" }',se(L[0],2),'\t\t\t}',se(L[1]),'\t\t}'])
    return t[:A]+a+t[Z:]
def no(n): return (n.k,n.v if not n.b() else tuple(no(y) for y in n.v))
def confere(ref):
    a=subprocess.run(['git','show',ref+':'+EV],cwd=R,capture_output=True).stdout.decode('latin-1'); b=X.le(os.path.join(R,EV))
    pega=lambda t,i:(lambda s:no(X.arv(s).v[0]))(t[slice(*ev(t,i))])
    def desce(n):
        yield n
        if isinstance(n[1],tuple):
            for y in n[1]: yield from desce(y)
    A=[pega(a,i) for i in('1','160')]; B=[pega(b,i) for i in('1','160','161')]; tb=set(desce(('x',tuple(B)))); F=lambda n:(n[0],n[1])
    # lacos any_character de primeiro nivel que sumiram: cada um tem de existir como if com a mesma condicao e o mesmo efeito
    la=[n for n in desce(A[0]) if n[0]=='any_character']; lb=[n for n in desce(B[0]) if n[0]=='any_character']; som=[n for n in la if n not in lb]
    print('lacos any_character juntados',len(som),'todos presentes como if',all(('if',n[1]) in tb for n in som)); novos=[n for n in lb if n not in la]
    for n in novos:
        alt=[y for y in n[1][0][1][0][1]]; ifs=[y for y in n[1][1:]]; ok=True
        alt=[y[1] if y[0]=='AND' else (y,) for y in alt]
        for y in ifs:
            l=[z for z in y[1] if z[0]=='limit'][0][1]
            if ('has_dlc','Reapers') in l or ('has_dlc','"Reapers"') in l: l=[z for w in y[1] if w[0]=='if' for z in w[1][0][1]]
            ok&=any(all(z in l for z in q) for q in alt)
        print('  laco novo: filtro com',len(alt),'alternativas; cada if contem uma delas:',ok)
    # o resto do .1: o que saiu e o que entrou
    da=[n for n in A[0][1]]; op=lambda E:next(n for n in E[1] if n[0]=='option')[1]; s=[n for n in op(A[0]) if n not in op(B[0])]; e=[n for n in op(B[0]) if n not in op(A[0])]
    print('blocos de .1 que sairam',len(s),'e entraram',len(e)); ordem=[n for n in op(A[0]) if n in op(B[0])]==[n for n in op(B[0]) if n in op(A[0])]; print('ordem dos que ficaram igual:',ordem)
    ids=lambda n:{(z[1]) for y in desce(n) if y[0]=='character_event' for z in y[1] if z[0]=='id'}; I=set().union(*map(ids,A)); J=set().union(*map(ids,B)); print('eventos chamados que sumiram',sorted(I-J),'novos',sorted(J-I))
    def topo(n,d=0):
        if n[0] in('any_character','any_playable_ruler','any_independent_ruler'): yield n[0]; return
        if isinstance(n[1],tuple):
            for y in n[1]: yield from topo(y)
    from collections import Counter
    for nome,E in(('antes .1',A[:1]),('antes .160',A[1:]),('depois .1',B[:1]),('depois .160',B[1:2]),('depois .161',B[2:])): print(nome,dict(Counter(x for n in E for x in topo(n))))
if __name__=='__main__':
    p=os.path.join(R,EV); o=sys.argv[1]
    if o in('fases','junta'): X.grava(p,globals()[o](X.le(p)))
    else: confere(sys.argv[2])

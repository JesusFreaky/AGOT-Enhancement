"""Dia 0 em multiplayer. Em single player nada muda.

jogador          em multiplayer, nada no dia 0 depende de quem e jogador (uma vez so)
regra            regra de jogo initial_families: completas, reduzidas ou desligadas (uma vez so)
confere <ref>    com multiplayer = no, o evento tem de ser logicamente igual ao de antes
"""
import sys,re,os,subprocess
import edita as X
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); EV='mod/AGOT Enhancement/events/roberts_rebellion_events.txt'
REG=lambda v:'has_game_rule = { name = initial_families value = %s }'%v
RED='OR = { multiplayer = no '+REG('full')+' }'
DES='NAND = { multiplayer = yes '+REG('off')+' }'
SO='OR = { multiplayer = no '+REG('full')+' AND = { '+REG('reduced')+' NOT = { any_dynasty_member = { is_alive = yes NOT = { character = PREV } } } } } #reduced: only rulers alone in their house; off: nobody'
def um(pai,novo,s,n=1):
    s,k=re.subn(pai,novo,s); assert k==n,(pai,k); return s
def bloco(t,marca,cab):
    """o primeiro bloco cab depois da marca: devolve inicio da linha e fim"""
    a=t.index(cab,t.index(marca)); a0=t.rfind('\n',0,a)+1; assert not t[a0:a].strip(); q=0; k=a; com=False
    while 1:
        c=t[k]; com=c!='\n' and (com or c=='#')
        if not com:
            q+=(c=='{')-(c=='}')
            if c=='}' and q==0: return a0,k+1
        k+=1
def jogador(t):
    """tudo que o dia 0 decide por ser jogador ou nao; em multiplayer passa ao dia 1, no evento novo .160"""
    i=t.index('#Auto Generate missing wives/mothers'); a,z=t[:i],t[i:]
    p=a.index('#spread random seed'); q=a.index("#move all dynasty members to baron's court"); s=a[p:q]
    s=um(r'(?m)^(\s*)ai = no\b',r'\1AND = { ai = no multiplayer = no }',s); s=um(r'(?m)^(\s*)ai = yes\b',r'\1OR = { ai = yes multiplayer = yes }',s,3); a=a[:p]+s+a[q:]
    copia=[]
    for marca,cab in(('#random_playable_ruler = {','any_playable_ruler = {'),('#AI job action control','any_playable_ruler = {'),('#Royal Proclamations','any_independent_ruler = {'),('#Nomadic marriage setup','any_independent_ruler = {'),('#Syncretic Faith','any_playable_ruler = {')):
        x,y=bloco(a,marca,cab); b=a[x:y]; assert re.match(r'\s*any_\w+ = \{\s+limit = \{[^{}]*?ai = (yes|no)',b),marca
        c=b.replace(' days = 1 }',' }').replace('days = 2 random = 2','days = 1 random = 2'); copia.append('\t\t'+marca.replace('random_playable_ruler = {','Maester and priest of each player')+'\r\n'+c)
        a=a[:x]+re.sub(r'limit = \{','limit = { multiplayer = no',b,count=1)+a[y:]
    z=um(r'(?m)^(\s*)ai = yes(\s+\}\s+any_child_even_if_dead)',r'\1ai = yes multiplayer = no\2',z)
    p=re.search(r'(?m)^\tid = roberts_rebellion\.151\s*$',z).start(); e=re.search(r'(?m)^\}',z[p:]).start()+p
    z=z[:p]+um(r'rules_in_active_region_trigger = no',r'rules_in_active_region_trigger = no multiplayer = no',z[p:e],4)+z[e:]
    d='character_event = { id = roberts_rebellion.2 days = 1 }'; assert z.count(d)==1
    z=z.replace(d,'if = { #multiplayer: whatever depends on who is a player waits one day\r\n\t\t\tlimit = { multiplayer = yes }\r\n\t\t\tcharacter_event = { id = roberts_rebellion.160 days = 1 }\r\n\t\t}\r\n\t\t'+d)
    tit=['\t\t#Titles that .1 gives to the clergy on day 0','\t\tany_playable_ruler = {','\t\t\tlimit = { ai = no }','\t\t\tany_courtier = {','\t\t\t\tlimit = { trait = septon }','\t\t\t\tset_special_character_title = title_septon','\t\t\t\tset_character_flag = no_court_invites','\t\t\t}',
         '\t\t\tany_courtier = {','\t\t\t\tlimit = { trait = septa }','\t\t\t\tset_special_character_title = title_septa','\t\t\t\tset_character_flag = no_court_invites','\t\t\t}',
         '\t\t\tany_courtier = {','\t\t\t\tlimit = { trait = maester }','\t\t\t\tset_character_flag = no_court_invites','\t\t\t}','\t\t}',
         '\t\t#Active regions, again','\t\tany_player = {','\t\t\tcharacter_event = { id = maintenance.59 }','\t\t}']
    ev=['#Multiplayer only, day 1: the parts of .1 that depend on who is a player','character_event = {','\tid = roberts_rebellion.160','','\tis_triggered_only = yes','\thide_window = yes','','\ttrigger = { multiplayer = yes }','','\timmediate = {']+[copia[0]]+tit+copia[1:]+['\t}','}','']
    m=z.index('#Auto generate wife'); return a+z[:m]+'\r\n'.join(ev)+z[m:]
def regra(t):
    """regra de jogo initial_families, so em multiplayer; parte do evento ja tratado por jogador (tag teste-4 inicial: 7d573ff)"""
    i=t.index('#Auto Generate missing wives/mothers'); j=t.index('#Auto Generate additional children/siblings'); k=t.index('#make sure patricians have at least one trade post'); b,c=t[i:j],t[j:k]
    b=um(r'(any_playable_ruler = \{\s+limit = \{)',lambda m:m[1]+' '+DES,b)
    b=um(r'(any_playable_ruler = \{ #also check westerosi courtiers and landed knights\s+limit = \{)',lambda m:m[1]+' '+RED,b)
    c=um(r'(any_playable_ruler = \{\s+limit = \{)',lambda m:m[1]+' '+SO,c); c=um(r'(if = \{\s+limit = \{)(\s+capital_scope = \{ region = world_westeros \})',lambda m:m[1]+' '+RED+m[2],c)
    return t[:i]+b+c+t[k:]
def arv(t):
    def f(n): return (n.k,n.v if not n.b() else tuple(f(y) for y in n.v))
    return [f(n) for n in X.arv(t).v]
def simp(n,mp):
    """resolve multiplayer; devolve True, False ou o no"""
    k,v=n
    if k=='multiplayer': return (v=='yes')==mp
    if not isinstance(v,tuple): return n
    f=[simp(y,mp) for y in v]
    if k=='NAND':
        if False in f: return True
        f=[y for y in f if y is not True]; return (k,tuple(f)) if f else False
    if k in('if','else_if') and any(y[0]=='limit' and y[1]==('NUNCA',) for y in f if isinstance(y,tuple)): return True
    if k in('OR',):
        if True in f: return True
        f=[y for y in f if y is not False]
        return False if not f else f[0] if len(f)==1 and len(v)>1 else (k,tuple(f))
    if k in('AND','limit','modifier','trigger'):
        if False in f: return False if k=='AND' else (k,('NUNCA',))
        f=[y for y in f if y is not True]
        return True if not f and v and k=='AND' else f[0] if k=='AND' and len(f)==1 and len(v)>1 else (k,tuple(f))
    return (k,tuple(y for y in f if y is not True))
def confere(ref):
    a=subprocess.run(['git','show',ref+':'+EV],cwd=R,capture_output=True).stdout.decode('latin-1'); b=X.le(os.path.join(R,EV))
    A,B=arv(a),arv(b); novo=lambda n:isinstance(n[1],tuple) and ('id','roberts_rebellion.160') in n[1]; assert sum(map(novo,B))==1
    s=[simp(n,False) for n in B if not novo(n)]; print('single player igual ao de antes:',s==[simp(n,False) for n in A if not novo(n)])
    print('condicoes novas:',len(re.findall(r'\bmultiplayer = ',re.sub('#.*','',b)))); m=repr([simp(n,True) for n in B]); print('blocos desligados com multiplayer:',m.count("'NUNCA'"))
if __name__=='__main__':
    p=os.path.join(R,EV)
    if sys.argv[1] in('jogador','regra'): X.grava(p,globals()[sys.argv[1]](X.le(p)))
    else: confere(sys.argv[2])

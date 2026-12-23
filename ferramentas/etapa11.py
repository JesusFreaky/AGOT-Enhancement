"""As sete melhorias de jogabilidade aprovadas por Arthur em 22/12/2026. Uso: etapa11.py NOME [ver]"""
import os,sys,re,glob,ck2lib as L,edita as X
from etapa10 import P,ev,lin,nl
def dec(t,k): return next(n for n in X.arv(t).anda() if n.k==k and n.b())
def bloco(t,n,s):
    """texto com tabs relativos, encaixado na linha do no n"""
    return (nl(t)+lin(t,n)).join(s.strip('\n').split('\n'))
def texto(arq,chave,**col):
    p=P('localisation/'+arq); t=X.le(p); m=re.search(r'(?m)^'+re.escape(chave)+r';[^\r\n]*',t); c=m.group().split(';')
    for k,v in col.items(): c[{'en':1,'fr':2,'es':5}[k]]=v.encode('cp1252').decode('latin-1')
    X.grava(p,t[:m.start()]+';'.join(c)+t[m.end():])
def espada():
    f=P('events/wildfire_events.txt'); t=X.le(f); o=next(o for o in ev(t,'wildfire.130').v if o.k=='option' and o.g('name').v=='EVTOPTCwildfire.130')
    a=o.g('trigger').v[-1]; w=o.g('wealth'); assert w.v=='-50'; r=next(n for n in o.anda() if n.k=='random_list'); assert [n.k for n in r.v]==['10','60','20']
    ed=[(a.z,a.z,nl(t)+lin(t,a)+bloco(t,a,'wealth = 500\nOR = {\n\tNOT = { has_character_flag = tried_valyrian_transmutation }\n\thad_character_flag = { flag = tried_valyrian_transmutation days = 3650 }\n}')),
        (w.va,w.z,'-500'),(w.z,w.z,nl(t)+lin(t,w)+'hidden_tooltip = { set_character_flag = tried_valyrian_transmutation }'),(r.v[1].a,r.v[1].a+2,'70')]
    ed+=[(m.a,m.z,None) for m in r.v[0].v if m.k=='modifier']
    X.grava(f,X.aplica(t,ed))
    texto('00_wildfire.csv','transmutate_metals_desc',
        en='Use the recent discovery of transmutation to make valuable metals.\\n\\nAttempting §YValyrian steel§! costs §Y500§! gold whether it works or not, succeeds §Y10%§! of the time, can cause an accident, and can only be tried once every §Y10§! years. It is not offered to anyone who already owns a Valyrian steel weapon.',
        es='Use el reciente descubrimiento de la transmutación para hacer metales valiosos.\\n\\nIntentar crear §Yacero valyrio§! cuesta §Y500§! de oro, funcione o no, tiene éxito el §Y10%§! de las veces, puede causar un accidente y solo se puede intentar una vez cada §Y10§! años. No se ofrece a quien ya posee un arma de acero valyrio.')
def dragoes():
    R={'en':('\\n\\nWhat helps, from most to least:\\n','\\n\\nA failed attempt can kill you or your family.'),'fr':('\\n\\nCe qui aide, du plus au moins important :\\n','\\n\\nUn échec peut vous tuer, vous ou votre famille.'),'es':('\\n\\nLo que ayuda, de más a menos:\\n','\\n\\nUn fracaso puede matarte a ti o a tu familia.')}
    H={'en':'§Yx10§! dragons have returned to the world, or being chosen by R\'hllor\\n§Yx5§! a dragonpit, or following the old Valyrian faith\\n§Yx3.5§! a family that already rides dragons, the blood of the dragon, or dragonlore from the Citadel\\n§Yx3§! the book Blood and Fire, or being favored by R\'hllor\\n§Yx2 to x2.5§! Valyrian culture or looks, being a genius, and dragonlore from the Dragonpit, Summerhall, Dragonstone or the Smoking Sea\\n§Yx1.5§! other dragonlore and books on dragons',
       'fr':'§Yx10§! le retour des dragons dans le monde, ou être élu de R\'hllor\\n§Yx5§! une fosse aux dragons, ou la foi de l\'ancienne Valyria\\n§Yx3.5§! une famille qui chevauche déjà des dragons, le sang du dragon, ou le savoir de la Citadelle\\n§Yx3§! le livre Blood and Fire, ou la faveur de R\'hllor\\n§Yx2 à x2.5§! la culture ou l\'apparence valyrienne, être un génie, et le savoir de Fossedragon, Lestival, Peyredragon ou de la mer Fumeuse\\n§Yx1.5§! les autres savoirs et livres sur les dragons',
       'es':'§Yx10§! los dragones han vuelto al mundo, o ser elegido de R\'hllor\\n§Yx5§! un foso para dragones, o la antigua fe valyria\\n§Yx3.5§! una familia que ya monta dragones, la sangre del dragón, o el saber de la Ciudadela\\n§Yx3§! el libro Blood and Fire, o el favor de R\'hllor\\n§Yx2 a x2.5§! la cultura o el aspecto valyrio, ser un genio, y el saber de Pozo Dragón, Refugio Estival, Rocadragón o el mar Humeante\\n§Yx1.5§! otros saberes y libros sobre dragones'}
    D={'en':'§Yx10§! being chosen by R\'hllor\\n§Yx5 to x6§! a dragon that was tamed before or is locked in a dragonpit, a relative with a dragon beside you, Valyrian culture or looks, or the old Valyrian faith\\n§Yx3§! being a genius, being favored by R\'hllor, dragonlore from the Citadel, or the book Blood and Fire\\n§Yx2 to x2.5§! the blood of the dragon, being strong, brave or authoritative, and dragonlore from the Dragonpit or the Smoking Sea\\n§Yx1.5§! other dragonlore, books on dragons, or a dragonbone whip\\n\\nObedient, affectionate, sickly or maimed dragons are easier. Wroth, lunatic and large dragons are harder. A dragonhorn opens another way.',
       'fr':'§Yx10§! être élu de R\'hllor\\n§Yx5 à x6§! un dragon déjà dompté ou enfermé dans une fosse, un parent dragonnier à vos côtés, la culture ou l\'apparence valyrienne, ou la foi de l\'ancienne Valyria\\n§Yx3§! être un génie, la faveur de R\'hllor, le savoir de la Citadelle, ou le livre Blood and Fire\\n§Yx2 à x2.5§! le sang du dragon, être fort, brave ou autoritaire, et le savoir de Fossedragon ou de la mer Fumeuse\\n§Yx1.5§! les autres savoirs, les livres sur les dragons, ou un fouet en os de dragon\\n\\nLes dragons obéissants, affectueux, malades ou mutilés sont plus faciles. Les dragons coléreux, fous ou grands sont plus difficiles. Un cor à dragons ouvre une autre voie.',
       'es':'§Yx10§! ser elegido de R\'hllor\\n§Yx5 a x6§! un dragón ya domado o encerrado en un foso, un pariente con dragón a tu lado, la cultura o el aspecto valyrio, o la antigua fe valyria\\n§Yx3§! ser un genio, el favor de R\'hllor, el saber de la Ciudadela, o el libro Blood and Fire\\n§Yx2 a x2.5§! la sangre del dragón, ser fuerte, valiente o autoritario, y el saber de Pozo Dragón o el mar Humeante\\n§Yx1.5§! otros saberes, libros sobre dragones, o un látigo de hueso de dragón\\n\\nLos dragones obedientes, cariñosos, enfermos o mutilados son más fáciles. Los iracundos, lunáticos o grandes son más difíciles. Un cuerno de dragón abre otro camino.'}
    B={'en':('Attempt to hatch a dragon.','Attempt to tame your wild beast.'),'fr':('Tentative de faire éclore un dragon.',"Tentative d'apprivoiser votre bête sauvage."),'es':('Intentar eclosionar un huevo de dragón.','Intentar domar a tu dragón salvaje.')}
    texto('00_dragons.csv','hatch_dragon_dec_desc',**{k:B[k][0]+R[k][0]+H[k]+R[k][1] for k in B}); texto('00_dragons.csv','tame_dragon_dec_desc',**{k:B[k][1]+R[k][0]+D[k] for k in B})
def cadete():
    f=P('decisions/targetted_decisions.txt'); t=X.le(f); c=[n for n in X.arv(t).anda() if n.k=='prestige' and n.v=='-250']; assert len(c)==1; d=c[0].p.p.p
    q=next(n for n in d.g('allow').v if n.k=='from' and len(n.v)==1); X.grava(f,t[:q.v[0].z]+' prestige = 250'+t[q.v[0].z:]); print(d.k)
def peles():
    f=P('events/skinchanger_chain.txt'); t=X.le(f); ed=[]; ids=[6,7,8,9,10,11,12,13,14,37,38]
    for i in ids:
        m=ev(t,'skinchanger.%d'%i).g('mean_time_to_happen'); u=m.g('months'); ed+=[(m.a,m.a+len(m.k),'is_triggered_only = yes'+nl(t)+'\tweight_multiplier'),(u.a,u.z,'days = 1')]
        for x in m.v:
            if x.k=='modifier': y=x.g('factor'); ed.append((y.va,y.z,'%g'%round(1/float(y.v),2)))
    pesos={i:60 if ev(t,'skinchanger.%d'%i).g('mean_time_to_happen').g('months').v=='100' else 100 for i in ids}
    X.grava(f,X.aplica(t,ed)); g=P('common/on_actions/01_agot_enhancement_pulses.txt'); t=X.le(g); r=X.arv(t).g('on_yearly_pulse').g('random_events'); n=nl(t)
    s=n.join(['\t\t# um sorteio so para os 11 animais: 420 e a soma dos 5 que servem em qualquer lugar, o que da cerca de 50% ao ano','\t\tae_skinchanger_animal = {']+['\t\t\t%d = skinchanger.%d'%(pesos[i],i) for i in ids]+['\t\t\t420 = 0','\t\t}'])
    a=r.v[-1].z; X.grava(g,t[:a]+n+s+t[a:]); print(pesos)
def reforja():
    f=P('decisions/valyrian_steel_decisions.txt'); t=X.le(f); d=dec(t,'reforge_valyrian_steel'); p=d.g('potential'); a,o=d.g('ai'),d.g('ai_target_filter'); q=p.g('ai'); O=p.g('OR'); A=d.g('allow'); w=A.v[0]; e=d.g('effect')
    s='OR = {\n\tNOT = { has_character_flag = reforge_valyrian_steel }\n\tAND = {\n\t\tai = no\n\t\thad_character_flag = { flag = reforge_valyrian_steel days = 365 }\n\t}\n\tAND = {\n\t\tis_ruler = yes\n\t\thad_character_flag = { flag = reforge_valyrian_steel days = 3650 }\n\t}\n}'
    X.grava(f,X.aplica(t,[(a.a,a.z,'ai_check_interval = 12'),(o.va,o.z,'self'),(q.a,q.z,'OR = { ai = no is_ruler = yes }'),(O.a,O.z,bloco(t,O,s)),(w.z,w.z,nl(t)+lin(t,w)+bloco(t,w,'conditional_tooltip = {\n\ttrigger = { ai = yes }\n\tFROM = { wealth = 200 }\n}')),(e.z,e.z,nl(t)+lin(t,e)+'ai_will_do = { factor = 1 }')]))
    f=P('events/valyrian_steel_events.txt'); t=X.le(f); ed=[]
    for o in ev(t,'250285').v:
        if o.k=='option' and o.g('name').v in('EVTOPTB250285','EVTOPTC250285'): n=o.g('name'); ed.append((n.z,n.z,nl(t)+lin(t,n)+'ai_chance = { factor = 0 }'))
    assert len(ed)==2; X.grava(f,X.aplica(t,ed))
def feira():
    f=P('common/event_modifiers/01_event_modifiers.txt'); t=X.le(f); q=[n for n in X.arv(t).v if n.k=='holding_summer_fair']; assert len(q)==1; X.grava(f,X.aplica(t,[(q[0].a,q[0].z,None)]))
MORTO={'warrior_lodge_bon','flag_hunting_eagle_bon','flag_painted_by_bon'}
COND={'trigger','limit','potential','allow','AND','modifier','hidden_tooltip','hidden_trigger','custom_tooltip','conditional_tooltip'}
def falso(n,ap,rel):
    """n nunca e verdade: devolve o que apagar, subindo enquanto a falsidade se propaga"""
    while True:
        p=n.p; k=p.k
        if k=='OR' or k in('NOT','NOR','NAND'):
            ap.add(n); r=[x for x in p.v if x not in ap]
            if r and k!='NAND': return
            if k=='OR': n=p; continue
            n=p   # NOT de falso = verdade: some a condicao
            while True:
                ap.add(n); q=n.p
                if [x for x in q.v if x not in ap]: return
                if q.k in('trigger','AND','hidden_tooltip'): n=q; continue
                rel.append(('VAZIO',q.k,q.l)); return
        if k=='limit':
            c=p.p; i=c.p.v.index(c); s=c.p.v[i+1] if i+1<len(c.p.v) else None
            if c.k=='if' and s is not None and s.k in('else_if','else'): rel.append(('SENAO',c.k,c.l))
            ap.add(c); return
        if k=='trigger' or k=='potential' or k=='modifier': ap.add(p.p if k!='modifier' else p); rel.append((k,p.p.k,p.p.l,p.p.g('id').v if p.p.g('id') is not None else '')); return
        if k in COND or k in('FROM','ROOT','liege','PREV') or (k or '').startswith(('any_','event_target:','random_')): n=p; continue
        rel.append(('??',k,p.l,n.k,n.v)); return
def loja():
    ver=len(sys.argv)>2; D=['common','decisions','events','localisation/customizable_localisation','interface']
    for d in D:
        for r,_,fs in os.walk(P(d)):
            for f in sorted(fs):
                p=os.path.join(r,f)
                if not f.endswith(('.txt','.gfx')): continue
                t=X.le(p)
                if not any(m in t for m in MORTO): continue
                a=X.arv(t); ap=set(); rel=[]
                for n in list(a.anda()):
                    s=n.v if isinstance(n.v,str) else ''
                    if n.k in('GetBonWarriorSocietyName',): pass
                    if d=='interface':
                        if n.k in('spriteType','portraitType') and n.g('name') is not None and '_warrior_lodge_bon' in n.g('name').v: ap.add(n)
                    elif n.k=='warrior_lodge_bon' and n.b():
                        if n.p.p is None or n.p.k=='trigger_switch': ap.add(n)
                        else: falso(n,ap,rel) if n.p.k!='NOT' else falso(n.p,ap,rel)
                    elif s in MORTO:
                        if n.k in('set_character_flag','clr_character_flag','join_society'):
                            if not any(q in ap for q in n.pais()): ap.add(n); rel.append(('efeito',n.k,n.l))
                        elif n.k in('society_member_of','is_society','has_character_flag','can_join_society'): falso(n,ap,rel)
                        else: rel.append(('??',n.k,n.l))
                    elif n.k=='defined_text' and n.g('name').v.startswith('GetBonWarriorSociety'): ap.add(n)
                print('##',os.path.relpath(p,L.MOD),len(ap)); 
                for x in rel:
                    if not ver or x[0]!='efeito': print('   ',x)
                if not ver: X.grava(p,X.aplica(t,[(n.a,n.z,None) for n in ap]))
if __name__=='__main__': globals()[sys.argv[1]]()

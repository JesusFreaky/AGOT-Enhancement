"""Etapa 6, segunda parte: erros certos achados na triagem do Validator. Uso: python etapa7b.py [--grava]"""
import os,sys,re,collections
import ck2lib as L, alvo
alvo.le=lambda: dict(provincias=[],titulos=[],regioes=[],personagens=[])
import edita as X, cortar as C, etapa1 as E, etapa7 as S
TX=E.TX; n=S.n
def acha(nome): r=[k for k in TX if k.endswith('/'+nome)]; assert len(r)==1,(nome,r); return r[0]
def t(nome,a,b,q=1,oque='corrigido'):
    f=acha(nome); a=a.replace('\n',S.nl(f)); b=b.replace('\n',S.nl(f)); c=TX[f].count(a); assert c==q,(nome,a,c); TX[f]=TX[f].replace(a,b); n[oque]+=q
def linhas(nome,rx,q):
    """tira linhas inteiras de uma so condicao"""
    f=acha(nome); TX[f],c=re.subn(r'(?m)^[ \t]*'+rx+r'[ \t]*(?:#[^\r\n]*)?\r?\n','',TX[f]); assert c==q,(nome,rx,c); n['condicao morta retirada']+=c
def main():
    E.carrega()
    R='roberts_rebellion_events.txt'; t(R,'limit = { c_whiteharbor = { dynasty = 80 } }','limit = { c_whiteharbor = { holder_scope = { dynasty = 80 } } }')
    f=acha('tournament_events.txt'); ed=[]
    for x in X.arv(TX[f]).anda():
        if x.k=='limit' and x.b() and len(x.v)==2 and x.v[0].k=='limit' and x.v[1].k=='character_event':
            a,b=x.v; s=TX[f]; ed.append((x.a,x.z,s[a.a:a.z]+S.nl(f)+'\t'*6+s[b.a:b.z]))
    assert len(ed)==2; TX[f]=X.aplica(TX[f],ed); n['corrigido']+=2
    t('tournament_events.txt','\t\t\t\t\t\tcharacter_event = { id = 72003 days = 4 } #Food prep\t\n\t\t\t\t\t\tcharacter_event = { id = feast.1 } #Random Events\n','\t\t\t\t\t\tROOT = { character_event = { id = 72003 days = 4 } } #Food prep\n\t\t\t\t\t\tROOT = { character_event = { id = feast.1 } } #Random Events\n')
    F='feast_for_crows_events.txt'; f=acha(F); TX[f],c=re.subn(r'set_character_flag = special_archmaester_courtier\s+PREV = \{ reverse_opinion',r'PREV = { set_character_flag = special_archmaester_courtier reverse_opinion',TX[f]); assert c==1; n['corrigido']+=1
    linhas('imprisoned_events.txt',r'NOT = \{ tiered_piety_negative_effect = yes0 \}',2)
    t('job_steward.txt','location = { add_character_modifier = { name = master_builder','location = { add_province_modifier = { name = master_builder')
    t('lovers_events.txt','has_fair_trait_trigger = yes\n\t\t\t\t\thistorical = yes','trait = fair\n\t\t\t\t\thistorical = yes')
    t('wol_scholarship_events.txt','26052 = { #Corlys Velaryon','c_26052 = { #Corlys Velaryon')
    f=acha('pet_events.txt'); TX[f],c=re.subn(r'(10 = \{\s*trigger = \{\s*)factor = 0\s*(NOR = \{)',r'\1\2',TX[f]); print('pet',c); n['corrigido']+=c
    f=acha('trial_by_court_events.txt'); TX[f],c=re.subn(r'(factor = 5\s+trait = craven\s+)holder_scope( = \{\s+OR = \{\s+has_character_modifier = feared_1)',r'\1host\2',TX[f]); assert c==1,c; n['corrigido']+=1
    t('HF_sway_events.txt','FROM = { location = { character = ROOT } }','FROM = { location = { owner = { character = ROOT } } }',6)
    for x,y in(('character_Event','character_event'),('CHARACTER = PREV','character = PREV'),('If = {','if = {'),('LIEGE = {','liege = {'),('holds_favor_on = LIEGE','holds_favor_on = liege')):
        for f in TX:
            if f.endswith('.txt') and f.startswith(('events/','decisions/')) and x in TX[f]: TX[f],c=re.subn(r'(?<![\w#])'+re.escape(x),y,TX[f]); n['maiuscula fora do padrao']+=c
    # regioes, leis, regras e religioes que nao existem no AGOT
    f=acha('HFP_eldership_events.txt'); TX[f]=re.sub(r'(?m)^[ \t]*capital_scope = \{ region = world_africa \}[ \t]*\r?\n','',TX[f]); n['condicao morta retirada']+=2
    linhas('HFP_health_events.txt',r'has_law = status_of_women_[34]',4); linhas('00_succession_voting.txt',r'has_religion_feature = religion_feature_zun',4)
    S.bloco('common/scripted_effects/00_scripted_effects.txt',lambda x:x.k=='if' and x.g('limit') and any(y.v=='world_india' for y in x.g('limit').anda()),'ramo de regiao que nao existe')
    lo={'warrior_lodge_'+z for z in('baltic','slavic','west_african','zun','hellenic')}
    S.bloco('common/scripted_effects/00_scripted_effects.txt',lambda x:x.k in lo and x.b(),'ramo de sociedade que nao existe',5)
    f=acha('HF_bloodline_events.txt'); ed=[]
    for x in X.arv(TX[f]).anda():
        if x.k=='has_game_rule' and x.g('name') and x.g('name').v in('gender','supernatural_events'):
            q=x.p if x.p.k=='NOT' and len(x.p.v)==1 else x; ed.append((q.a,q.z,None))
    print('regras',len(ed)); TX[f]=X.aplica(TX[f],ed); n['condicao morta retirada']+=len(ed)
    f=acha('HF_coronation_events.txt'); TX[f],c=re.subn(r'show_portrait = coronation_',r'show_portrait = event_target:coronation_',TX[f]); n['corrigido']+=c
    f=acha('bankruptcy_events.txt'); TX[f],c=re.subn(r'is_in_society = event_target:bank_option_',r'society_member_of = event_target:bank_option_',TX[f]); print('banco',c); n['corrigido']+=c
    t('06_scripted_effects_legendary_bloodlines.txt','has_dlc = "Monks and Mystics"','has_dlc = "Mystics"')
    t('dynamic_coa_effects.txt','set_coa = c_hollard\n','set_coa = c_hollard_hall\n') if 'set_coa = c_hollard'+S.nl(acha('dynamic_coa_effects.txt')) in TX[acha('dynamic_coa_effects.txt')] else print('hollard?')
    t('health_events.txt','factor = 1..1','factor = 1.1'); t('mnm_hermetics_events.txt','same_realm = yes','same_realm = ROOT')
    for f in TX:
        if f.startswith(('events/','common/')) and 'event_target:event_target:' in TX[f]: n['corrigido']+=TX[f].count('event_target:event_target:'); TX[f]=TX[f].replace('event_target:event_target:','event_target:')
    b='common/bloodlines/00_bloodlines.txt'; y=next(x for x in X.arv(TX[b]).v if x.k=='yunkaii_bl'); s=TX[b][y.a:y.z]; TX[b]=TX[b][:y.a]+s.replace('yunkaii','astapori')+S.nl(b)+TX[b][y.a:]; n['linhagem de Astapor, que faltava']+=1
    f=acha('job_offmap.txt'); ed=[]
    for x in X.arv(TX[f]).anda():
        if not x.b() and x.v=='monastic_order_dominican': q=x.p; ed.append((q.a,q.z,None)); C.vazio(q,ed); assert q.k in('AND','modifier'),q.k
    TX[f]=X.aplica(TX[f],S.dedup(ed)); n['condicao morta retirada']+=len(ed)
    S.LOC.clear(); mud=[f for f in TX if TX[f]!=E.ORIG[f]]; print(dict(n)); print(len(mud),mud)
    if '--grava' in sys.argv:
        for f in mud: X.grava(os.path.join(L.MOD,f),TX[f])
if __name__=='__main__': main()

"""Etapa 3: correcao de erros. Uso: python etapa3.py [--grava] (sobre o commit da etapa 2)"""
import sys, re, collections
import edita as X, etapa1 as E, ck2lib as L, poda as Q
sys.stdout.reconfigure(encoding='utf-8')
E.carrega(); T=E.TX; sub=E.sub; rel=collections.OrderedDict()
def ok(f): return next(k for k in T if k.endswith(f))
def acha(f,val,k=None): return [x for x in X.arv(T[f]).anda() if not x.b() and x.v==val and (k is None or x.k==k)]
def sobe(x,k):
    while x.k!=k: x=x.p
    return x
def tira(f,ns,novo=None):
    assert ns,f; T[f]=X.aplica(T[f],[(n.a,n.z,novo) for n in ns])
def evento(f,i):
    return next(x for x in X.arv(T[f]).v if x.b() and x.g('id') and x.g('id').v==i)
ART='common/artifacts/00_artifacts.txt'
# 1. dragon.2399 repetido
f='events/dragon_events.txt'; ids=[x.g('id') for x in X.arv(T[f]).v if x.b() and x.g('id') and x.g('id').v=='dragon.2399']; assert len(ids)==2
assert not any('dragon.2397' in t for t in T.values())
T[f]=X.aplica(T[f],[(ids[0].va,ids[0].z,'dragon.2397')])
# 3. fuga da consorte
T[f]=re.sub(r'(?m)^([^#\n]*id = )slavery\.18([23])\b',r'\g<1>dragon.18\2',T[f]); assert not re.search(r'(?m)^[^#\n]*slavery\.18[23]',T[f])
# 4. ambition.600 nao existe
f='common/cb_types/AGOT_cb_types.txt'; ns=[x.p.p for x in acha(f,'ambition.600')]; assert len(ns)==3
al=[y for n in ns for y in n.p.v if y.k=='save_event_target_as' and y.v=='conquered_title']; assert len(al)==3
assert sum(t.count('conquered_title') for k,t in T.items() if k.endswith('.txt'))==sum(T[f].count('conquered_title') for _ in (1,)) , 'conquered_title usado fora'
tira(f,ns+al); T[f]=re.sub(r'(?m)^[ \t]*#Vassals expect reward[ \t]*\r?\n','',T[f])
# 6. bookmarks com personagem morto
f='common/bookmarks/00_bookmarks.txt'
sub(f,'id = 17001 }','id = 16001 }'); T[f]=re.sub(r'(id = 16001 \}\s*#) *Mors Martell',r'\1 Mara Martell',T[f])
assert len(re.findall(r'id = 16001 #Dorne',T[f]))==1; T[f]=T[f].replace('id = 16001 #Dorne','id = 14001 #Dorne'); sub(f,'id = 27296 #Alan tarly','id = 25296 #Alan Tarly')
# 7. opinioes
f='events/HF_warrior_lodges_hunting_events.txt'; x,=acha(f,'left_me_to_die','modifier'); T[f]=X.aplica(T[f],[(x.va,x.z,'opinion_left_me_to_die')])
f='common/opinion_modifiers/AGOT.txt'; nl='\r\n' if '\r\n' in T[f] else '\n'
T[f]=T[f].rstrip()+nl.join(['','','# AGOT Enhancement: usadas em eventos e nunca definidas','opinion_qolb_scandal = {','\topinion = -10','\tmonths = 12','}','opinion_squire_bribed = {','\topinion = 10','\tmonths = 3','}','opinion_refused_healing = {','\topinion = -10','\tmonths = 36','}',''])
# 8. expulso da Cidadela
f='common/event_modifiers/AGOT_modifiers.txt'; T[f]=T[f].rstrip()+nl.join(['','','# AGOT Enhancement: marca sem efeito, usada em maester.61 e nunca definida','expelled_from_citadel = {','\ticon = 21','}',''])
# 9. eventos ausentes
f='events/HFP_pregnancy_events.txt'; x,=acha(f,'HFP.20503'); tira(f,[sobe(x,'random_list').p]); T[f]=T[f]
f='common/scripted_effects/00_scripted_effects.txt'
tira(f,[x.p.p for i in ('MNM.1225','MNM.1226','MNM.1227') for x in acha(f,i)] if acha(f,'MNM.1225')[0].p.k!='clear_delayed_event' else [x.p for i in ('MNM.1225','MNM.1226','MNM.1227') for x in acha(f,i)])
defs=('scrying_omen_fulfilled_by_gaining_disease_effect','scrying_omen_fulfilled_by_removing_disease_effect')
for d in defs:
    n=X.arv(T[f]).g(d); real=[y for y in n.anda() if y.k=='id']; print(d,[y.v for y in real],'outros efeitos:',{y.k for y in n.anda() if y.k and y.k.startswith(('set_','clr_','add_','remove_'))}); tira(f,[n])
for k in list(T):
    if k.endswith('.txt'):
        r=[x for x in X.arv(T[k]).anda() if x.k in defs] if any(d in T[k] for d in defs) else []
        if r: print('chamada tirada',k,len(r)); tira(k,r)
print('MNM.122x restantes',re.findall(r'(?m)^[^#\n]*MNM\.122\d[^\n]*',T[f]))
# --- 80 do Validator
f='events/HF_warrior_lodge_powers_events.txt'; ed=[]
for x in X.arv(T[f]).anda():
    if x.k=='add_artifact' and re.match(r'(scepter|crown)_african',str(x.v)): ed+=[x]+[y for y in x.p.v if y.k=='new_artifact']
print('fetiches',len(ed)); tira(f,ed)
f='events/HF_warrior_lodge_flavor_events.txt'
for a in('axe','sword','mace'): x,=acha(f,a+'_tier_1_new'); T[f]=X.aplica(T[f],[(x.va,x.z,a+'_tier_1')]); assert re.search(r'(?m)^%s_tier_1 *='%a,T[ART])
f='events/HF_bloodline_events.txt'; x,=acha(f,'crown_winged_helmet'); tira(f,[x.p])
f='common/scripted_effects/00_scripted_effects.txt'
al=['crown_hre','crown_byzantine','crown_pahlavi','crown_fylkir','crown_tengri_fylkir','crown_slavic_fylkir','crown_romuva_fylkir','crown_finnish_fylkir','crown_west_african_fylkir','crown_zun_fylkir','scepter_bon_fylkir','crown_aztec_fylkir','scepter_hellenic_fylkir']
ns=[x for a in al for x in acha(f,a,'artifact_type')]; assert len(ns)==13,len(ns); n=ns[0].p; print('NOR da coroa:',[(y.k,y.v) for y in n.v if y not in ns][:5],len(n.v)); tira(f,ns if len(n.v)>13 else [n])
f='events/HF_coronation_events.txt'; assert not any(re.search(r'(?m)^[^#\n]*religion_group *= *christian\b',T[k]) and k.startswith('common/religions') for k in T)
tira(f,[evento(f,'HF.20399')]); tira('common/on_actions/00_on_actions.txt',acha('common/on_actions/00_on_actions.txt','HF.20399'))
x,=[y for y in acha(f,'HF.20215') if y.p.k=='letter_event' and y.p.p.k=='FROM']; r=x
while r.p.k!='random_list': r=r.p
print('pedido de guerra tirado, peso',r.k); tira(f,[r]); tira(f,[evento(f,'HF.20215')])
x,=[y for y in acha(f,'depose_antipope') if y.k=='casus_belli']; tira(f,[sobe(x,'if')]); tira(f,[evento(f,'HF.20418')])
f='common/council_voting/10_special_cases.txt'; x=acha(f,'viking_invasion')[0]; tira(f,[x.p],'always = no')
f='interface/portrait_properties/00_portrait_properties.txt'; T[f]=E.ORIG[f]=X.le(E.M+'/'+f); ed=[]
for x in X.arv(T[f]).anda():
    if x.k=='artifact_type' and x.v in('crown_crusader_king','crown_winged_helmet','crown_wrapped_helmet'):
        n=x.p.p
        ed.append((n.a,n.z,'always = yes') if n.k=='NOT' else (sobe(x,'modifier').a,sobe(x,'modifier').z,None))
print('retratos',len(set(ed))); T[f]=X.aplica(T[f],ed)
f='common/execution_methods/00_execution_methods.txt'; ns=[x for x in X.arv(T[f]).v if x.k=='execution_method' and any(str(y.v) in('upgrade_spikes','upgrade_moat_spike','upgrade_moat_pit','upgrade_moat_water') for y in x.anda())]; assert len(ns)==4; tira(f,ns)
f='events/HF_religious_events.txt'; e=evento(f,'HF.23002'); ns=[]; AL='upgrade_sacrificial_altar'
tem=lambda n: any(y.v==AL for y in n.anda())
for x in e.v:
    if x.k=='desc' and tem(x):
        t=x.g('trigger'); q=t.g('NOT'); ns.append(q if q and tem(q) else x)
    elif x.k=='immediate' and tem(x): assert len(x.v)==1; ns.append(x)
    elif x.k=='option' and tem(x): ns.append(x if x.g('trigger') else x.g('if'))
assert len(ns)==7; tira(f,ns); ed=[x for x in acha(f,'upgrade_animal_cages')]; tira(f,[sobe(ed[0],'option')])
f='events/battle_events.txt'; tira(f,[sobe(x,'modifier') for x in acha(f,'upgrade_hidden_passageways')])
f='events/siege_events.txt'; tira(f,[sobe(x,'modifier') for x in acha(f,'upgrade_hidden_gates')])
f='events/evil_events.txt'; ns=[]
for a in('upgrade_retinue','upgrade_temple_guards'):
    for x in acha(f,a): ns.append(x.p if x.p.k=='NOR' else sobe(x,'desc'))
tira(f,ns)
f='common/holding_types/00_holding_types.txt'; x,=acha(f,'valyria_trade_route'); tira(f,[sobe(x,'conditional_tooltip')])
f='events/dothraki_events.txt'; tira(f,acha(f,'northern_trade_route'))
f='common/cb_types/01_cb_types.txt'; ns=[sobe(x,'if') for x in acha(f,'obj_strengthen_religion')]; assert len(ns)==6; tira(f,ns)
f='common/cb_types/AGOT_cb_types.txt'; x,=acha(f,'plot_dynasty_claim'); tira(f,[x.p],'always = no')
f='events/plot_events.txt'
for i in('plot_event.38','plot_event.39','plot_event.40','plot_event.41'): tira(f,[evento(f,i)])
E.APAGA.add('history/provinces/533 - Lizard Head.txt')
# --- textos
sub('events/regency_events.txt','EVTDESCregency.756D','EVTDESCregency.76D'); sub('events/essos_events.txt','"EVTDESCessos.14"','"EVTDESCESSOS14"')
def renomeia(f,k,novo,pos=1):
    ps=[m.start() for m in re.finditer(r'(?m)^'+re.escape(k)+';',T[f])]; assert len(ps)==2,(k,ps); p=ps[pos]; T[f]=T[f][:p]+novo+T[f][p+len(k):]
renomeia('localisation/00_tournaments.csv','EVTDESCtourney.299A','EVTDESCtourney.299C'); renomeia('localisation/00_trial_by_court_loc.csv','EVTDESCtrial.237','EVTDESCtrial.237B'); renomeia('localisation/00_asoiaf.csv','EVTDESC37001B','EVTDESC37001E')
f='events/trial_by_court_events.txt'; e=evento(f,'trial.237'); ds=[x for x in e.v if x.k=='desc']; assert ds[0].g('text').v=='EVTDESCtrial.237'; y=ds[0].g('trigger').v[0]; T[f]=X.aplica(T[f],[(y.va,y.z,'no')])
G='Root.GetTitledFirstName'; TXT={
'expelled_from_citadel':'Expelled from the Citadel','expelled_from_citadel_desc':'This character broke the rules of the Citadel and was cast out.',
'opinion_squire_bribed':'Accepted my Bribe',
'EVTDESCdragon.181':'[From.GetTitledFirstName] has escaped from me! They say a dragon was seen nearby on the night [From.GetSheHe] vanished.','EVTOPTdragon.181':'I should have guarded [From.GetHerHim] better',
'EVTDESCdragon.182':'Word has reached me that my [From.GetRootRelation] [From.GetTitledFirstName] has escaped from [old_consort.GetTitledFirstName], who had forced [From.GetHerHim] into a union against [From.GetHerHis] will.','EVTOPTdragon.182':'At last, [From.GetSheHe] is free',
'EVTDESCdragon.183':'[From.GetTitledFirstName] has arrived at my court with [From.GetHerHis] dragon, having escaped from [old_consort.GetTitledFirstName], who had forced [From.GetHerHim] into a union against [From.GetHerHis] will.','EVTOPTdragon.183':'[From.GetSheHeCap] is welcome here',
'EVTOPTA999900082':'This cruelty will not be forgotten!','TOOLTIPAPPEASEDFORGIVE':'You forgive [From.GetTitledFirstName] for past wrongs.\\n',
'TOOLTIPdiplomatic.12':'will be granted as agreed','TOOLTIPdiplomatic.14':'will be offered a place in the Kingsguard','EVTTOOLTIP100512':'shot ['+G+'] with an arrow!',
'TOOLTIPKGWOLFand':', and was known to be accompanied by a direwolf','TOOLTIPKGWOLFAND':', and was known to be accompanied by a direwolf',
'EVTOPTAnightswatch.11':'I must leave the Wall','TOOLTIPnightswatch.20ESCAPE':'You escape before reaching the Wall','EVTOPTB_REP_304_tooltip':'The counter-bribe stands, and your previous bribe is wasted.',
'EVTTOOLTIP32':'[This.GetTitledFirstName] is the lover\\n',
'PILEVDRAGONDREAMS':"They claim to have seen evidence of [secret_bastard_plot_target.GetFirstName]'s illegitimacy in a dragon dream.",'PILEVDRAGONDREAMSFAKE':"They claim to have seen evidence of [secret_bastard_plot_target.GetFirstName]'s illegitimacy in a dragon dream, but this is an obvious fabrication.",
'EVTOPTQvalyria.25':'Rebuild Essaria','EVTDESCvalyria.45':'The Freehold is governed by a regent who was never elected to the council. This cannot stand, and one of the elected councillors shall take up the regency instead.','TOOLTIPvalyria.92':'The Freehold is divided over the extended term\\n',
'EVTOPTH_WOL_2080_TOOLTIP':'Send ravens across the realm declaring that §Y[target_spy_on.GetTitledFirstName]§! is illegitimate.\\n',
'EVTDESC250802':'Bandits have fallen upon me on the road. There are too many of them, and no help is coming...',
'EVTDESC38071':'A [bank_envoy.GetBankEnvoyTitle] of [Root.GetLoanBank] has arrived in [Root.Capital.GetName], and [bank_envoy.GetSheHe] seems quite perturbed. [bank_envoy.GetSheHeCap] informs my court that my predecessor did not honour the debts owed to the bank, and that as heir I should compensate them for the coin lost...',
'EVTDESC38071B':'An envoy from a bank has arrived in [Root.Capital.GetName], and he seems quite perturbed. He informs my court that my predecessor did not honour the debts owed to the bank, and that as heir I should compensate them for the coin lost...',
'EVTDESCclash_of_kings.9':'My father has chosen his side in this war, and I am expected to stand beside him, whatever I may think of his choice.','EVTOPTAclash_of_kings.9':'I will do my duty',
'EVTDESCclash_of_kings.10':'I have returned to my father. Those who raised me in the North will call it a betrayal, but blood comes before all else.','EVTOPTAclash_of_kings.10':'I am home',
'EVTDESCclash_of_kings.90':'My brother Balon calls himself king, while I have only my ship and my crew. Perhaps the time has come for the Crow\'s Eye to return to the Iron Islands.','EVTOPTAclash_of_kings.90':'Balon must die','EVTOPTBclash_of_kings.90':'I shall offer him my service','EVTOPTCclash_of_kings.90':'The sea still calls to me',
'EVTDESCcold_winds.13':'A figure of ice and shadow steps forward, a pale blade in its hand. There is nowhere left to run.','EVTOPTAcold_winds.13':'Then come!',
'EVTDESCironborn_events.61':'I am a salt wife no longer. No one here holds me to that bond, and my life is my own again.','EVTOPTAironborn_events.61':'I am free',
'EVTDESCDUEL116B':'[duel_round_winner.GetTitledFirstName] gained a brief advantage in the finger dance, but could not finish it. We both step back, content with there being no clear victor.',
'EVTOPTAessos.12':'Very well, here is the coin','EVTOPTAESSOS18':'A manticore! Find who sent it!','EVTDESCESSOS19':'A manticore was hidden in my chambers! I escaped its sting by sheer luck, but nobody can say who put it there.','EVTOPTAESSOS20':'Bribe the servant',
'EVTDESCfaction_event_new.1':'['+'Root.GetFirstNameWithDynasty], I believe that your claim is just and that you deserve better than your present station. Come to my court, and together we shall see it pressed.\\n\\n Regards,\\n[From.GetTitledFirstNameWithDynasty]','EVTOPTAfaction_event_new.1':'I shall join you','EVTOPTBfaction_event_new.2':'I want no part in this',
'EVTDESCfaction_event_new.4':'Armed men seized me in the night. They serve [From.GetTitledFirstNameWithDynasty], who means to use my claim whether I wish it or not.','EVTOPTAfaction_event_new.4':'Unhand me!',
'EVTDESCfaction_event_new.6':'Armed men tried to seize me in the night, but the guards were alerted in time. The men served [From.GetTitledFirstNameWithDynasty].','EVTOPTAfaction_event_new.6':'My liege must hear of this!',
'EVTOPTB37000':'You owe me a favor','EVTOPTC37000':'The regent owes me a favor',
'EVTDESC72138':'The festivities are over, and so are my duties as a Maid of Pentos. My thoughts keep returning to [From.GetTitledFirstName].',
'EVTDESC999900949':'The war is won. The crown may still claim [Root.PrimaryTitle.GetName], but from this day on it is ruled by my word alone.','EVTOPTA999900949':'We have earned our freedom','EVTOPTGfeast_for_crows.57':'Astapor shall be free again',
'EVTDESCaffc_jon_snow.8':'The Lord Commander is leading the Watch to ruin. There are others who think as I do, and it is time to speak with them in secret.','EVTOPTAaffc_jon_snow.8':'For the Watch',
'EVTDESCaffc_jon_snow.9':'Some of my brothers are plotting against the Lord Commander, and they ask me to join them.','EVTOPTAaffc_jon_snow.9':'I am with you','EVTOPTBaffc_jon_snow.9':'I will not break my vows',
'EVTDESCaffc_jon_snow.10':'I can bear the Watch no longer. Beyond the Wall there are people who do not kneel, and I mean to join them.','EVTOPTAaffc_jon_snow.10':'My watch is ended',
'EVTDESCFREECITIES1025':'The Prince of Pentos is dead, and the magisters have chosen me to take his place.','EVTDESCFREECITIES11025':'The Harvest Prince of Lorath is dead, and the landowners have elected me to take his place.','EVTOPTAFREECITIES1025':'A great honour',
'EVTDESCfree_cities.9':'I am to become a courtesan of Braavos, as others of my house were before me.','EVTOPTAfree_cities.9':'All Braavos shall know my name','EVTDESCfree_cities.10':'My years as a courtesan of Braavos have come to an end.','EVTOPTAfree_cities.10':'They were good years',
'EVTDESCfree_cities.11':'I have given birth to a daughter, who will be raised here in Braavos.','EVTOPTAfree_cities.11':'She has my eyes','EVTDESCfree_cities.12':'A courtesan belongs in Braavos, among its canals and pleasure barges.','EVTOPTAfree_cities.12':'I shall return there',
'EVTOPTAkingsguard.8':'I accept the white cloak','EVTDESCkingsguard.10EREGENT':'[From.GetTitledFirstNameWithDynasty] looks like [From.GetSheHe] is about to laugh. \'I am sure your Westerosi guard is a great honour for your kind\' [From.GetSheHe] says, \'but a [From.Culture.GetName] such as me has no place guarding your king.\'',
'EVTDESCkingsguard.36':'One of my sworn brothers has turned on the king! I must put myself between them.','EVTDESCkingsguard.41':'I cut my way through the guards and rode out of the gate. I am alive, but I can never wear the white cloak again.',
'EVTDESC64131':'The time we spend together has done me good, and my worries no longer weigh on me.','EVTOPTA64131':'I feel at peace','EVTDESC64132':'The time we spend together has done me good, and my illness has passed.','EVTOPTA64132':'I feel well again',
'EVTDESCPIRATE15':'I was given a fleet to hunt pirates, yet I see how rich they grow while I risk my life for my liege\'s coin. With these ships I could take what I please.',
'EVTDESCraid_events.21':'A reaver has singled me out amid the slaughter and calls on me to face him.','EVTOPTAraid_events.21':'I will not flee',
'EVTDESCreligious.1':'Now that I hold a temple of [Root.Religion.GetName], I must live as a servant of the faith.','EVTOPTAreligious.1':'I take my vows','EVTOPTA999900003':'I shall ask my liege','EVTOPTA999900005':'I am ready to serve','EVTOPTA999900012':'I am honoured','EVTOPTAreligious.10':'I leave it in their hands',
'EVTDESCreligious.306':'A son has been given to the Bearded Priests, and the offering that goes with him has been paid.','EVTOPTAreligious.306':'He will serve well',
'RIP.30307.d':'I was beaten, yet my rival chose to spare my life.','RIP.30307.a':'I live to fight another day',
'EVTDESCblackfyre_rebellion.100':'Our cause is lost in Westeros, but not our hopes. I have led the survivors across the Narrow Sea and formed them into a new company of sellswords, the Golden Company.','EVTOPTBAblackfyre_rebellion.100':'Beneath the gold, the bitter steel',
'EVTOPTA_SOA_1030':'I shall ask leave to join them','EVTDESC_SOA_1032':"I have been given leave to join the Warrior's Sons. I set aside all other bonds to take up the sword for the Faith.",'EVTDESC_SOA_1033':"[From.GetTitledFirstName] has refused to let me join the Warrior's Sons.",'EVTOPTA_SOA_1033':'I will not forget this',
'EVTDESCtower_of_joy.14':'I have been told the truth of my birth. My father was Rhaegar Targaryen.','EVTOPTAtower_of_joy.14':'So I am the blood of the dragon','EVTDESCtrait_notification.10':'My cough has settled deep in my chest. I have pneumonia.',
'EVTOPTBvolantis.8':'Nobody stands against me','EVTOPTY_volantis_501':'The voices will tell you what to write','EVTDESCvolantis.572':'My statue has been raised in Volantis. Its plaque bears words that nobody but me seems to understand, and passers-by hurry on after reading them.',
'EVTDESCmega_wars.100':'My liege refuses to surrender the rightful claimant, and so I have no choice but to take up arms.','EVTOPTAmega_wars.100':'To war!','EVTDESCZE.8150':'I have learned that my wife has been unfaithful to me, and by now half the court knows it too.','EVTOPTAZE.8150':'How could she do this to me?',
'EVTOPTBred_priest.10':'[Root.Religion.GetHighGodName] has brought me back!','EVTOPTA73567':'I am honoured','EVTOPTAdynastic_rivalry.8':'OK','EVTOPTA50022':'What horror!','EVTOPTA2200002':'The shame!','EVTOPTAmaester.35':'I need some rest','EVTOPTA30046':'It was an accident, I beg forgiveness','EVTOPTA80060':'We have lost them','EVTOPTD3602':'It stays. Perhaps you will come to like it','EVTOPTBwildfire.154':'I wish to learn more of your order'}
todas=''.join(t for k,t in T.items() if k.endswith('.csv'))
rep=[k for k in TXT if re.search(r'(?m)^'+re.escape(k)+';',todas)]; assert not rep,rep
for k,v in TXT.items(): assert ';' not in v,k
N='localisation/AGOT_Enhancement.csv'; T[N]='#CODE;ENGLISH;FRENCH;GERMAN;;SPANISH;;;;;;;;;x\r\n'+''.join('%s;%s;;;;;;;;;;;;;x\r\n'%(k,v) for k,v in TXT.items()); T[N].encode('latin-1')
# 2. donos mortos
P=Q.conjuntos(L.scripts('efetivo')[1])[0]; d=Q.d
def titulo(t): return 'history/titles/%s.txt'%t
def data(t,de,para):
    f=titulo(t); m=re.findall(r'(?m)^[ \t]*'+re.escape(de)+r'(?=\s*=\s*\{)',T[f]); assert len(m)==1,(t,de,m); T[f]=re.sub(r'(?m)^([ \t]*)'+re.escape(de)+r'(?=\s*=\s*\{)',r'\g<1>'+para,T[f])
def poe(t,quando,dono,nota):
    f=titulo(t); nl='\r\n' if '\r\n' in T[f] else '\n'
    b=[x for x in X.arv(T[f]).v if x.b() and re.match(r'^\d+\.\d+\.\d+$',x.k or '')]; w=d(quando); assert all(d(x.k)!=w for x in b),(t,quando)
    pos=next((x.a for x in b if d(x.k)>w),None); novo='%s = {%s\tholder = %s # %s%s}%s'%(quando,nl,dono,nota,nl,nl)
    T[f]=T[f][:pos]+novo+T[f][pos:] if pos is not None else T[f].rstrip()+nl+novo
    if dono!='0': assert P[dono]['b']<=w<P[dono]['m'],(t,dono,P[dono])
HER='AGOT Enhancement: herdeiro vivo na morte do dono anterior'; VAG='AGOT Enhancement: vago, o dono anterior morreu'
for t,de,para in [('b_fleischerskeep','8000.1.1','7992.1.1'),('b_iron_acton','8111.1.1','8104.1.1'),('c_iron_holt','8111.1.1','8104.1.1'),('b_rhoyne_manor','7998.1.1','7975.1.1'),('b_wolfsden','7985.1.1','7965.1.1'),('c_whiteharbor','7985.1.1','7965.1.1'),('c_blacktyde','8164.1.1','8150.1.1'),('c_hardhome','7993.1.1','7961.1.1'),('c_tyroshilanding','8293.1.1','8270.1.1'),('c_goodbrook','8254.1.1','8250.1.1'),('c_stoneysept','8252.1.1','8236.1.1'),('c_crown_crag','8046.1.1','8043.1.1')]: data(t,de,para)
for t,q,dn in [('b_bounty_hall','8148.1.1','3022291'),('c_bloodwood','8173.1.1','131304023'),('d_west_jhala','8173.1.1','131304023'),('c_goodbrook','8214.1.1','12148'),('c_stoneysept','8224.1.1','131178454'),('b_pahl','8300.1.1','133360007'),('d_sathar','7967.1.1','11256817')]: poe(t,q,dn,HER)
for t,q in [('b_dragon_gate','8130.5.22'),('d_brave_companions','8300.1.14'),('d_jolly_fellows','8290.1.1'),('d_stormbreakers','8181.1.1'),('d_wolf_pack','8180.1.1')]: poe(t,q,'0',VAG)
f=titulo('b_qohorwalls'); b=X.arv(T[f]).g('7899.1.1'); y=b.v[0]; T[f]=T[f][:y.a]+'holder = 0 # '+VAG+('\r\n' if '\r\n' in T[f] else '\n')+'\t'+T[f][y.a:]
# blocos que ficaram vazios
for k in('common/cb_types/01_cb_types.txt','common/scripted_effects/00_scripted_effects.txt'):
    while True:
        v=[x for x in X.arv(T[k]).anda() if x.b() and not x.v and x.k in('hidden_tooltip','limit')]
        if not v: break
        print('vazio tirado',k,len(v),[x.p.k for x in v]); tira(k,v)
mud=[k for k in T if T[k]!=E.ORIG.get(k)]; print('arquivos mudados',len(mud),'textos novos',len(TXT))
if '--grava' in sys.argv:
    import os
    for k in mud: X.grava(os.path.join(E.M,k),T[k])
    for k in E.APAGA: os.remove(os.path.join(E.M,k))
    print('gravado')

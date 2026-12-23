"""Resumo por sistema do AGOT: entradas, decisoes, IA, custos escondidos, becos. Uso: sistemas.py <chave|lista> """
import os,re,sys,collections,json
import ck2lib as L, edita as X
SYS={
 'dragoes':(r'^dragon_events',r'dragon_decisions',r'dragon|egg'),
 'duelos':(r'^(duel_engine|trial_by_combat|trial_by_court|trial_by_seven|hfp_duel)',r'(duel|trial)',r'duel|trial'),
 'megaguerra':(r'^(westeros_civil_war|interregnum|clash_of_kings|roberts_reb)',r'(mega|civil|war_dec)',r'mega_war|rebel|civil'),
 'trono':(r'^(iron_throne|regency|warden|vassal_request|royal_proc)',r'(iron_throne|warden|regen|crown)',r'iron_throne|warden'),
 'patrulha':(r'^(nightswatch|wildling|misc_old)',r'(nightswatch|wildling)',r'nightswatch|night|wildling|wall'),
 'outros':(r'^(cold_winds|seasons)',r'(winter|cold|season)',r'winter|white_walk|cold'),
 'guardareal':(r'^(kingsguard|tower_of_joy)',r'(kingsguard)',r'kingsguard'),
 'meistres':(r'^(maester)',r'(maester|citadel)',r'maester|citadel'),
 'escravidao':(r'^(slavery|slave_trade|reeducation)',r'(slave)',r'slave'),
 'dothraki':(r'^(dothraki)',r'(dothraki)',r'dothraki|khal'),
 'cidades':(r'^(free_city|volantis|essos)',r'(free_cit|essos|triarch)',r'free_cit|triarch|volant'),
 'ferro':(r'^(kingsmoot|drowned|raiding)',r'(iron|kingsmoot|raid)',r'kingsmoot|ironborn|reav|salt|drown'),
 'aco':(r'^(valyrian_steel)',r'(valyrian_steel|steel)',r'valyrian_steel|sword|weapon'),
 'wildfire':(r'^(wildfire|fire_obs)',r'(wildfire)',r'wildfire|pyro|alchem'),
 'bastardos':(r'^(bastard|secret_bastard)',r'(bastard)',r'bastard'),
 'cadetes':(r'^(cadet|customizer|dynastic_l|dynamic_coa)',r'(cadet)',r'cadet'),
 'torneios':(r'^(tournament|archery|summer_fair|northern_melee)',r'(tourn|fair)',r'tourn|fair|melee'),
 'ruinas':(r'^(unoccupied|harrenhal|valyria_ev|sothoryos)',r'(unocc|ruin|colon|valyria)',r'ruin|coloni|harrenhal|settle'),
 'sociedades':(r'^(mnm_|assassins|HF_warrior|hf_warrior)',r'(mnm|hermet|society|lodge)',r'zzz'),
 'rhllor':(r'^(red_priest)',r'(red_priest)',r'red_priest|rhllor|kiss_of|flames'),
 'trocapeles':(r'^(skinchanger|old_races)',r'(skinchang)',r'skinch|warg|greensight'),
}
COND={'trigger','limit','potential','allow','modifier','ai_will_do','ai_chance','weight_multiplier','mean_time_to_happen','from_potential','third_party_potential','ai_target_filter','filter','ai_check_interval','desc','name','picture','title','border','tooltip_info','id','factor','duration','text','sound'}
GRAVE=('wealth','prestige','piety','add_trait','remove_trait','death','imprison','abdicate','kill','scaled_wealth','treasury','change_','opinion','reverse_opinion','lose_title')
def efeitos(n,esc=False,out=None):
    out=[] if out is None else out
    for x in n.v if n.b() else ():
        if x.k in COND or x.k is None: continue
        e=esc or x.k=='hidden_tooltip'
        if x.b(): 
            if x.k in('character_event','letter_event','narrative_event','province_event','long_character_event','society_quest_event'): 
                i=x.g('id'); out.append(('ev',i.v if i else '?',e))
            else: out.append((x.k,None,e)) if x.k in('opinion','reverse_opinion','death','spawn_unit','add_character_modifier') else None; efeitos(x,e,out)
        else: out.append((x.k,x.v,e))
    return out
def main():
    T={}; 
    for d in('events','decisions','common'):
        for r,_,fs in os.walk(os.path.join(L.MOD,d)):
            for f in fs:
                if f.endswith('.txt') and not re.search(r'landed_titles|dynasties|cultures|alternate_start[/\\]',r): T[os.path.relpath(os.path.join(r,f),L.MOD).replace('\\','/')]=X.le(os.path.join(r,f))
    loc={}
    for f in sorted(os.listdir(os.path.join(L.MOD,'localisation'))):
        if f.endswith('.csv'):
            for l in open(os.path.join(L.MOD,'localisation',f),encoding='cp1252',errors='replace'):
                a=l.split(';')
                if len(a)>1: loc[a[0].lower()]=a[1]
    en=lambda k:re.sub(r'\s+',' ',loc.get((k or '').strip('"').lower(),'')) 
    A={f:X.arv(t) for f,t in T.items() if f.startswith(('events/','decisions/','common/on_actions'))}
    ch=collections.defaultdict(set)
    for f,t in T.items():
        s=re.sub(r'#[^\n]*','',t)
        for m in re.finditer(r'event\s*=\s*\{\s*id\s*=\s*([\w.\-]+)',s): ch[m[1]].add(f)
    pul=collections.defaultdict(list)
    for f in A:
        if f.startswith('common/on_actions'):
            for n in A[f].v:
                for x in n.anda():
                    if x.v and not x.b() and re.fullmatch(r'[\w\-]*\.?\d+',x.v or '') and x.k in(None,) or (x.k and x.k.isdigit() and not x.b()): pul[x.v].append(n.k)
    S=re.sub(r'#[^\n]*','','\n'.join(T.values())); wr=collections.Counter(re.findall(r'(?:set|clr)_\w*flag\s*=\s*(\w+)',S)); clr=set(re.findall(r'clr_\w*flag\s*=\s*(\w+)',S)); sett=set(re.findall(r'set_\w*flag\s*=\s*(\w+)',S)); had=set(re.findall(r'had_\w*flag\s*=\s*\{\s*flag\s*=\s*(\w+)',S))
    for key in (SYS if sys.argv[1]=='tudo' else sys.argv[1].split(',')):
        ef,df,dn=SYS[key]; o=open(os.path.join(sys.argv[2],key+'.txt'),'w',encoding='utf-8'); P=lambda *a:print(*a,file=o)
        fs=[f for f in A if f.startswith('events/') and re.search(ef,f[7:])]; P('####',key); tot=0
        for f in fs:
            ev=[n for n in A[f].v if n.b() and n.k and n.k.endswith('event')]; ids={n.g('id').v for n in ev if n.g('id')}; auto=[n for n in ev if not n.g('is_triggered_only')]
            P('\n##',f,len(ev),'eventos; sozinhos',[(n.g('id').v,re.sub(r'\s+',' ',T[f][n.g('mean_time_to_happen').a:n.g('mean_time_to_happen').z])[22:48] if n.g('mean_time_to_happen') else 'SEM MTTH',[k for k in('only_playable','only_rulers','ai','trait','religion','culture','lacks_dlc','has_character_flag','has_global_flag') if n.g(k)]) for n in auto])
            P('entradas:',[(i,sorted({('PULSO:'+','.join(pul[i])) if g.startswith('common/on_actions') else g.split('/')[-1][:-4] for g in ch.get(i,set())|({'common/on_actions'} if i in pul else set())} - {f.split('/')[-1][:-4]})) for i in sorted(ids) if (ch.get(i,set())-{f}) or i in pul])
            for n in ev:
                i=n.g('id').v; ops=[x for x in n.v if x.k=='option']; notes=[]
                if len(ops)>1:
                    for x in ops:
                        if not efeitos(x) and not any(y.k in('hidden_tooltip',) for y in x.v): notes.append('opcao vazia: '+(en(x.g('name').v)[:60] if x.g('name') and not x.g('name').b() else '?'))
                        ac=x.g('ai_chance')
                        if ac and ac.g('factor') and ac.g('factor').v in('0','0.0') and n.g('ai') is None: notes.append('IA nunca: '+(en(x.g('name').v)[:50] if x.g('name') and not x.g('name').b() else '?'))
                    # igual entre opcoes
                    lim=[re.sub(r'\s+',' ',re.sub(r'#[^\n]*','',''.join(T[f][y.a:y.z]+' ' for y in x.v if y.k not in('name','ai_chance','trigger','tooltip_info')))).strip() for x in ops]
                    if len(ops)>1 and lim[0] and len(set(lim))==1: notes.append('todas as opcoes fazem o mesmo')
                for x in ops:
                    esc=[(a,b) for a,b,e in efeitos(x) if e and a in('wealth','prestige','piety','add_trait','remove_trait','scaled_wealth','imprison','death','treasury') and (a in('death','imprison','add_trait','remove_trait') or str(b).startswith('-'))]
                    if esc: notes.append('escondido em "%s": %s'%((en(x.g('name').v)[:40] if x.g('name') and not x.g('name').b() else '?'),esc[:6]))
                if notes: P('  *',i,'|',en(n.g('desc').v)[:90] if n.g('desc') and not n.g('desc').b() else '','|',' ; '.join(notes))
        P('\n## decisoes')
        for f in A:
            if not f.startswith('decisions/'): continue
            for g in A[f].v:
                for n in g.v if g.b() else ():
                    if not n.b() or not n.k or not (re.search(df,f[10:],re.I) or re.search(dn,n.k,re.I)): continue
                    e=n.g('effect'); fx=efeitos(e) if e else []; w=n.g('ai_will_do'); corpo=re.sub(r'\s+',' ',T[f][n.a:n.z])
                    ia='sem ai_will_do' if not w else 'factor '+(w.g('factor').v if w.g('factor') else '?')+(' +%d mod'%len(w.todos('modifier')) if hasattr(w,'todos') else '')
                    if n.g('ai') : ia+=' ai='+n.g('ai').v
                    if re.search(r'potential = \{[^{}]*\bai = no',corpo): ia+=' (so jogador)'
                    trava=bool(re.search(r'(had_character_flag|NOT = \{ has_character_(flag|modifier)|recently)',corpo))
                    P('-',n.k,'|',en(n.k)[:50],'|',en(n.k+'_desc')[:170],'| IA:',ia,'| trava:','sim' if trava else 'NAO','| faz:',[(a,b) if not h else ('esc',a,b) for a,b,h in fx if a in('ev','wealth','prestige','piety','scaled_wealth','treasury','add_trait','remove_trait','set_character_flag','spawn_unit','add_character_modifier','death')][:12])
        P('\n## cb')
        for f,t in T.items():
            if f.startswith('common/cb_types'):
                for m in re.finditer(r'(?m)^(\w+)\s*=\s*\{',t):
                    if re.search(dn,m[1],re.I): P('-',m[1],'|',en(m[1])[:60],'|',f.split('/')[-1])
        # marcas postas neste sistema e nunca limpas nem com prazo, que travam algo
        own=re.sub(r'#[^\n]*','','\n'.join(T[f] for f in fs)); mk=[m for m in set(re.findall(r'set_character_flag\s*=\s*(\w+)',own)) if m not in clr and m not in had and re.search(r'NOT\s*=\s*\{\s*has_character_flag\s*=\s*'+m+r'\b',S)]
        P('\n## marcas permanentes que barram algo:',sorted(mk)); o.close()
if __name__=='__main__': main()

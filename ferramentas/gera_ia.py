"""Gera a administracao da IA: obras pagas pelo preco cheio e com o tempo normal, e conselho.
Le custo, tempo e requisitos de common/buildings. Uso: python -B gera_ia.py (pode rodar de novo)"""
import re,os
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mod','AGOT Enhancement')
def le(a): return open(M+'/common/buildings/'+a,encoding='cp1252').read()
B={}
for a in('castles.txt','cities.txt','temples.txt'):
    for m in re.finditer(r'(?ms)^\t(\w+)\s*=\s*\{(.*?)^\t\}',re.sub(r'#.*','',le(a))):
        g=lambda k:(re.search(r'(?m)^\t\t%s\s*=\s*(\S+)'%k,m[2]) or [0,None])[1]
        p=re.search(r'prerequisites\s*=\s*\{([^}]*)\}',m[2])
        B[m[1]]=dict(ouro=int(g('gold_cost') or 0),dias=int(g('build_time') or 0),de=g('upgrades_from'),pre=p[1].split() if p else [],porto=g('port')=='yes')
MULT=float(re.search(r'BUILDING_COST_MULT = ([\d.]+)',open(M+'/common/defines.lua',encoding='cp1252').read())[1])+1
# ordem: renda; muralha, torre e campo de treino so quando liberam a proxima obra de renda
ECON={'castle':'ca_town_1 ca_wall_1 ca_town_2 ca_keep_1 ca_wall_2 ca_town_3 ca_keep_2 ca_wall_3 ca_town_4 ca_keep_3 ca_wall_4 ca_town_5',
'city':'ct_marketplace_1 ct_port_1 ct_wall_1 ct_marketplace_2 ct_port_2 ct_training_grounds_1 ct_wall_2 ct_marketplace_3 ct_port_3 ct_training_grounds_2 ct_wall_3 ct_marketplace_4 ct_port_4 ct_training_grounds_3 ct_wall_4 ct_marketplace_5 ct_port_5 ct_training_grounds_4 ct_wall_5 ct_marketplace_6',
'temple':'tp_town_1 tp_wall_1 tp_town_2 tp_monastery_1 tp_wall_2 tp_town_3'}
ARMY={'castle':'ca_barracks_1 ca_militia_barracks_1 ca_stable_1 ca_barracks_2 ca_stable_2 ca_militia_barracks_2 ca_barracks_3 ca_stable_3 ca_training_grounds_1 ca_militia_barracks_3 ca_barracks_4 ca_stable_4 ca_training_grounds_2 ca_keep_4 ca_wall_5 ca_barracks_5 ca_stable_5 ca_keep_5 ca_barracks_6',
'city':'ct_barracks_1 ct_barracks_2 ct_barracks_3 ct_training_grounds_5 ct_barracks_4 ct_training_grounds_6 ct_barracks_5',
'temple':'tp_barracks_1 tp_elite_barracks_1 tp_barracks_2 tp_elite_barracks_2 tp_barracks_3 tp_elite_barracks_3'}
FORT={'castle':'ca_wall_q_1 ca_wall_q_2 ca_wall_q_3','city':'ct_wall_q_1 ct_wall_q_2','temple':'tp_wall_q_1 tp_wall_q_2'}
def preco(n): return int(B[n]['ouro']*MULT)
def conds(n):
    b=B[n];r=['NOT = { has_building = %s }'%n]
    r+=['has_building = '+x for x in dict.fromkeys(([b['de']] if b['de'] else [])+b['pre'])]
    if b['porto']: r.append('location = { port = yes }')
    r.append('ROOT = { check_variable = { which = ae_gold value = %d } }'%preco(n));return r
T="""# IA administradora: gerado por ferramentas/gera_ia.py. Nao editar a mao.
# Escopo: assentamento. ROOT: governante. ae_gold: ouro livre, ja sem a reserva de guerra
"""
E_="""# IA administradora: gerado por ferramentas/gera_ia.py. Nao editar a mao.
# A IA paga o preco que o jogador paga (custo x %g) e a obra leva o tempo normal
"""%MULT
usados=[]
for nome,L in(('econ',ECON),('army',ARMY),('fort',FORT)):
    T+='ae_ai_can_build_%s_trigger = {\n\tNOT = { has_title_flag = ae_work }\n\tOR = {\n'%nome
    E_+='ae_ai_build_%s_effect = {\n'%nome
    for q,(h,s) in enumerate(L.items()):
        T+='\t\tAND = {\n\t\t\tholding_type = %s\n%s\t\t\tOR = {\n'%(h,'\t\t\tROOT = { allow_temple_buildings_trigger = yes }\n' if h=='temple' else '')
        E_+='\t%s = {\n\t\tlimit = { holding_type = %s }\n'%('else_if' if q else 'if',h)
        for j,n in enumerate(s.split()):
            c=conds(n);usados.append((h,n))
            T+='\t\t\t\tAND = {\n'+''.join('\t\t\t\t\t%s\n'%x for x in c)+'\t\t\t\t}\n'
            E_+='\t\t%s = {\n\t\t\tlimit = {\n%s\t\t\t}\n\t\t\tset_title_flag = ae_work\n\t\t\tset_title_flag = ae_w_%s\n\t\t\tROOT = { wealth = -%d }\n\t\t\tlocation = { province_event = { id = ae_ia.10 days = %d } }\n\t\t}\n'%('else_if' if j else 'if',''.join('\t\t\t\t%s\n'%x for x in c),n,preco(n),B[n]['dias']+1)
        T+='\t\t\t}\n\t\t}\n';E_+='\t}\n'
    T+='\t}\n}\n\n';E_+='}\n\n'
E_+='# Fim da obra. Se o predio ja existe ou perdeu o requisito, o ouro volta. Escopo: assentamento\nae_ai_finish_work_effect = {\n'
for j,(h,n) in enumerate(usados):
    b=B[n];r=['holding_type = '+h,'NOT = { has_building = %s }'%n]+['has_building = '+x for x in dict.fromkeys(([b['de']] if b['de'] else [])+b['pre'])]
    E_+='\t%s = {\n\t\tlimit = { had_title_flag = { flag = ae_w_%s days = %d } }\n\t\tclr_title_flag = ae_w_%s\n\t\tclr_title_flag = ae_work\n\t\tif = {\n\t\t\tlimit = {\n%s\t\t\t}\n\t\t\tadd_building = %s\n\t\t}\n\t\telse = { holder_scope = { wealth = %d } }\n\t}\n'%('else_if' if j else 'if',n,b['dias'],n,''.join('\t\t\t\t%s\n'%x for x in r),n,preco(n))
E_+='}\n\n'
# conselho
JOBS=[('chancellor','diplomacy'),('marshal','martial'),('treasurer','stewardship'),('spymaster','intrigue'),('spiritual','learning'),('castellan','stewardship')]
def cand(j,a,v,t): return ''.join(t+x+'\n' for x in('%s = %d'%(a,v),'is_ruler = no','has_job_title = no','prisoner = no','can_hold_title = job_'+j))
E_+='# Conselho: ocupa cargo vago e troca cortesao muito fraco por um bem melhor. Vassalos no cargo ficam. Escopo: governante\nae_ai_fix_council_effect = {\n'
for j,a in JOBS:
    fraco='job_%s = {\n%%sNOT = { %s = 8 }\n%%sis_ruler = no\n%%sNOT = { is_close_relative = ROOT }\n%%sNOT = { is_friend = ROOT }\n%%sNOT = { has_character_modifier = negotiated_council_postion }\n%%s}'%(j,a)
    T+='ae_ai_weak_%s_trigger = {\n\t%s\n}\n'%(j,fraco%(('\t\t',)*5+('\t',)))
    esc='\t\trandom_courtier = {\n\t\t\tlimit = {\n%s\t\t\t}\n\t\t\tpreferred_limit = { %s = 18 }\n\t\t\tpreferred_limit = { %s = 14 }\n'
    E_+='\t# '+j+'\n\tif = {\n\t\tlimit = {\n\t\t\tNOT = { job_%s = { always = yes } }\n\t\t\tany_courtier = {\n%s\t\t\t}\n\t\t}\n'%(j,cand(j,a,8,'\t\t\t\t'))
    E_+=esc%(cand(j,a,8,'\t\t\t\t'),a,a)+'\t\t\tgive_job_title = job_%s\n\t\t}\n\t}\n'%j
    E_+='\telse_if = {\n\t\tlimit = {\n\t\t\tae_ai_weak_%s_trigger = yes\n\t\t\tany_courtier = {\n%s\t\t\t}\n\t\t}\n'%(j,cand(j,a,13,'\t\t\t\t'))
    E_+=esc%(cand(j,a,13,'\t\t\t\t'),a,a)+'\t\t\tsave_event_target_as = ae_new_councillor\n\t\t}\n\t\tjob_%s = { remove_title = job_%s }\n\t\tevent_target:ae_new_councillor = { give_job_title = job_%s }\n\t}\n'%(j,j,j)
E_+='}\n'
def wr(p,t):
    t.encode('cp1252');open(M+'/'+p,'w',encoding='cp1252',newline='\r\n').write(t);print(p,len(t.split('\n')))
wr('common/scripted_triggers/25_ae_ia.txt',T);wr('common/scripted_effects/25_ae_ia.txt',E_)
print([(n,preco(n),B[n]['dias']) for _,n in usados][:8],len(usados))

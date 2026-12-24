"""Povoa alem da Muralha: slots, acampamentos (castelo, como o AGOT faz com selvagens) e templos dos Deuses Antigos.
Muda history/provinces, landed_titles, a localizacao e castles.txt. Uso: python -B povoa_alem.py (pode rodar de novo).
Os donos sao gerados pelo jogo ao montar a campanha, com a cultura e a fe da provincia, como em toda baronia sem historia."""
import re,os,glob
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mod','AGOT Enhancement')
# condado: (slots, [(baronia, tipo ou '' para slot livre, nome novo)])
A,T='castle','temple'
P={
'c_n_frostfangs':(2,[('b_ae_raven_crag','','Raven Crag')]),
'c_the_giants_stairs':(2,[('b_ae_giants_weirwood','',"The Giants' Weirwood")]),
'c_c_frostfangs':(3,[('b_forktop_rest',A,0),('b_ae_goat_track','','Goat Track')]),
'c_the_gorge':(4,[('b_bearview',A,0),('b_ae_gornes_way',A,"Gorne's Way"),('b_ae_elkwater','','Elkwater')]),
'c_skirling_pass':(3,[('b_keening_arch',A,0)]),
'c_frozen_shore':(4,[('b_ae_walrus_strand',A,'Walrus Strand'),('b_ae_reindeer_camp',A,'Reindeer Camp'),('b_ae_sealskin_cove','','Sealskin Cove')]),
'c_ice_bay_shore':(4,[('b_baypoint',A,0),('b_ae_salt_weirwood',T,'The Salt Weirwood'),('b_ae_driftwood_camp','','Driftwood Camp')]),
'c_thenn':(5,[('b_northdown',A,0),('b_ae_bronze_vale',A,'Bronze Vale'),('b_ae_magnars_grove',T,"The Magnar's Grove"),('b_ae_upper_thenn','','Upper Thenn')]),
'c_shivering_forest':(4,[('b_shivering_thatch',A,0),('b_ae_shivering_weirwood',T,'The Shivering Weirwood'),('b_ae_grey_strand','','Grey Strand')]),
'c_free_vale':(3,[('b_borderhold',A,0),('b_ae_old_moot','','Old Moot')]),
'c_haunted_forest':(6,[('b_old_weirgrove',T,0),('b_ae_gendels_hollow',A,"Gendel's Hollow"),('b_ae_cave_people',A,'Caves of the Cave People'),('b_ae_nine_weirwoods',T,'Grove of Nine'),('b_ae_rangers_fall','',"Ranger's Fall")]),
'c_antler_vale':(5,[('b_wightgrove',T,0),('b_ae_hornfoot_hearth',A,'Hornfoot Hearth'),('b_ae_antler_camp',A,'Antler River Camp'),('b_ae_elk_run','','Elk Run')]),
'c_night_valleys':(4,[('b_nightwatch',A,0),('b_ae_moonless_grove',T,'Moonless Grove'),('b_ae_dusk_camp','','Dusk Camp')]),
'c_fot_first_men':(5,[('b_ae_milkwater_ford',A,'Milkwater Ford'),('b_ae_joramuns_rest',A,"Joramun's Rest"),('b_ae_ringfort','','Old Ringfort')]),
'c_whitetree':(5,[('b_whitetree',A,0),('b_first_hearth',A,0),('b_ae_great_weirwood',T,'The Great Weirwood'),('b_ae_empty_hearth','','Empty Hearth')]),
'c_hardhome':(6,[('b_wightward',T,0),('b_storrolds_keep',A,0),('b_ae_screaming_caves','','The Screaming Caves')]),
'c_first_forest':(4,[('b_firsthome',A,0),('b_ae_first_grove',T,'The First Grove'),('b_ae_root_hollow','','Root Hollow')]),
'c_great_ice_river':(4,[('b_icecross',A,0),('b_ae_bonewater',A,'Bonewater'),('b_ae_floe_camp','','Floe Camp')]),
'c_the_west_shelf':(2,[('b_ae_shelf_camp','','Shelf Camp')]),
}
CAMP='ca_ae_small_camp'
def rd(p): return open(p,'rb').read().decode('cp1252').replace('\r\n','\n')
def wr(p,t): open(p,'wb').write(t.replace('\n','\r\n').encode('cp1252'))
arq={}
for p in glob.glob(M+'/history/provinces/*.txt'):
    q=re.search(r'(?m)^\s*title\s*=\s*(c_\w+)',rd(p))
    if q and q[1] in P: arq[q[1]]=p
assert set(arq)==set(P)
lp=M+'/common/landed_titles/westeros_titles.txt';L=rd(lp)
loc=M+'/localisation/00_titles beyond_the_wall.csv';C=rd(loc)
if not C.endswith('\n'): C+='\n'
nc=na=nt=0
for c,(mx,itens) in P.items():
    t=rd(arq[c]);t,n=re.subn(r'(?m)^max_settlements = \d+',"max_settlements = %d"%mx,t);assert n==1,c
    novos=[(b,k) for b,k,_ in itens if k]
    for b,k in novos:
        t=re.sub(r'(?m)^#\s*%s\s*=.*\n'%b,'',t)
        if not re.search(r'(?m)^%s\s*=\s*(castle|temple)'%b,t):
            u=list(re.finditer(r'(?m)^b_\w+ = (?:castle|city|temple)[^\n]*\n',t.split('#History')[0]))[-1].end()
            t=t[:u]+'%s = %s\n'%(b,k)+t[u:]
        if k==A and '%s = %s'%(b,CAMP) not in t:
            t,n=re.subn(r'(?m)^1\.1\.1\s*=\s*\{\n',lambda m:m[0]+'\t%s = %s\n'%(b,CAMP),t,count=1);assert n==1,(c,'1.1.1')
        na+=k==A;nt+=k==T
    wr(arq[c],t)
    m=re.search(r'(?m)^\t\t%s = \{'%c,L);assert m,c
    f=L.index('\n\t\t}',m.end())
    bl=L[m.end():f].rstrip()
    for b,k,nome in itens:
        if not re.search(r'\b%s\b'%b,L):
            bl+='\n\t\t\t%s = {\n\t\t\t}'%b
        if nome and not re.search(r'(?m)^%s;'%b,C): C+=';'.join([b]+[nome]*5)+';;;;;;;;;x\n'
    L=L[:m.end()]+bl+L[f:]
    nc+=1
wr(lp,L)
# predio do acampamento pequeno
K=M+'/common/buildings/castles.txt';t=rd(K)
if CAMP not in t:
    i=t.index('\tca_wildling_barracks = {')
    t=t[:i]+'''\t# AGOT Enhancement: acampamento pequeno alem da Muralha. Metade da tropa; vem do history, ninguem constroi
\t%s = {
\t\tdesc = %s_desc
\t\tpotential = { region = world_beyond_the_wall }
\t\ttrigger = { always = no }
\t\tgold_cost = 0
\t\tbuild_time = 730
\t\tlevy_size = -0.5
\t\tai_creation_factor = 0
\t}

'''%(CAMP,CAMP)+t[i:]
    k='\t\tpotential = {\n';j=t.index(k,t.index('\tca_wildling_barracks = {\n'))+len(k)
    t=t[:j]+'''\t\t\t# AGOT Enhancement: a IA nao arma os acampamentos pequenos; o jogador pode
\t\t\tOR = {
\t\t\t\tFROM = { ai = no }
\t\t\t\tFROMFROM = { NOT = { has_building = %s } }
\t\t\t}
'''%CAMP+t[j:]
    wr(K,t)
for k,v in((CAMP,'Small Camp'),(CAMP+'_desc','A few hide tents and a fire that is never let out. It feeds families, not war bands')):
    if not re.search(r'(?m)^%s;'%k,C): C+=';'.join([k]+[v]*5)+';;;;;;;;;x\n'
wr(loc,C)
lista=[b for c in P.values() for b,k,_ in c[1] if k]
wr(M+'/common/scripted_effects/30_ae_alem.txt','''# Alem da Muralha (AGOT Enhancement): gerado de ferramentas/povoa_alem.py
# ROOT ou THIS: provincia que os Outros tomaram. Os povoados novos somem, para a tropa deles ficar como no AGOT
ae_others_raze_effect = {
\tany_province_holding = {
\t\tlimit = {
\t\t\tis_capital = no
\t\t\thas_holder = yes
\t\t\tOR = {
'''+''.join('\t\t\t\ttitle = %s\n'%b for b in lista)+'''\t\t\t}
\t\t}
\t\tdestroy_settlement = THIS
\t}
}
''')
print('condados',nc,'acampamentos',na,'templos',nt)

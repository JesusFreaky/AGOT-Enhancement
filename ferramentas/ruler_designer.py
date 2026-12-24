"""Ruler Designer: junta os tracos visiveis, em grupos, num arquivo lido primeiro; zera os custos; mostra e esconde tracos.
Uso, na raiz: python -B ferramentas/ruler_designer.py (pode rodar de novo). A ordem dos grupos e a ordem na tela."""
import re,os,struct
T='mod/AGOT Enhancement/common/traits/';NOVO='000_ae_ruler_designer.txt'
IDADE=(1,2,3,5,10,20,30)
G=[
('Partida: somem no segundo dia','ae_rd_more house_customizer '+' '.join('ae_rd_age_%d'%i for i in IDADE)),
('Educacao','amateurish_plotter flamboyant_schemer intricate_webweaver elusive_shadow naive_appeaser underhanded_rogue charismatic_negotiator grey_eminence indulgent_wastrel thrifty_clerk fortune_builder midas_touched misguided_warrior tough_soldier skilled_tactician brilliant_strategist detached_priest martial_cleric scholarly_theologian mastermind_theologian'),
('Personalidade','ambitious content brave craven chaste lustful charitable greedy selfish familyperson cruel kind cynical zealous deceitful honest honorable ruthless diligent slothful envious gluttonous temperate gregarious shy humble proud just arbitrary paranoid trusting patient wroth stubborn authoritative rude fashionable'),
('Infancia','affectionate brooding conscientious curious fussy haughty idolizer indolent playful rowdy timid willful'),
('Estilo de vida','administrator architect astronomer cartographer duelist erudite falconer gamer gardener gladiator hedonist herbologist hunter impaler justiciar linguist metallurgist mystic physician poet scholar schemer seducer seductress socializer strategist theologian time_keeper traveller'),
('Combate e comando','poor_warrior trained_warrior skilled_warrior master_warrior knight berserker viking ravager seaking light_foot_leader heavy_infantry_leader cavalry_leader war_elephant_leader inspiring_leader trickster organizer defensive_leader experimenter flanker narrow_flank_leader aggressive_leader unyielding_leader siege_leader holy_warrior back_seat_leader flat_terrain_leader rough_terrain_leader mountain_terrain_leader desert_terrain_leader jungle_terrain_leader norse_leader tengri_leader baltic_leader finnish_leader slavic_leader west_african_leader zun_leader bon_leader hellenic_leader'),
('Corpo e mente','genius quick shrewd slow dull imbecile strong robust sturdy weak feeble tall dwarf fair ugly groomed uncouth is_fat is_malnourished homosexual lisp stutter harelip hunchback clubfooted inbred the_mark'),
('Saude e cicatrizes','stressed depressed drunkard lunatic possessed fire_obsessed cannibal_trait scarred scarred_mid scarred_high burned greyscale_scarred disfigured_AGOT one_eyed one_handed one_legged blinded maimed crippled'),
('Casa e passado','legit_bastard former_slave liberator valyrian_steel valyrian_armour dragon_egg'),
('Dom, bichos e magia','greensight ae_greenseer ae_skinchanger dog wolf direwolf shadowcat boar brownbear snowbear eagle crow raven sea_lion whale ae_elk ae_mammoth dragon_dreams favored_by_rhoyne favored_by_rhllor chosen_by_rhllor resurrected_by_rhllor immortal'),
('Fe: tolerancia','sympathy_westerosi sympathy_pagans sympathy_drowned_god sympathy_wildling_religion sympathy_essos_group sympathy_ghiscar_rel sympathy_valyrian_rel_group sympathy_sarnor_rel sympathy_qarth_rel sympathy_far_east_group sympathy_ibben_rel sympathy_dothraki_rel_group sympathy_jogos_rel_group sympathy_lhazar_rel_group sympathy_summer_rel_group sympathy_sothoryos_rel_group sympathy_pirate_group'),
]
# estavam na tela e quebram ou somem sozinhos
ESCONDE='dragon_rider child_of_consort adopted tribal_kinslayer bloodthirsty_gods_1 bloodthirsty_gods_2 bloodthirsty_gods_3 master_of_flame logistics_expert levy_coordinator sapper'.split()
NOSSOS={'ae_rd_more':0,**{'ae_rd_age_%d'%i:i for i in IDADE}}
def blocos(s):
    """(nome, inicio, fim) de cada traco, contando chaves fora de comentario"""
    r=[];p=0
    for m in re.finditer(r'(?m)^(\w+)[ \t]*=[ \t]*\{',s):
        if m.start()<p: continue
        i=m.end();d=1
        while d:
            c=s[i]
            if c=='#': i=s.index('\n',i);continue
            d+=(c=='{')-(c=='}');i+=1
        r.append((m[1],m.start(),i));p=i
    return r
le=lambda f:open(T+f,encoding='cp1252',newline='').read().replace('\r\n','\n')
def grava(f,s): open(T+f,'w',encoding='cp1252',newline='').write(s.replace('\n','\r\n'))
CZ=re.compile(r'(?m)^[ \t]*customizer[ \t]*=[ \t]*no[ \t]*(#[^\n]*)?\n|[ \t]*\bcustomizer[ \t]*=[ \t]*no\b')
def main():
    fs=sorted(f for f in os.listdir(T) if f.endswith('.txt'));src={f:le(f) for f in fs};onde={}
    for f in fs:
        for n,a,b in blocos(src[f]): onde[n]=(f,src[f][a:b]) # o ultimo vence, como no jogo
    antes=set(onde)-set(NOSSOS);ordem=[t for _,l in G for t in l.split()]
    assert len(ordem)==len(set(ordem)),[t for t in ordem if ordem.count(t)>1]
    falta=[t for t in ordem if t not in onde and t not in NOSSOS];assert not falta,falta
    vis={n for n,(f,b) in onde.items() if not re.search(r'customizer\s*=\s*no',re.sub(r'#.*','',b))}
    assert not vis-set(ordem)-set(ESCONDE)-set(NOSSOS),('visivel sem grupo',sorted(vis-set(ordem)-set(ESCONDE)))
    o='# Ruler Designer (AGOT Enhancement): gerado por ferramentas/ruler_designer.py. Tracos na ordem da tela.\n# Os valores sao os do AGOT; so mudam a ordem, o custo na tela e quem aparece.\n'
    for g,l in G:
        o+='\n# ==== %s ====\n'%g
        for t in l.split():
            if t in NOSSOS: b='%s = {\n\trandom = no\n\truler_designer_cost = %d\n}'%(t,NOSSOS[t])
            else: b=re.sub(r'(ruler_designer_cost\s*=\s*)-?[\d.]+',r'\g<1>0',CZ.sub('',onde[t][1]))
            o+=b+'\n'
    for f in fs:
        if f==NOVO: continue
        s=src[f]
        for n,a,b in reversed(blocos(s)):
            if n in ordem: s=s[:a]+s[b:].lstrip(' \t').removeprefix('\n') if not s[b:].lstrip(' \t').startswith('#') else s[:a]+s[b:].lstrip(' \t')
            elif n in ESCONDE and not re.search(r'customizer\s*=\s*no',s[a:b]): s=s[:b-1].rstrip('\n')+'\n\tcustomizer = no\n'+s[b-1:]
        if s!=src[f]: grava(f,s)
    grava(NOVO,o)
    dep={n for f in os.listdir(T) if f.endswith('.txt') for n,_,_ in blocos(le(f))}
    assert dep-set(NOSSOS)==antes,(antes-dep,dep-antes);print('tracos',len(dep),'na tela',len(ordem),'entraram',sorted(set(ordem)-vis-set(NOSSOS)),'sairam',sorted(vis&set(ESCONDE)))
main() # as marcas da tela sao desenhadas por ferramentas/icones.py

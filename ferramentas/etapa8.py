"""As quatro escolhas aprovadas em 22/12/2026. Uso: etapa8.py bancos|griffin|espada|contrabando"""
import sys,os,re
import ck2lib as L, edita as X
def t(f,a,b,q=1):
    p=os.path.join(L.MOD,f); s=X.le(p); nl='\r\n' if '\r\n' in s else '\n'; a=a.replace('\n',nl); b=b.replace('\n',nl); assert s.count(a)==q,(f,s.count(a)); X.grava(p,s.replace(a,b))
def bancos(): t('events/bankruptcy_events.txt','\t\t\t\t\t\tcharacter_event = { id = bankruptcy.2397 days = 10 } #check','\t\t\t\t\t\tROOT = { character_event = { id = bankruptcy.2397 days = 10 } } #check')
def griffin():
    p='common/cb_types/zz_special_cb_types.txt'; s=X.le(os.path.join(L.MOD,p)); i=s.index("#reconstruct Griffin's Roost duchy"); n=next(x for x in X.arv(s).anda() if x.k=='d_griffins_roost' and x.a>i); nl='\r\n' if '\r\n' in s else '\n'
    b='''d_griffins_roost = {
					holder_scope = { save_event_target_as = griffins_roost_duke }
					any_de_jure_vassal_title = {
						limit = {
							tier = COUNT
							holder_scope = {
								tier = COUNT
								same_liege = event_target:griffins_roost_duke
							}
						}
						holder_scope = { set_defacto_liege = event_target:griffins_roost_duke }
					}
					clear_event_target = griffins_roost_duke
				}'''.replace('\n',nl)
    s=s[:n.a]+'if = {'+nl+'\t\t\t\t\tlimit = { d_griffins_roost = { has_holder = yes holder_scope = { tier = DUKE } } }'+nl+'\t\t\t\t\t'+b.replace(nl,nl+'\t')+nl+'\t\t\t\t}'+s[n.z:]; X.grava(os.path.join(L.MOD,p),s)
def espada():
    p='common/bloodlines/02_earned_bloodlines.txt'; f=os.path.join(L.MOD,p); s=X.le(f); nl='\r\n' if '\r\n' in s else '\n'
    m='''
%s = { #The Sword of the Gods: defended the Most Devout against the Iron Throne
	religion_head_opinion = 10
	church_opinion = 4
	monthly_character_piety = 0.1
	inheritance = %s
	matrilineal_override = %s
	allow_bastards = no
	active = {
		religion = the_seven
	}
	picture = GFX_bloodlines_symbol_blessed_child
	flags = { created_bloodline sword_of_the_gods_bloodline }
}
'''
    X.grava(f,s.rstrip()+nl+(m%('matilde_bloodline','matrilineal','yes')+m%('matilde_male_bloodline','patrilineal','no')).replace('\n',nl))
    f=os.path.join(L.MOD,'localisation/00_agot_enhancement.csv'); s=X.le(f)
    for k in('matilde_bloodline','matilde_male_bloodline'):
        for c,v in((k,'Blood of [This.GetFirstName], Sword of the Gods'),(k+'_desc','By taking up arms for the Most Devout against the Iron Throne, [This.GetTitledFirstName] bound this line to the Faith of the Seven. The High Septon has named them protectors of the Faith, in perpetuity.')): s+='%s;%s;%s;%s;;%s;;;;;;;;;x\r\n'%(c,v,v,v,v)
    X.grava(f,s)
def contrabando(): t('events/pirate_events.txt','event_target:smuggle_target_province = { NOT = { wealth = 0 } }','event_target:smuggle_target_province = { owner = { NOT = { wealth = 0 } } }')
if __name__=='__main__': globals()[sys.argv[1]]()

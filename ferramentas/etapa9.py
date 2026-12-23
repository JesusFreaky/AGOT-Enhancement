"""Quatro correcoes pequenas, uma por vez: etapa9.py 1|2|3|4"""
import sys,os,re
import ck2lib as L, edita as X
R=lambda f:os.path.join(L.MOD,'events',f)
def tr(f,*ab):
    t=X.le(R(f)); nl='\r\n' if '\r\n' in t else '\n'
    for a,b,n in ab:
        a=a.replace('\n',nl); b=b.replace('\n',nl); assert t.count(a)==n,(f,a[:40],t.count(a)); t=t.replace(a,b)
    X.grava(R(f),t); print('ok',f)
n=sys.argv[1]
if n=='1': tr('on_action_events.txt',('NOT = { is_betrothed = event_target:spouse_to_evaluate }','NOT = { betrothed = { character = event_target:spouse_to_evaluate } }',int(sys.argv[2])))
if n=='2': tr('clash_of_kings_events.txt',('''		spawn_unit = {
			province = closest_to_capital
			leader = FROM
			owner = ROOT 
			home = ROOT
			troops = {
				heavy_infantry = { 2000 2000 }
				light_infantry = { 2000 2000 }
			}
			disband_on_peace = yes
		}
''','''		capital_scope = {
			ROOT = {
				spawn_unit = {
					province = PREV
					leader = FROM
					owner = ROOT 
					home = PREV
					troops = {
						heavy_infantry = { 2000 2000 }
						light_infantry = { 2000 2000 }
					}
					disband_on_peace = yes
				}
			}
		}
''',1))
if n=='3': tr('wildfire_events.txt',('''			limit = { has_character_modifier = building_alchemist_guild }
			save''','''			limit = { has_province_modifier = alchemist_guild }
			save''',1),('''					has_character_modifier = building_alchemist_guild 
					owner''','''					has_province_modifier = alchemist_guild
					owner''',1))
if n=='4': tr('pirate_events.txt',('event_target:smuggle_target_province = { has_regent = yes }','event_target:smuggle_target_province = { owner = { has_regent = yes } }',1))

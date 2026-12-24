"""Segunda leva de sistemas: mesmas checagens de sistemas.py. Uso: sistemas_b.py <chave|tudo> <pasta de saida>"""
import sistemas
sistemas.SYS.clear(); sistemas.SYS.update({
 'casamento':(r'^(married_life|wedding|widowed|polygamy|family_events|lovers)',r'^zzz',r'marr|betroth|wedding|spouse|concubin|divorc'),
 'mercenarios':(r'^(ze_mercenary|hl_mercenary|household_guard|hedge_knights)',r'(mercenary|household_guard)',r'merc|hedge|household|company'),
 'festas':(r'^(feast_events|roi_hunting|hunting|cyvasse)',r'^zzz',r'feast|hunt|cyvasse|ball'),
 'epidemias':(r'^(rip_(epidemic|outbreak|physician|treatment|symptom|hospital|seclusion|prosperity)|HFP_health|health)',r'(rip_various|hospital)',r'epidem|seclusion|physician|treat|quarant'),
 'bancos':(r'^(bankruptcy|ze_war_chest)',r'(loan|war_chest)',r'loan|bank|debt|borrow'),
 'conselho':(r'^(councillor|job_|council_plot|ze_councillor|ze_favor|regency)',r'(council|favor|regency)',r'council|favor|hand_of|regent'),
})
if __name__=='__main__': sistemas.main()

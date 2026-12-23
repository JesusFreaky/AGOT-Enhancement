"""Decisoes de 22/12/2026: dono da terra dos gigantes em 8300 e recusa do marechal. Uso: etapa4.py gigantes|marechal"""
import sys, os, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edita as X, ck2lib as L
def tr(p, *ts):
    t = X.le(os.path.join(L.MOD, p)); nl = '\r\n' if '\r\n' in t else '\n'
    t = t.replace('\r\n', '\n')
    for a, b in ts:
        assert t.count(a) == 1, (p, t.count(a), a[:80]); t = t.replace(a, b)
    X.grava(os.path.join(L.MOD, p), t.replace('\n', nl))
if sys.argv[1] == 'gigantes':
    for f in ('c_giants', 'd_giants'):
        p = 'history/titles/%s.txt' % f; q = os.path.join(L.MOD, p); t = X.le(q)
        i = t.index('}')+1; X.grava(q, t[:i]+'\r\n8299.11.11={\r\n\tholder=157014 #Wun Wun, after Mag\r\n}'+t[i:])
    tr('history/characters/btw.txt', ('\t8300.2.10 = {employer=174345} #Tormund Giantsbane\n', '\t#8300.2.10 = {employer=174345} #Tormund Giantsbane (leads the giants from 8299.11.11)\n'),
       ('\t8300.4.29 = {employer=1002059}\t#Jon Snow\n', '\t#8300.4.29 = {employer=1002059}\t#Jon Snow\n'))
else:
    p = 'events/dragon_events.txt'; q = os.path.join(L.MOD, p); t = X.le(q); nl = '\r\n' if '\r\n' in t else '\n'
    r = X.arv(t); ed = []
    ev = {n.g('id').v: n for n in r.v if n.b() and n.g('id')}
    # dragon.19 e um evento de personagem: owner nao e um escopo dele
    k = [n for n in ev['dragon.19'].anda() if n.k == 'owner']
    ed += [(n.a, n.a+5, 'ROOT') for n in k]
    m = [n for n in r.v if n.b() and any(y.k == 'character_event' and y.g('id') and y.g('id').v == 'dragon.2398' for x in n.v if x.b() for y in x.anda())]
    c = [y for n in m for x in n.anda() if x.k == 'job_marshal' for y in x.v if y.k == 'character_event']
    ed += [(y.g('id').va, y.g('id').z, 'dragon.2397') for y in c]
    B = [o for o in ev['dragon.2397'].v if o.k == 'option']
    ed.append((B[0].g('name').z, B[0].g('name').z, '\n\t\tai_chance = {\n\t\t\tfactor = 9\n\t\t\tmodifier = {\n\t\t\t\tfactor = 5\n\t\t\t\tcan_use_dragon_abilities_trigger = yes\n\t\t\t}\n\t\t\tmodifier = {\n\t\t\t\tfactor = 3\n\t\t\t\ttrait = brave\n\t\t\t}\n\t\t}'.replace('\n', nl)))
    novo = '''option = { #refuse
		name = EVTOPTBdragon.2399
		ai_chance = {
			factor = 1
			modifier = {
				factor = 5
				trait = craven
			}
			modifier = {
				factor = 3
				NOT = { opinion = { who = event_target:commanding_liege value = 0 } }
			}
		}
		prestige = -100
		remove_title = job_marshal
		event_target:commanding_liege = {
			opinion = { who = ROOT modifier = opinion_refused_order }
			character_event = { id = dragon.2396 }
		}
	}'''.replace('\n', nl)
    ed.append((B[1].a, B[1].z, novo))
    e = ev['dragon.2397']; ed.append((e.z, e.z, '''
character_event = { #liege learns that the marshal refused
	id = dragon.2396
	desc = "EVTDESCdragon.2396"
	picture = "GFX_evt_dragon_angry"

	is_triggered_only = yes

	option = {
		name = OK
	}
}'''.replace('\n', nl)))
    # a marca capture_dragon ficava ligada depois da derrota ou se o dragao ja morreu
    for o in [n for n in r.v if n.b() for n in n.anda() if n.k == 'option' and n.g('name') and n.g('name').v in ('LOST', 'NO DRAGON')]:
        if o.g('name').v == 'LOST':
            x = [i for i in o.anda() if i.k == 'if' and any(y.k == 'character_event' and y.g('id') and y.g('id').v == 'dragon.89' for y in i.v)]
            for i in x: ed.append((i.z-1, i.z-1, '\tclr_character_flag = capture_dragon'+nl+'\t\t\t'))
        else:
            for y in [y for y in o.anda() if y.k == 'clr_character_flag' and y.v == 'skip_battle_dragon']: ed.append((y.z, y.z, nl+'\t\t\tclr_character_flag = capture_dragon'))
    print('owner', len(k), 'chamadas', len(c), 'edicoes', len(ed)); X.grava(q, X.aplica(t, ed))
    q = [os.path.join(d, f) for d, _, fs in os.walk(os.path.join(L.MOD, 'localisation')) for f in fs if f.endswith('.csv')]
    n = 0
    for f in q:
        a = X.le(f); b = re.sub(r'(?m)^(EVTOPTAdragon\.2399;.*)\[From\.PrimaryTitle', r'\1[commanding_liege.PrimaryTitle', a)
        if a != b: n += 1; X.grava(f, b)
    f = os.path.join(L.MOD, 'localisation', 'AGOT_Enhancement.csv'); a = X.le(f); s = '\r\n' if '\r\n' in a else '\n'
    X.grava(f, a.rstrip('\r\n')+s+'EVTDESCdragon.2396;[From.GetTitledFirstNameWithDynasty] has refused to face the wild dragon and has laid down the office of marshal. The beast still roams free.;;;;;;;;;;;;;x'+s)
    print('texto ajustado em', n)

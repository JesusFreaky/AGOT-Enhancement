"""Simula as cadeias de 8299 e 8300 so com escolhas da IA. Os pesos copiam os eventos; mudou o evento, mude aqui.
Nao conta mortes, guerras e viagens fora das cadeias, entao da a ordem de grandeza, nao a previsao de uma partida.
Uso: python -B simula_cadeias.py [partidas]"""
import random, sys, heapq
from collections import Counter, defaultdict
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
R = random.random

def esc(**o):
    t = R() * sum(o.values())
    for k, v in o.items():
        t -= v
        if t < 0: return k
    return k

class P:
    def __init__(s, ini): s.ini, s.fila, s.n, s.jan, s.f = ini, [], 0, [], set()
    def em(s, d, fn, *a): s.n += 1; heapq.heappush(s.fila, (s.hoje + d, s.n, fn, a))
    def j(s, quem): s.jan.append((s.hoje, quem))
    def ocupa(s, q): s.__dict__.setdefault('oc', {})[q] = s.hoje          # marca ae_busy
    def roda(s):
        while s.fila:
            s.hoje, _, fn, a = heapq.heappop(s.fila); fn(s, *a)
        return s
    hoje = 0

# ---------- Casamento Vermelho
def rw500(p):
    p.j('Robb')
    if esc(cumpre=5, jeyne=80, livre=15) != 'cumpre': p.em(20, rw70)       # no AGOT, um terco cada
def rw70(p):
    p.j('Walder'); e = esc(tywin=65 * 1.3 * 5, casa=25, rancor=10)
    if e == 'tywin': p.em(5, rw71)
    if e == 'casa': p.em(5, rw78, False, False)
def rw71(p):
    p.j('Tywin')
    if esc(sim=80 * 1.5 * 3, nao=20) == 'nao': return p.em(5, rw73)
    p.em(5, rw74)
def rw73(p):
    p.j('Walder')
    if esc(a=60, b=40) == 'a': p.em(5, rw78, False, False)
def rw74(p):
    p.j('Roose'); e = esc(sim=60 * 2, nao=30, avisa=10)
    if e == 'sim': p.f.add('roose'); p.em(5, rw75)
    else:
        if e == 'avisa': p.f.add('avisado'); p.em(3, lambda q: q.j('Robb'))
        p.em(5, rw76)
def rw75(p): p.j('Tywin'); p.em(3, rw77)
def rw76(p): p.j('Tywin'); p.em(3, rw72)
def rw77(p): p.j('Walder'); p.em(1, rw72)
def rw72(p): p.j('Walder'); p.em(5, rw78, esc(a=95 * 3, b=5) == 'a', False)
def rw78(p, trap, _):
    p.j('Robb'); av = 'avisado' in p.f
    e = esc(fe=0 if av else 85, guarda=10 * (.4 if av else 1), nao=4 * 1.5 * (3 if av else 1))
    if e != 'nao': p.em(25, rw84 if trap else rw82, trap, e == 'guarda')
def rw84(p, trap, g):
    p.j('Walder')
    p.em(1, rw82, esc(a=90 * 4 * (.6 if g else 1), b=10) == 'a', g)
def rw82(p, trap, g):
    p.j('Robb'); av = 3 if 'avisado' in p.f else 1; e = esc(fica=92, guarda=6 * av, vai=2 * av)
    if e == 'vai': return
    p.em(1, rw80 if trap else (lambda q, *_: q.j('Robb')), trap, g or e == 'guarda')
def rw80(p, _, g):
    p.j('Robb')
    if esc(luta=95, rende=5) == 'rende': p.f.add('robb_preso')
    elif R() < (.55 if g else .20): return p.em(1, lambda q: [q.j(x) for x in ('Walder', 'Tywin', 'Roose')])
    else: p.f.add('robb_morto')
    p.em(1, lambda q: [q.j(x) for x in ('Walder', 'Tywin', 'Roose')])
    if 'roose' in p.f: p.f.add('bolton_norte'); p.em(65, nr1)

# ---------- Casamento Roxo
def pw20(p):
    p.j('Mace')
    if esc(sim=80, neutro=15) == 'sim': p.em(1, pw21)
def pw21(p):
    p.j('Trono')
    if R() < .95: p.em(200 + 60 * R(), pw600)
def pw600(p):
    p.f.add('roxo_festa'); p.j('Trono'); e = esc(anoes=75 * 1.5, honra=10, prova=8 * 2); p.em(15, pw601, e)
def pw601(p, e):
    a = 60 * 2.2 * 1.5 * {'anoes': 1.2, 'honra': .4, 'prova': .7}[e]
    p.em(15, pw603 if esc(v=a, n=35 * .4) == 'v' else (lambda q, _: q.j('Trono')), e)
def pw603(p, e):
    p.j('Trono'); c = esc(bebe=40, copeiro=75, larga=2)
    if c != 'larga' and R() < (.35 if e == 'prova' else .88):
        p.f.add('joffrey_morto'); p.em(3, pw606); p.em(40, pw616)
    else: p.em(1, pw605)
def pw605(p):
    p.j('Trono'); e = esc(tyrion=70, tyrell=15, nada=15)
    if e == 'tyrion': p.em(5, pw607)
    if e == 'tyrell': p.em(5, lambda q: q.j('Mace'))
def pw606(p):
    e = esc(tyrion=135, tyrell=5, nada=5)
    if e == 'tyrion': p.em(5, pw607)
    if e == 'tyrell': p.f.add('tyrell_acusado'); p.em(5, lambda q: q.j('Mace'))
def pw607(p):
    p.j('Tywin')
    if esc(julga=75, muralha=20, solta=5) == 'julga' and esc(combate=112.5, confessa=12.5) == 'combate': p.em(19, pw609)
def pw609(p):
    p.j('Doran')
    if esc(sim=85 * .6, nao=15) == 'nao': return p.em(7, pw611)
    p.em(10, pw610)
def pw610(p):
    x = R()
    if x < .30: return p.em(1, lambda q: q.j('Tywin'))
    p.f.add('oberyn_morto'); p.em(5, pw613); p.em(1, pw611)
def pw611(p):
    p.j('Tywin')
    if esc(morte=75, muralha=20, cela=5) == 'morte': p.em(7, pw617)
def pw617(p):
    e = esc(tywin=55, foge=25, nada=20)
    if e == 'nada': return
    if e == 'tywin': p.f.add('tywin_morto')
    p.em(2, lambda q: q.j('Trono'))
def pw613(p):
    p.j('Doran'); e = esc(justica=60, luto=45, rompe=3)
    if e == 'justica': p.em(7, lambda q: (q.j('Trono'), R() < .25 and q.f.add('dorne_contra')))
    if e == 'rompe': p.f.add('dorne_contra')
    else: p.em(60, dp1)
def pw616(p):
    if 'tyrell_acusado' in p.f: return
    p.j('Mace')
    if R() < .85: p.em(150, qt1)

# ---------- Norte
def nr1(p):
    p.j('Roose'); m = esc(medo=21, refem=45, prata=20); p.f.add('nr_' + m)
    p.em(15, nr2, m); p.em(240 + 60 * R(), nr8)
    if p.ini == 8300: p.em(45, nr5); p.em(120, nr19)
def nr2(p, m):
    p.j('Manderly'); e = esc(jura=20 * (2 if m == 'prata' else 1), finge=105, recusa=3 * (.3 if m == 'refem' else 1))
    if e == 'finge' and p.ini == 8300: p.em(20, nr18)
    if e == 'finge': p.em(45, nr4 if p.ini == 8300 else nr3); p.em(240 + 60 * R(), nr12)
    if e == 'recusa': p.em(20, nr12)
def nr18(p): p.j('Manderly'); p.f.update({'davos_parte'} if R() < .85 else ())
def nr19(p): # espera a guerra do Stannis acabar, ate 8303
    if 'guerra' in p.f or 'jon_morto' in p.f or p.hoje > 1035: return
    if p.hoje < p.stannis or p.hoje < getattr(p, 'dmot', -999) + 150: return p.em(120, nr19)
    p.j('Howland')
    if R() < .8: p.f.add('testamento'); p.em(15, nr21)
def nr21(p):
    p.j('Jon')
    if R() < .15: jonsai(p)
def nr3(p):
    p.j('Manderly')
    if R() < .8: p.em(30, nr4)
def nr4(p):
    p.j('Roose')
    if esc(acusa=15, prata=30, nada=45) == 'acusa': p.em(5, nr12)
def nr5(p):
    p.j('Ramsay'); e = esc(cruel=105, guarda=20, honra=2)
    if R() < {'cruel': .7, 'guarda': .25, 'honra': 0}[e]: p.em(61 + 30 * R(), nr7)
def nr7(p):
    p.j('Ramsay')
    if esc(caes=67.5, carta=71.5) == 'carta': p.em(10, jw1, True)
def nr8(p):
    if 'guerra' in p.f and p.f & {'stark_vence'}: return
    p.j('Roose'); e = esc(ramsay=50, walda=25, vigia=37.5); p.em(30, nr9, e)
def nr9(p, e):
    p.j('Ramsay')
    if esc(mata=45 * (2 if e == 'walda' else 1), espera=60) == 'espera': return
    if R() < (.4 if e == 'vigia' else .8): p.f.add('roose_morto_ramsay'); p.em(61, nr12)
    else: p.em(1, lambda q: q.j('Roose'))
def nr12(p):
    if 'guerra' in p.f: return
    p.j('Manderly'); m = [x for x in ('medo', 'refem', 'prata') if 'nr_' + x in p.f][0]
    a = 60 * {'medo': 1.5, 'refem': .5, 'prata': .6}[m] * (2 if 'roose_morto_ramsay' in p.f else 1)
    if 'jon_quer_o_norte' in p.f: a *= 5
    if esc(sim=a, nao=40) == 'sim': p.f.add('guerra'); p.em(13, nrguerra)
def nrguerra(p):
    m = [x for x in ('medo', 'refem', 'prata') if 'nr_' + x in p.f][0]
    c = 45 * {'medo': 1.4, 'refem': .6, 'prata': .5}[m] * (1.5 if 'roose_morto_ramsay' in p.f else 1)
    lados = sum(R() < c / (c + 55) for _ in range(7)); p.f.add('lados%d' % lados)
    # HIPOTESE, nao vem do jogo: cada senhor que muda de lado pesa igual, e Porto Branco vale por dois
    if R() < (2 + lados) / 11: p.f.add('stark_vence')

# ---------- Motim (Melisandre: chance de estar na Muralha e hipotese)
MEL = .85
def affc(p):
    v = 0
    for op in ((1, 2, -1), (-2, 2, 1), (-2, -2, 1), (-3, -2, -1, 1), (-1, -2, 2, -1)): p.j('Jon'); v += random.choice(op)
    p.lea = v; p.j('Jon')
def jw1(p, carta):
    if 'motim' in p.f: return
    p.f.add('motim'); p.dmot = p.hoje; p.j('Jon'); d = 3 - 2 * (p.lea >= 1) + 2 * (p.lea < -3)
    if esc(age=60 if carta else 90, nao=40) == 'age': d += 3 if carta else 2
    else: d -= 2
    p.em(20, jw2, d)
def jw2(p, d):
    p.j('Jon'); g = esc(sim=35, nao=65) == 'sim'; p.em(20, jw3, d - g, g)
def jw3(p, d, g):
    p.j('Jon'); e = esc(cede=25, prende=7.5, segue=78)
    d += {'cede': -4, 'prende': random.choice((-3, 2)), 'segue': 1}[e]
    if R() < (.85 if d >= 6 else .65 if d >= 4 else .35 if d >= 1 else .05): p.em(24 + 10 * R(), jw5, g)
def jw5(p, g):
    p.f.add('punhais'); p.j('Jon'); o = {'luta': 50, 'fantasma': 50}
    if p.lea >= 1: o['leais'] = 70
    e = esc(**o)
    if R() < {'luta': .7 if g else .35, 'leais': .75, 'fantasma': .5}[e]: return p.em(2, lambda q: q.j('Jon'))
    p.f.add('jon_cai')
    if R() < MEL: p.f.add('jon_volta'); p.em(1, lambda q: q.j('Jon')); p.em(7, lambda q: q.j('Jon')); p.em(50, jw12)
    else: p.f.add('jon_morto')
def jw12(p):
    p.j('Jon')
    if 'testamento' in p.f and 'guerra' not in p.f and p.hoje > p.stannis and esc(d=40, resto=100) == 'd': jonsai(p)
def jonsai(p): p.f.add('jon_quer_o_norte'); p.em(10, nr12)

# ---------- Cersei
def qt1(p):
    p.j('Cersei'); t = p.ini == 8299 and 'tywin_morto' not in p.f
    e = esc(denuncia=65 * (.4 if t else 1) * (1.3 if p.ini == 8300 else 1), paz=15 * (3 if t else 1), corta=20)
    if e == 'denuncia': p.em(15, qt2)
    if e == 'corta': p.em(45, qt4, False, 1)
def qt2(p):
    p.j('Septao')
    if R() < .85: p.f.add('margaery_presa'); p.em(5, qt3); p.em(45, qt4, True, None)
def qt3(p):
    p.j('Mace'); p.camp = esc(marcha=58.5, paga=35, confia=15, rompe=5)
def qt4(p, presa, _):
    p.j('Septao'); c = getattr(p, 'camp', '') if presa else ''
    e = esc(chama=50 * {'marcha': 1.5, 'paga': 2}.get(c, 1), encerra=25, condena=(15 * (.3 if c in ('marcha', 'paga') else 1)) if presa else 0)
    if e == 'chama': p.em(7, qt5)
    if e == 'condena': p.f.add('margaery_condenada'); p.em(5, lambda q: q.j('Mace'))
def qt5(p):
    p.j('Cersei'); e = esc(vai=84.5, recusa=32.5, foge=10 if p.ini == 8300 or 'tywin_morto' in p.f else 0)
    if e == 'recusa': p.em(15, qt12)
    if e == 'vai': p.f.add('cersei_presa'); p.em(3, qt6)
def qt6(p):
    p.j('Trono' if p.ini == 8300 or 'tywin_morto' in p.f else 'Tywin'); e = esc(fe=60, prata=30, forca=3)
    if e == 'fe': p.em(22, qt7)
    else: p.em(15, qt12)
def qt7(p):
    p.j('Cersei'); q = p.ini == 8300; e = esc(caminha=55, combate=30 * (1.5 if q else 1), septoes=15)
    if e == 'caminha' or R() < {'combate': .75 if q else .45, 'septoes': .3}[e]: return p.em(15, qt12)
    p.em(3, qt8)
def qt8(p):
    p.j('Septao'); e = esc(caminha=45, cela=45, morte=10)
    if e == 'morte': p.f.add('cersei_morta')
    if e == 'cela': p.f.add('cersei_cela')
    if e == 'caminha': p.em(15, qt12)
def qt12(p):
    s = False
    if p.ini == 8300: p.j('Cersei'); s = esc(tira=75, guarda=37.5) == 'guarda'
    p.em(20 if p.ini == 8300 else 0, qt9, s)
def qt9(p, s):
    p.j('Cersei')
    if esc(engole=55, desarma=35, fogo=10 if s else 0) != 'fogo': return
    p.em(10, qt10)
def qt10(p):
    p.j('Septao')
    if R() < .5 and R() < .7: return p.em(3, qt8)
    p.f.add('septo_explode'); p.em(3, qt11)
def qt11(p):
    p.j('Cersei'); p.em(7, lambda q: q.j('Cersei')); p.em(10, qt16); p.em(20, qt17); p.em(35, qt18)
def qt16(p):
    p.j('Mace'); e = esc(sai=50 * 1.5, exige=45, fica=5)
    if e == 'sai': p.f.add('campina_sai')
    if e == 'exige': p.f.add('campina_exige')
def qt17(p):
    p.j('Septao')
    if esc(nega=60, exige=30, reza=10) == 'exige': p.f.add('fe_exige')
def qt18(p):
    p.j('Trono'); c = 'campina_exige' in p.f
    e = esc(protege=50 * (.5 if c else 1) * (.7 if 'fe_exige' in p.f else 1), exila=30, prende=20 * (2 if c else 1)); p.f.add('rei_' + e)
    if e == 'protege' and c: p.f.add('campina_sai')

# ---------- Dorne
def dp1(p):
    p.ocupa('Doran'); p.j('Doran'); e = esc(impede=30, espera=84.5, coroa=1); p.em({'impede': 25, 'espera': 15, 'coroa': 30}[e], {'impede': dp3, 'espera': dp2, 'coroa': dp6}[e])
    if e == 'coroa': p.f.add('dorne_contra'); p.em(75, dp9)
def dp2(p):
    p.j('Doran'); p.em(30, dp3)
    if R() < .5: p.em(15, dp4)
def dp3(p):
    p.ocupa('Doran'); p.j('Doran'); p.em(30, dp6); p.em(75, dp9)
    if p.ini == 8300: p.em(15, dp4)
def dp4(p):
    p.j('Trono'); e = esc(volta=50, cabeca=30, cala=20)
    if e == 'volta': p.em(10, lambda q: q.j('Doran'))
    if e == 'cabeca': p.em(10, dp7)
def dp7(p):
    p.j('Doran')
    if R() < .75: p.em(35, lambda q: q.j('Doran'))
def dp6(p):
    p.j('Doran')
    if esc(tarefa=70, tranca=52, lancas=3) == 'lancas': p.f.add('dorne_contra')
def dp9(p):
    if 'dorne_com_aegon' in p.f: return
    p.j('Doran'); e = esc(dragao=71.5, paz=25, agora=7, nada=5)
    if e == 'agora': p.f.add('dorne_contra')
    if e == 'paz': p.em(10, lambda q: q.j('Trono'))

# ---------- Jovem Griff
LIVRE = .8       # HIPOTESE: a cada conferencia, a Companhia esta livre e Daenerys ja escolheu o caminho
def yg1(p):
    if 'yg_terra' in p.f or p.hoje > 1760: return
    if 'yg_recusa' in p.f or R() > LIVRE: return p.em(45, yg1)
    p.j('Harry'); e = esc(oeste=70, espera=0 if 'yg_esperou' in p.f else 25, recusa=5)
    if e == 'oeste': p.em(10, yg3); p.em(45, yg4)
    if e == 'espera': p.f.add('yg_esperou'); p.em(150, yg1)
    if e == 'recusa': p.f.add('yg_recusa')
def yg3(p):
    p.ocupa('Trono'); p.j('Trono')
    if esc(nada=60, ouro=0 if 'yg_ouro' in p.f else 15, vigia=25) == 'ouro':
        p.f.add('yg_ouro')
        if R() < .35: p.f.add('yg_comprado')
def yg4(p):
    if 'yg_comprado' in p.f and 'yg_atraso' not in p.f: p.f.add('yg_atraso'); return p.em(180, yg1)
    if R() > LIVRE: return p.em(15, yg1)
    p.f.add('desembarca_%d' % (8299 + (p.hoje + 62) // 365)); p.em(20, yg5)
def yg5(p):
    p.f.add('yg_terra'); q = p.ini == 8300
    p.em(15, yg6); p.em(20, yg10); p.em(105, lambda x: x.j('Aegon')); p.em(130 if q else 40, yg12)
    # HIPOTESE: em 8300 a guerra contra o Trono so vem se Stannis perder, em 40% das partidas
    if not q: p.em(210, yg17)
    elif R() < .4: p.em(300 + 400 * R(), yg17)
    if q: p.em(145, yg13)
def yg6(p):
    e = esc(esconde=70, conta=15, corta=15)
    if e == 'corta' and R() < .4: return p.f.add('connington_curado')
    if e != 'conta': p.em(40, lambda x: x.j('Aegon'))
    p.em(540 + 180 * R(), lambda x: (x.j('Aegon'), x.f.add('connington_morre')))
def yg10(p):
    p.j('Trono'); e = esc(campina=40, pantomima=30, ignora=30)
    if e == 'campina': p.em(10, yg11)
    if e == 'pantomima': p.f.add('yg_pantomima')
def yg11(p):
    p.ocupa('Mace'); p.j('Mace'); p.yg = esc(marcha=45, espera=40, carta=30 if 'margaery_presa' in p.f else 10)
def yg12(p):
    if 'dorne_contra' in p.f: return
    p.ocupa('Doran'); p.j('Doran'); m = 'yg_pantomima' in p.f; e = esc(arianne=60, provas=45 * (1.5 if m else 1), lancas=1, trono=5)
    if e == 'arianne': p.em(30, yg_ari)
    if e == 'lancas': p.f.update(('dorne_com_aegon', 'dorne_contra'))
def yg_ari(p):
    p.j('Doran')
    if R() < (lambda s: s / (s + 50))(50 * 1.2 * (.7 if 'yg_pantomima' in p.f else 1)): p.f.update(('dorne_com_aegon', 'dorne_contra'))
def yg13(p):
    p.j('Trono'); e = esc(guarda=20, trabalha=65, rochedo=15)
    if e != 'rochedo': p.em(20, yg14, e == 'guarda')
def yg14(p, g):
    p.j('Aegon'); s = R() < .55; x = (85 if s else 30) * (.3 if g else 1)
    if R() < x / (x + (15 if s else 70)): p.f.add('kevan_morto')
    if s or 'kevan_morto' in p.f: p.em(5, lambda q: q.j('Trono'))
def yg17(p):
    if 'campina_sai' in p.f: return
    p.j('Mace'); m = 'margaery_presa' in p.f; c = getattr(p, 'yg', '')
    e = esc(rei=60 * (1.5 if c == 'marcha' else 1) * (.4 if m else 1), demora=30 * (1.7 if getattr(p, 'e', set()) & {'frota', 'homens'} else 1), dragao=10 * (3 if c == 'carta' else 1) * (3 if m else 1) * (.3 if c == 'marcha' else 1))
    p.f.add('campina_' + {'rei': 'com_o_rei', 'demora': 'demora', 'dragao': 'com_aegon'}[e])

# ---------- Sansa no Vale (so 8300)
def va1(p):
    p.j('Mindinho'); e = esc(ano=45, lyn=45, entrega=10); p.v = set()
    if e == 'lyn': p.v.add('pago')
    if e == 'entrega': p.v.add('salvo')
    for d, f in ((35, va2), (75, va3), (120, va4), (175, va5), (215, va6), (290, va8)): p.em(d, f)
def va2(p): p.j('Sansa'); p.v.add(esc(licao=50, livro=25, menino=25))
def va3(p):
    if 'salvo' in p.v: return
    p.j('Mindinho'); e = esc(dose=55, para=25, troca=20)
    if e != 'para': p.v.add('dose')
    if e == 'troca': p.v.add('meistre')
def va4(p):
    p.j('Yohn'); e = esc(conta=50, vende=25, lyn=25)
    if e == 'conta': p.v.add('grao')
    if e == 'lyn' and 'pago' in p.v and R() < .6: p.v.add('lyn')
def va5(p):
    p.j('Sansa'); e = esc(conta=30 * (2 if p.v >= {'menino', 'dose'} else 1), usa=40 if p.v & {'licao', 'livro'} else 0, cala=30)
    if e == 'conta': p.v.add('verdade')
    if e == 'usa': p.v.add('grao' if 'livro' in p.v else 'mao')
def va6(p):
    x = 12 * (4 if 'dose' in p.v else 1) * (.3 if 'salvo' in p.v else 1) * (.6 if 'menino' in p.v else 1)
    if R() < x / (x + 88): p.v.add('morto'); p.f.add('robert_arryn_morre'); p.em(5, va7)
def va7(p):
    p.j('Yohn')
    if R() < .65 and 'dose' in p.v and R() < .7: p.v.add('meistre')
def va8(p):
    p.j('Yohn'); a = 20
    for k, m in (('grao', 2), ('meistre', 2), ('lyn', 2), ('verdade', 3)): a *= m if k in p.v else 1
    e = esc(acusa=a, acordo=25, nada=30)
    if e == 'acusa': p.f.add('mindinho_acusado'); p.em(5, va9)
def va9(p):
    p.j('Mindinho'); e = esc(fala=60, paga=20, foge=20)
    if e == 'foge': p.f.add('mindinho_foge'); return p.em(5, va12)
    x = 15
    for k, m in (('grao', 1.8), ('meistre', 1.8), ('lyn', 1.8), ('verdade', 2.5), ('morto', 1.5), ('mao', 2)): x *= m if k in p.v else 1
    if e == 'fala' and R() < x / (x + 50): p.f.add('mindinho_cai'); p.j('Yohn'); return p.em(5, va12)
    p.f.add('mindinho_vence'); p.em(3, va11)
def va11(p):
    p.j('Sansa')
    if esc(foge=30 * (2 if 'verdade' in p.v else 1), fica=70) == 'fica': return
    x = 40 * (3 if 'brienne_procura' in p.f else 1)
    if R() < x / (x + 60): p.em(5, va12)
def va12(p):
    p.j('Sansa'); p.f.add('sansa_livre')
    if R() < .65: p.f.add('sansa_revelada')

# ---------- Coracao de Pedra (so 8300)
def ls1(p):
    p.j('Pedra'); e = esc(todos=65, so_culpados=25, resgate=10); p.c = {'cruel'} if e == 'todos' else {'piedade'} if e == 'so_culpados' else set()
    p.em(20, ls2); p.em(45, ls3); p.em(230, ls10)
def ls2(p): p.j('Walder'); p.c.add(esc(patrulha=40, represalia=40, nada=20))
def ls3(p):
    p.j('Pedra'); m = 'piedade' in p.c; e = esc(espada=65 * (1.3 if 'cruel' in p.c else 1), fala=20 * (2 if m else 1), corda=15 * (.3 if m else 1))
    if e == 'espada': p.em(2, ls4)
    if e == 'fala': p.f.add('brienne_procura')
    if e == 'corda': p.f.add('brienne_morta'); p.c.add('cruel')
def ls4(p):
    e = esc(jura=50, avisa=35, recusa=15)
    if e == 'recusa':
        x = 50 * (.5 if 'piedade' in p.c else 1)
        return p.f.add('brienne_morta' if R() < x / (x + 50) else 'brienne_procura')
    if e == 'avisa': p.c.add('avisa')
    p.em(28, ls5)
def ls5(p):
    p.j('Jaime'); a = 'avisa' in p.c; e = esc(so=65 * (.5 if a else 1), homens=15, pergunta=20 * (2 if a else 1))
    if e == 'homens': p.c.discard('piedade'); return p.c.add('cruel')
    if e == 'pergunta': p.c.add('entrou')
    p.em(5, ls6)
def ls6(p): p.j('Jaime'); p.em(1, ls7, esc(aerys=40, frey=35, combate=25))
def ls7(p, d):
    p.j('Pedra'); e = esc(corda=45 * (1.5 if 'cruel' in p.c else 1) * (.5 if 'piedade' in p.c else 1) * (.6 if 'entrou' in p.c else 1), jura=35 * (1.5 if d != 'combate' else 1), luta=10 * (5 if d == 'combate' else 1))
    p.em(10, lambda q: q.j('Trono'))
    if e == 'corda': p.c.add('cruel'); return p.f.add('jaime_morto')
    if e == 'luta' and R() > .65: return p.f.update(('jaime_morto', 'brienne_morta'))
    p.f.add('brienne_procura'); p.em(5, ls9)
def ls9(p):
    p.j('Jaime')
    if R() < .65: p.f.add('jaime_cumpre')
def ls10(p):
    p.j('Pedra'); m = 'piedade' in p.c; e = esc(teto=35 * (2 if 'cruel' in p.c else 1) * (.4 if m else 1), estrada=45, chega=10 * (3 if m else 1))
    p.em(5, ls11, e); p.em(60, ls13, m)
def ls11(p, e):
    p.j('Walder'); w = esc(revista=30 * (2 if 'patrulha' in p.c else 1), toca=60, adia=10)
    if w != 'adia': p.em(5, ls12, e, w == 'revista')
def ls12(p, e, w):
    p.j('Walder'); r = 1.3 if 'represalia' in p.c else 1
    x = 70 * (.4 if w else 1) * r * (1.5 if 'jaime_cumpre' in p.f else 1) if e == 'teto' else 60 * (.5 if 'patrulha' in p.c else 1) * r
    if e == 'teto' and R() < x / (x + 30): p.f.add('freys_no_casamento')
    if e == 'estrada' and R() < x / (x + 40): p.f.add('freys_na_estrada')
def ls13(p, m):
    p.j('Pedra'); b = 25 * (2 if m else 1) * (1.5 if 'sansa_revelada' in p.f else 1)
    if R() < b / (b + 60 * (.6 if m else 1)): p.f.add('pedra_descansa')

# ---------- Euron e Vilavelha
def clash90(p): # AGOT: um terco cada; so a morte do Balon abre a assembleia
    if R() < 1 / 3: p.f.add('balon_morto'); p.em(6, ce1)
def ce1(p):
    p.j('Rei das Ilhas')
    if R() > .85: return p.f.add('assembleia_recusada')
    # HIPOTESE: quem herda de Balon na eleicao do AGOT e Asha, Victarion, Euron ou outro, um quarto cada
    p.sentado = random.choice(('euron', 'asha', 'victarion', 'outro')); p.e = set(); p.em(10, ce2)
def ce2(p):
    p.j('Euron'); h = esc(tripulante=60, ele=10, arcas=30); a = esc(paz=55, tio=30, cala=15); p.j('Asha')
    v = esc(antigo=65, mao=30 if a == 'tio' else 0, cala=10); p.j('Victarion')
    s = lambda q: 1.2 if p.sentado == q else 1
    k = esc(euron=40 * {'tripulante': 1.5, 'ele': 2, 'arcas': 1.2}[h] * s('euron'),
            asha=0 if a == 'cala' else 20 * (1.3 if a == 'paz' else 1) * (2.5 if v == 'mao' else 1) * s('asha'),
            victarion=25 * s('victarion') if v == 'antigo' else 0, outro=15 if p.sentado == 'outro' else 0)
    p.f.add('rei_ilhas_' + k); p.em(15, ce6, k)
def ce6(p, k):
    p.j('Euron' if k == 'euron' else 'Asha' if k == 'asha' else 'Victarion' if k == 'victarion' else 'Rei das Ilhas')
    if k != 'euron': return p.em(4, lambda q: q.j('Euron'))
    p.em(90, ce10); p.em(4, ce8)
def ce8(p):
    p.j('Asha'); e = esc(foge=60, fica=25, machado=15)
    if e == 'machado' and R() > .25: return p.f.add('asha_presa')
    p.em((400 if e == 'fica' else 300) + 60 * R(), ce23)
def ce10(p):
    p.j('Euron')
    if R() < .7: p.f.add('euron_ataca_campina'); p.em(50, ce11)
def ce11(p):
    p.j('Euron'); p.e = getattr(p, 'e', set()); e = esc(dragoes=65, tudo=25, para=10)
    if p.ini == 8300: p.em(200 + 30 * R(), ce20)
    if e == 'dragoes': p.em(3, ce12)
    if e == 'tudo': p.e.add('vic')
    if e != 'para': p.em(35, ce13); p.em(80, ce15)
def ce12(p):
    p.j('Victarion'); e = esc(trai=70, obedece=15, fica=15)
    if e == 'fica': return p.e.add('vic')
    p.f.add('victarion_parte'); p.em(70, ce21, .3 if e == 'obedece' else 1)
def ce21(p, m):
    p.j('Victarion'); p.f.add('berrante_' + esc(escravos=65, ele=20 * m, mar=15 * m))
def ce13(p): p.j('Leyton'); p.e.add(esc(corrente=45, vela=25, carta=30)); p.em(8, ce14)
def ce14(p):
    p.j('Mace'); c = 'carta' in p.e; y = getattr(p, 'yg', '')
    e = esc(frota=35 * (2 if c else 1), homens=35, muros=20 * (.5 if c else 1), dragao=15 * {'carta': 2, 'marcha': .2}.get(y, 1) if 'yg_terra' in p.f else 0)
    if e == 'dragao': p.yg = 'carta'; e = 'homens'
    p.e.add(e)
def ce15(p):
    p.j('Euron'); e = esc(sangue=45, noite=40, vinho=15)
    if e != 'vinho': p.e.add(e); p.em(12, ce16)
def ce16(p):
    m = lambda **k: __import__('math').prod(v for q, v in k.items() if q in p.e)
    r = esc(saqueada=30 * m(sangue=1.6, noite=.4, vic=1.4, corrente=.6, vela=.7, frota=.4, homens=.7),
            porto_arde=35 * m(noite=1.6, corrente=.7, frota=.6), resiste=35 * m(corrente=1.4, vela=1.3, frota=1.8))
    p.f.add('vilavelha_' + r); p.em(1, lambda q: q.j('Leyton')); p.em(2, lambda q: q.j('Euron')); p.em(6, ce19, r)
def ce19(p, r):
    p.j('Mace')
    if esc(oeste=55, culpa=30 if r != 'resiste' else 0, nada=15) == 'culpa': p.yg = 'carta'
def ce20(p):
    p.j('Stannis')
    if R() < .5: p.f.add('asha_solta'); p.em(60 + 20 * R(), ce23)
def ce23(p):
    p.j('Asha'); f = 'vilavelha_resiste' in p.f; s = 'vilavelha_saqueada' in p.f; x = 60 * (1.5 if f else .6 if s else 1)
    if R() > x / (x + 40): return
    p.f.add('segunda_assembleia'); p.j('Euron'); e = esc(fala=40, navios=45, ri=15)
    if e == 'navios' and R() < .5: p.f.add('asha_presa')
    if e == 'fala':
        a = 60 * (1.5 if s else 1); b = 40 * (2 if f else 1) * (1.3 if 'vic' in p.e else 1) * (1.3 if 'sangue' in p.e else 1)
        p.f.add('asha_derruba_euron' if R() < b / (a + b) else 'asha_presa')

# ---------- A segunda Danca. A sombra do pai e um numero; sobe e desce com as escolhas
def som(p, n): p.sombra = max(0, p.sombra + n)
def sd1(p):
    p.sombra = 0; p.casa = p.joelho = False; p.fim = 300 + 500 * R()   # HIPOTESE: duracao da guerra dela
    for d, f in ((12, sd2), (70, sd4), (95, sd7), (120, sd11), (145, sd5), (175, sd6), (205, sd3), (235, sd8)): p.em(d, f)
    p.em(30, lambda q: q.j('Trono')); p.em(p.fim * .4, sd10); p.em(p.fim * .8, sd10)
    p.em(40, lambda q: q.j('Daenerys')); p.em(55, lambda q: q.j('Daenerys'))        # Victarion e Tyrion, do AGOT
    r = R(); p.em(p.fim, sd30 if r < .55 else sd40 if r < .7 else sd35)             # HIPOTESE: quem vence
def sd2(p): p.j('Daenerys'); e = esc(fica=45, vem=25, livre=30); p.baia = e == 'fica'; som(p, -1 if p.baia else 0)
def sd3(p): p.j('Daenerys'); som(p, -1 if (R() < (40 / 75 if p.baia else .5)) else 1)
def sd4(p):
    if 'yg_terra' not in p.f: return
    p.j('Daenerys'); e = esc(casa=25, joelho=30, cede=10, sozinha=35)
    if e == 'cede': som(p, -1); p.f.add('dany_cede')
    if e == 'casa': p.em(10, lambda q: (q.j('Aegon'), q.f.add('casam') if R() < .65 else q.em(5, lambda z: z.j('Daenerys'))))
    if e == 'joelho': p.em(10, lambda q: (q.j('Aegon'), q.f.add('aegon_ajoelha') if R() < .3 else 0, q.em(5, lambda z: z.j('Daenerys'))))
def sd5(p): p.j('Daenerys'); som(p, {'paga': -1, 'prende': 0, 'guerra': 1}[esc(paga=40, prende=35, guerra=25)])
def sd6(p): p.j('Daenerys'); som(p, {'cela': -1, 'solta': -1, 'fogo': 2}[esc(cela=40, solta=25, fogo=35 * (2 if p.sombra >= 2 else 1))])
def sd7(p): p.j('Daenerys'); p.mapa = esc(longe=45, avisa=20, queima=35); som(p, 1 if p.mapa == 'queima' else -1)
def sd8(p): p.j('Daenerys'); som(p, {'fica': -1, 'sai': 0, 'arde': 2}[esc(fica=45, sai=30, arde=25 * (2 if p.sombra >= 4 else 1))])
def sd10(p): p.j('Daenerys'); som(p, 1 if esc(nomes=55, raiva=45 * (1.5 if p.sombra >= 2 else 1)) == 'raiva' else -1)
def sd11(p): p.j('Daenerys'); som(p, -1 if R() < .25 else 0)
def sd30(p):
    m = getattr(p, 'mapa', ''); x = {'longe': .07, 'avisa': .35 * .35, 'queima': .52}.get(m, .35)
    if R() < x: p.f.add('cidade_arde'); som(p, 1); p.j('Daenerys'); som(p, {'cava': -1, 'mente': 0, 'mereceu': 1}[esc(cava=45, mente=30, mereceu=25 * (2 if p.sombra >= 4 else 1))])
    p.f.add('dany_rainha'); p.em(20, sd30b)
def sd30b(p):
    p.j('Daenerys'); som(p, {'perdao': -1, 'refens': 0, 'lista': 2}[esc(perdao=45, refens=30, lista=25 * (3 if p.sombra >= 4 else 1))])
    if 'yg_terra' in p.f and not p.f & {'casam', 'dany_cede'}: p.em(25, lambda q: q.j('Daenerys'))
    p.em(120, sd32)
def sd32(p):
    p.j('Daenerys'); s = p.sombra; e = esc(justa=60 if s < 4 else 0, dura=40, tirana=0 if s < 4 else 60 * (2 if s >= 6 else 1))
    if e == 'tirana': p.em(360, lambda q: (q.j('Daenerys'), q.f.add('dany_dura' if R() < .4 else 'dany_tirana')))
    else: p.f.add('dany_' + e)
def sd40(p):
    p.f.add('aegon_rei')
    if p.f & {'casam', 'dany_cede'}: return
    p.em(15, lambda q: (q.j('Daenerys'), q.f.add('segunda_danca') if R() < .55 else 0))
def sd35(p): p.f.add('trono_resiste'); p.em(20, lambda q: q.j('Daenerys'))

# ---------- A Longa Noite
SENHORES = ('Norte', 'Rios', 'Vale', 'Rochedo', 'Stannis', 'Mace', 'Doran', 'Euron', 'Trono')
def ln1(p):
    p.viv = 0; p.falha = 0; p.nega = set(); p.caiu = False
    p.j('Jon'); p.prova = esc(mao=35, morto=25, palavra=40); p.falha += p.prova == 'morto'
    for q in SENHORES: p.em(25 if R() < .5 else 45, ln3, q)
    if hasattr(p, 'sombra'): p.em(60, ln8)
    for d, f in ((80, ln4), (130, ln5), (190, ln7), (250, ln9)): p.em(d, f)
    a = 200 + 900 * R(); p.em(a, ln10)                                   # HIPOTESE: quando os Outros atacam a Muralha
def ln3(p, q):
    if p.caiu: return
    if p.hoje < getattr(p, 'oc', {}).get(q, -999) + 90: return p.em(30, ln3, q)
    p.j(q); w, h, g = p.prova == 'morto', p.prova == 'mao', R() < .5     # HIPOTESE: metade dos senhores esta em guerra
    e = esc(homens=25 * (2.5 if w else 1) * (1.5 if h else 1) * (2.5 if q == 'Norte' else 1) * (.3 if g else 1), pao=25 * (2 if w else 1) * (.6 if g else 1),
            prova=0 if w else 20, ri=35 * (.3 if w else 1) * (1.5 if g else 1))
    if e in ('homens', 'pao'): p.viv += 1
    else: p.nega.add(q)
def ln4(p):
    if p.caiu: return
    p.j('Jon'); e = esc(abre=45, fortes=30, fecha=25); p.viv += e != 'fecha'; p.falha += e != 'abre'
def ln5(p):
    if p.caiu: return
    p.j('Jon'); e = esc(pede=60, compra=25, nada=15); p.falha += e == 'nada'; p.viv += e == 'compra'
    if e == 'pede': p.em(20, ln6)
def ln6(p): p.j('Pedra do Dragao'); p.viv += {'cava': 2, 'preco': 1, 'nao': 0}[esc(cava=50, preco=30, nao=20)]
def ln7(p):
    if p.caiu: return
    p.j('Jon'); e = esc(lei=40, carros=35, fecha=25); p.viv += e == 'carros'; p.falha += e != 'lei'
def ln8(p):
    p.j('Daenerys'); e = esc(vai=25, manda=35, depois=40)
    p.viv += {'vai': 2, 'manda': 1, 'depois': 0}[e]; som(p, {'vai': -2, 'manda': -1, 'depois': 1}[e])
    if e == 'vai': p.f.add('dany_no_norte')
def ln9(p):
    if p.caiu: return
    p.j('Jon'); e = esc(tapa=45, aldeias=30, porta=25); p.viv += e == 'aldeias'; p.falha += 2 * (e == 'porta')
def ln10(p):
    p.j('Jon'); p.viv += R() < .5
    if p.falha >= 2: p.f.add('muralha_fraca')
    if R() < (.75 if p.falha >= 2 else .4): p.em(30 + 120 * R(), ln20)   # HIPOTESE: a guerra e do jogo; muralha fraca cai mais
def ln20(p):
    if 'conselho' in p.f: return                                          # o Conselho so vem com os Outros vencidos
    p.caiu = True; p.queda = p.hoje; p.f.add('muralha_cai'); p.em(5, ln21); p.em(100, lambda q: (q.j('Norte'), setattr(q, 'viv', q.viv + (R() < .8))))
    for q, d in (('Rios', 30), ('Vale', 35), ('Rochedo', 50)): p.em(d, ln22, q)
    p.em(45, ln23); p.em(60, lambda q: q.j('Trono')); p.em(160, ln30)
    for q in sorted(p.nega): p.em(18, ln26, q)
def ln21(p): p.j('Norte'); p.viv += esc(sul=40, aqui=40, queima=20) != 'aqui'
def ln22(p, q): p.j(q); p.viv += esc(abre=45, lancas=25, fecha=30) != 'fecha'
def ln23(p): p.j('Mace'); p.viv += 2 * (esc(manda=35, vende=40, tranca=25) == 'manda')
def ln26(p, q): p.j(q); p.viv += R() < .6
def ln30(p):
    p.j('Jon'); p.f.add('vivos_prontos' if p.viv >= 14 else 'vivos_no_meio' if p.viv >= 10 else 'vivos_fracos')
    p.f.add('sacrificio_' + esc(proprio=6 if p.viv >= 14 else 0, cavaleiro=40, ninguem=54))

# ---------- O Grande Conselho
VOTAM = ('Norte', 'Rios', 'Vale', 'Rochedo', 'Stannis', 'Mace', 'Doran', 'Euron', 'Pedra', 'Porto Branco', 'Leyton')
def cd1(p):
    if 'conselho' in p.f: return
    if p.caiu and p.hoje < p.queda + 30: return p.em(30, cd1)            # o Conselho so vem 30 dias depois do fim dos Outros
    p.f.add('conselho'); p.v = Counter(); p.quer = set(); p.fica = set(); p.recusa = False
    p.dc = 'segunda_danca' not in p.f and hasattr(p, 'sombra') and not any(x in p.f for x in ('dany_rainha', 'trono_resiste'))
    p.ac = R() < .35; p.jc = R() < .35; p.sc = p.viv > 0                 # HIPOTESE: quem ainda pode ser votado
    p.em(10, cd10); p.em(60, cd91); p.em(105, cd92); p.em(150, lambda q: (q.em(40, lambda r: r.j('Trono')), q.em(15, lambda r: r.j('Jon'))))
    for d, q, o in ((30, 'Septao', dict(crown=40, aegon=25 * p.ac, nada=35)), (22, 'Rios', dict(crown=45, apart=30, nada=25)), (26, 'Vale', dict(nada=45, crown=35, apart=20)),
                    (28, 'Euron', dict(apart=35, dany=14 * p.dc, crown=14 + 14 * (not p.dc) + 6)), (32, 'Doran', dict(aegon=40 * p.ac, apart=30, nada=30)),
                    (24, 'Rochedo', dict(crown=40, nada=35, apart=25)), (34, 'Norte', dict(jon=40 * p.jc, lord=40 * (not p.jc), apart=40, crown=20))): p.em(d, cdc, q, o)
def cdc(p, q, o):
    p.j(q); e = esc(**o)
    if e == 'apart': p.quer.add(q)
    elif e == 'crown' and q != 'Septao': p.fica.add(q)
    else: p.v[e] += 1
def cd10(p):
    p.j('Trono'); e = esc(outros=50, guardas=30, nega=20); p.recusa = e == 'nega'
    p.v['crown'] += {'outros': 1, 'guardas': 2, 'nega': 0}[e]; p.v['apart'] += e == 'guardas'
def cd91(p):
    for q in VOTAM:
        if R() < .15: continue                                               # HIPOTESE: preso, sem dono ou do proprio Trono
        p.j(q); s = p.recusa
        p.v[esc(crown=12 * (.4 if s else 1) * (3 if q in p.fica else 1), dany=26 * p.dc * (2.5 if 'dany_no_norte' in p.f else 1), aegon=24 * p.ac * (2 if q == 'Doran' else 1),
                jon=26 * p.jc * (3 if q == 'Norte' else 1), lord=30 * p.sc,
                apart=6 * (4 if q in ('Norte', 'Euron') else 1) * (2 if s else 1) * (5 if q in p.quer else 1))] += 1
def cd92(p):
    if p.v['apart'] >= 5: p.f.add('fim_reinos_separados'); return p.em(5, lambda q: q.j('Trono'))
    for c, ok in (('dany', p.dc), ('aegon', p.ac), ('jon', p.jc), ('lord', p.sc)):
        if ok and p.v[c] > p.v['crown'] and all(p.v[c] >= p.v[x] for x in ('dany', 'aegon', 'jon', 'lord')):
            if R() < (.43 if c == 'jon' else .2): p.f.add('fim_recusou_a_coroa'); return p.em(8, lambda q: q.j('Trono'))
            return p.em(6, cd22, c)
    p.f.add('fim_coroa_fica'); p.em(3, lambda q: q.j('Trono'))
def cd22(p, c): p.j('Trono'); p.f.add('fim_eleito_' + c if R() < .65 else 'fim_eleito_luta')

def partida(ini):
    p = P(ini); p.stannis = 200 + 900 * R()   # HIPOTESE: quando acaba a guerra do Stannis pelo Norte
    if R() < .6: p.em((1100 if ini == 8299 else 700) + 500 * R(), sd1)   # HIPOTESE: em 60% das partidas ela vence no leste e parte
    p.em(421 if ini == 8299 else 346, ln1)
    p.em(1500 + 900 * R(), cd1)               # HIPOTESE: quando os Outros caem, ou o inverno fica
    if ini == 8299: p.em(1, rw500); p.em(1, pw20); p.em(300, yg1); p.em(280, clash90)
    else:
        p.em(30, nr1); p.em(5, affc); p.lea = 0; p.em(240, jw1, False); p.em(60, qt1); p.em(100, dp3)
        p.em(5, yg5)
        p.em(25, va1); p.em(25, ls1); p.em(25, ce11)
    return p.roda()

if __name__ == '__main__':
    random.seed(8300)
    for ini in (8299, 8300):
        c, tot, pico, perto = Counter(), defaultdict(int), defaultdict(int), defaultdict(int)
        pm = defaultdict(Counter)
        for _ in range(N):
            p = partida(ini); c.update(p.f); por = defaultdict(list)
            for d, q in p.jan: por[q].append(d)
            for q, ds in por.items():
                ds.sort(); tot[q] += len(ds)
                pm[q][max(sum(d <= x < d + 30 for x in ds) for d in ds)] += 1
        print('\n==', ini, N, 'partidas')
        for k, v in sorted(c.items(), key=lambda x: -x[1]): print('  %-20s %5.1f%%' % (k, 100 * v / N))
        print('  janelas: media na partida | pior mes: comum, maximo')
        for q in sorted(tot, key=lambda q: -tot[q]):
            print('  %-9s %4.1f | %d, %d' % (q, tot[q] / N, pm[q].most_common(1)[0][0], max(pm[q])))

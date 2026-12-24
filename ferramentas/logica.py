"""Procura erros de logica nos scripts do mod e marca o que e igual no jogo base. So le.
Uso: python -B logica.py [tipo]   (sem tipo: contagem)"""
import sys, re, collections
import ck2lib as L
UM = {'limit', 'trigger', 'ai_chance', 'mean_time_to_happen', 'allow', 'potential', 'factor', 'chance', 'days', 'months', 'years', 'ai_will_do', 'who', 'target', 'tooltip_', 'effect', 'immediate'}
SO_UM = {'character', 'religion', 'culture', 'culture_group', 'religion_group', 'tier', 'is_female', 'is_ruler', 'ai', 'is_alive', 'prisoner', 'dynasty', 'war', 'is_married', 'independent', 'is_adult', 'title', 'is_landed', 'at_sea', 'in_command', 'has_job_title', 'province_id', 'terrain', 'is_incapable', 'government', 'is_playable', 'has_dlc_'}
NUM = {'age', 'wealth', 'prestige', 'piety', 'martial', 'diplomacy', 'intrigue', 'stewardship', 'learning', 'health', 'demesne_size', 'realm_size', 'year', 'month', 'num_of_children', 'scaled_wealth', 'fertility', 'war_score', 'infamy', 'decadence', 'yearly_income', 'num_of_spouses'}
AND = {None, 'trigger', 'limit', 'allow', 'potential', 'AND', 'hidden_tooltip'}
EFE = {'add_trait', 'remove_trait', 'wealth', 'prestige', 'piety', 'character_event', 'letter_event', 'narrative_event', 'add_character_modifier', 'opinion', 'reverse_opinion', 'death', 'add_artifact', 'change_variable', 'health', 'province_event', 'imprison', 'scaled_wealth', 'society_rank_up', 'add_society_currency'}
OPC = {'option'}
def s(n):
    if not n.b(): return '%s %s %s' % (n.k, n.o, n.v)
    return '%s={%s}' % (n.k, ' '.join(s(x) for x in n.v))
f_ = lambda v: float(v) if re.fullmatch(r'-?\d+(\.\d+)?', str(v)) else None
def conj(n, sinal=True, r=None):
    """fatos (chave, valor, verdadeiro?) que um bloco E exige"""
    r = [] if r is None else r
    for x in n.v:
        if x.k in ('AND', 'conditional_tooltip_') and x.b(): conj(x, sinal, r)
        elif x.k == 'custom_tooltip' and x.b(): conj(x, sinal, r)
        elif x.k in ('NOT', 'NOR') and x.b():
            for y in x.v: r.append((y.k, y.v if not y.b() else s(y), False, x.l))
        elif x.k and x.k not in ('OR', 'text', 'limit', 'factor', 'NAND', 'trigger_if', 'trigger_else', 'trigger_else_if', 'hidden_tooltip'): r.append((x.k, x.v if not x.b() else s(x), True, x.l))
    return r
def contra(fs):
    pos = {}; neg = {}
    for k, v, t, l in fs: (pos if t else neg).setdefault(k, {})[str(v)] = l
    for k in pos:
        for v in pos[k]:
            if v in neg.get(k, {}): return 'exige e nega %s = %s' % (k, v[:70]), pos[k][v]
        if k in SO_UM and len({v for v in pos[k] if v not in ('ROOT', 'FROM', 'PREV')}) > 1 and not any('ROOT' in v or 'FROM' in v or 'PREV' in v or 'event_target' in v for v in pos[k]): return 'dois valores para %s: %s' % (k, list(pos[k])), list(pos[k].values())[0]
        if k in NUM:
            a = [f_(v) for v in pos[k]]; b = [f_(v) for v in neg.get(k, {})]
            if None not in a and None not in b and a and b and max(a) >= min(b): return '%s >= %g e < %g' % (k, max(a), min(b)), list(pos[k].values())[0]
def acha(D, filtro):
    out = []; ad = lambda t, f, l, m, n: out.append((t, f, l, m, s(n)))
    for f in D:
        if not filtro(f) or f.startswith(('history/', 'interface/', 'map/', 'common/landed_titles', 'common/bookmarks', 'localisation')): continue
        for top in D[f][0].v:
            for n, c in [(top, ())] + list(top.anda()):
                if not n.b(): continue
                ks = collections.Counter(x.k for x in n.v)
                p = c[-1].k if c else None
                for k in UM:
                    if ks[k] > 1 and not (k in ('trigger', 'who', 'target', 'effect') and p is None and False): ad('repetido_' + k, f, n.l, '%s com %d %s' % (n.k, ks[k], k), n)
                if n.k in ('trigger', 'limit', 'allow', 'potential', 'AND', 'modifier', 'can_use', 'can_use_gui', 'is_valid', 'additive_modifier'):
                    r = contra(conj(n))
                    if r: ad('impossivel', f, r[1], '%s: %s' % (n.k, r[0]), n)
                if n.k == 'OR':
                    fs = [(x.k, x.v if not x.b() else s(x), True) for x in n.v if x.k not in ('NOT', 'NOR')]
                    ng = [(y.k, y.v if not y.b() else s(y)) for x in n.v if x.k in ('NOT', 'NOR') and x.b() and len(x.v) == 1 for y in x.v]
                    for k, v in ng:
                        if (k, v, True) in fs: ad('sempre', f, n.l, 'OR com %s = %s e o contrario' % (k, str(v)[:60]), n)
                    q = [k for k, v in ng if k in SO_UM and str(v) not in ('ROOT', 'FROM', 'PREV')]
                    if len({(k, str(v)) for k, v in ng if k in q}) > len(set(q)) : ad('sempre', f, n.l, 'OR de negados: %s' % ng[:4], n)
                    if len(n.v) == 1: ad('ou_de_um', f, n.l, 'OR com um item: ' + s(n.v[0])[:80], n)
                    if not n.v: ad('vazio', f, n.l, 'OR vazio', n)
                if n.k in ('NOT', 'NOR', 'AND', 'limit', 'trigger') and not n.v: ad('vazio', f, n.l, n.k + ' vazio', n)
                if n.k == 'modifier' and p in ('ai_chance', 'mean_time_to_happen', 'ai_will_do', 'chance', 'random', 'random_list') or (n.k == 'modifier' and p and re.fullmatch(r'\d+', p)):
                    if not n.g('factor') and not n.g('additive_modifier'): ad('mod_sem_fator', f, n.l, 'modifier sem factor em ' + str(p), n)
                    elif len(n.v) == 1: ad('mod_sem_condicao', f, n.l, 'modifier so com factor em ' + str(p), n)
                prev = None
                for i, x in enumerate(n.v):
                    if x.k in ('else', 'else_if') and (i == 0 or n.v[i-1].k not in ('if', 'else_if')): ad('else_solto', f, x.l, '%s depois de %s' % (x.k, n.v[i-1].k if i else 'nada'), x)
                    if x.k == 'if' and x.b() and x.v and x.v[0].k != 'limit' and not x.g('limit'): ad('if_sem_limit', f, x.l, 'if sem limit', x)
                    if x.k in EFE and prev is not None and s(x) == s(prev): ad('dobro', f, x.l, 'repetido em seguida: ' + s(x)[:100], n)
                    prev = x
                    if x.k in ('else_if', 'if') and i and n.v[i-1].k in ('if',) and x.k == 'else_if' and x.b() and n.v[i-1].g('limit') and x.g('limit') and s(x.g('limit')) == s(n.v[i-1].g('limit')): ad('else_if_igual', f, x.l, 'mesmo limit do if', x)
                if n.k in EFE | {'if'} or (n.k or '').startswith(('any_', 'random_')) and n.k != 'random_list':
                    if n.b() and n.k != 'if' and n.g('limit') and len(n.v) == 1 and not any(z.k in ('trigger', 'limit') for z in c): ad('sem_efeito', f, n.l, n.k + ' so com limit', n)
                    if n.k == 'if' and n.g('limit') and len(n.v) == 1: ad('sem_efeito', f, n.l, 'if sem efeito', n)
                if n.k == 'random_list' and all(f_(x.k) == 0 for x in n.v if f_(x.k) is not None) and n.v: ad('lista_zero', f, n.l, 'random_list toda zero', n)
            if f.startswith('events/') and top.b() and top.g('id'):
                g = top.g('trigger'); base = conj(g) if g and g.b() else []
                ops = top.todos('option'); vis = 0
                for o in ops:
                    t = o.g('trigger')
                    if t and t.b():
                        r = contra(base + conj(t))
                        if r and not contra(base) and not contra(conj(t)): ad('opcao_morta', f, o.l, '%s: %s' % (top.g('id').v, r[0]), o)
                nm = collections.Counter((x.g('name').v if x.g('name') and not x.g('name').b() else None, s(x)) for x in ops)
                for (a, b), q in nm.items():
                    if q > 1: ad('opcao_dupla', f, top.l, '%s opcao %s igual %dx' % (top.g('id').v, a, q), top)
                ef = collections.defaultdict(list)
                for o in ops: ef[' '.join(s(x) for x in o.v if x.k not in ('name', 'ai_chance', 'trigger', 'tooltip_info'))].append(o)
                for e, q in ef.items():
                    if len(q) > 1 and e and not any(o.g('trigger') for o in q): ad('opcao_mesmo_efeito', f, q[1].l, '%s: %s' % (top.g('id').v, [o.g('name').v for o in q if o.g('name') and not o.g('name').b()]), q[1])
    return out
if __name__ == '__main__':
    ef, D = L.scripts('efetivo'); J = L.scripts('jogo')[1]
    m = {v[0] for v in ef.values() if v[2] == 'mod'}
    a = acha(D, lambda f: f in m); jogo = {(t, z) for t, _, _, _, z in acha(J, lambda f: True)}
    a = [x + ((x[0], x[4]) in jogo,) for x in a]
    if len(sys.argv) < 2:
        c = collections.Counter((x[0], x[5]) for x in a)
        for t in sorted({x[0] for x in a}): print('%-22s so do AGOT %4d   igual ao jogo %4d' % (t, c[t, False], c[t, True]))
    else:
        for t, f, l, msg, z, j in a:
            if t == sys.argv[1] and not j: print('%s:%d  %s' % (f, l, msg))

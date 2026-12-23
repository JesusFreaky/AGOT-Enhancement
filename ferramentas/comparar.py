"""Compara blocos de mesmo nome entre o mod e o jogo 3.3.5.1. Diferenca nao prova correcao."""
import ck2lib as L, csv, os, difflib, collections, re
from concurrent.futures import ProcessPoolExecutor
EVT = {'character_event','letter_event','narrative_event','long_character_event','province_event','diploresponse_event','society_quest_event'}
def linhas(n, p=0):
    r = []
    for x in n.v:
        if x.b(): r.append(('%s = {' % x.k, x.l)); r += linhas(x, p+1); r.append(('}', x.l))
        else: r.append(('%s %s %s' % (x.k, x.o, x.v) if x.k else str(x.v), x.l))
    return r
def blocos(D):
    b = {}
    for f in D:
        if f.startswith('events/'):
            for n in D[f][0].v:
                if n.k in EVT and n.b() and n.g('id'): b.setdefault(('evento', n.g('id').v), (f, n.l, linhas(n)))
        elif f.startswith('decisions/'):
            for g in D[f][0].v:
                for n in g.v if g.b() else ():
                    if n.b(): b.setdefault(('decisao', n.k), (f, n.l, linhas(n)))
        elif f.startswith(('common/scripted_effects','common/scripted_triggers','common/cb_types','common/objectives','common/job_actions','common/minor_titles','common/societies','common/on_actions','common/laws','common/artifact_spawns','common/council_')):
            for n in D[f][0].v:
                if n.b() and n.k: b.setdefault((f.split('/')[1], n.k), (f, n.l, linhas(n)))
    return b
def dif(a):
    k, (fj, lj, j), (fm, lm, m) = a
    x, y = [t for t, _ in j], [t for t, _ in m]
    if x == y: return k, fj, lj, fm, lm, 1.0, [], []
    if len(x)*len(y) > 4e6 or min(len(x), len(y))/max(len(x), len(y)) < .5:
        ca, cb = collections.Counter(x), collections.Counter(y); s = 2*sum((ca & cb).values())/(len(x)+len(y)); return k, fj, lj, fm, lm, min(s, .999), [(t, lj) for t in (ca-cb)][:60], [(t, lm) for t in (cb-ca)][:60]
    s = difflib.SequenceMatcher(None, x, y, autojunk=False); so_j = []; so_m = []
    for o, i1, i2, j1, j2 in s.get_opcodes():
        if o != 'equal': so_j += [(x[i], j[i][1]) for i in range(i1, i2)]; so_m += [(y[i], m[i][1]) for i in range(j1, j2)]
    return k, fj, lj, fm, lm, min(s.ratio(), .999), so_j, so_m
def main():
    _, D = L.scripts('efetivo'); _, J = L.scripts('jogo'); bm, bj = blocos(D), blocos(J)
    com = [(k, bj[k], bm[k]) for k in bj if k in bm]
    with ProcessPoolExecutor(10) as e: r = list(e.map(dif, com, chunksize=40))
    cat = collections.defaultdict(collections.Counter)
    for k in bj: cat[k[0]]['jogo'] += 1
    for k in bm: cat[k[0]]['mod'] += 1
    out = []
    lim = lambda l: ' // '.join('%d: %s' % (b, a) for a, b in l if a != '}')[:700]
    for k, fj, lj, fm, lm, s, a, b in r:
        cat[k[0]]['iguais' if s == 1 else 'quase iguais (>=90%)' if s >= .9 else 'diferentes'] += 1
        if s < 1: out.append((k[0], k[1], round(s, 3), fm, lm, fj, lj, len(a), len(b), lim(a), lim(b)))
    out.sort(key=lambda r: (-r[2], r[0], r[1]))
    with open(os.path.join(L.REPO, 'auditoria', 'comparacao_jogo.csv'), 'w', newline='', encoding='utf-8-sig') as h:
        w = csv.writer(h, delimiter=';'); w.writerow(['tipo','nome','semelhanca','arquivo_mod','linha_mod','arquivo_jogo','linha_jogo','so_no_jogo','so_no_mod','trechos_so_no_jogo','trechos_so_no_mod']); w.writerows(out)
    for c, v in cat.items(): print(c, dict(v))
    # hipotese de versao antiga: o jogo tem uma protecao ou limpeza que falta no mod e o mod quase nao mudou o bloco
    G = re.compile(r'^(clr_\w+ =|prisoner = no|only_capable = yes|capable_only = yes|is_alive = yes|bloodline_is_active_for|remove_character_modifier|is_incapable = no|clean_up|war = no|repeat_event|id = [A-Za-z]+\.\d+$)')
    h2 = []
    for k, fj, lj, fm, lm, s, a, b in r:
        if s < .85 or s == 1: continue
        tm = collections.Counter(t for t, _ in b); g = [(t, l) for t, l in a if G.match(t) and not tm[t]]
        if g and len(b) <= 6: h2.append((k[0], k[1], round(s, 3), fm, lm, fj, g[0][1], ' // '.join(sorted({t for t, _ in g})), lim(b)))
    h2.sort(key=lambda r: (r[7], r[3], r[4]))
    with open(os.path.join(L.REPO, 'auditoria', 'hipoteses_versao_antiga.csv'), 'w', newline='', encoding='utf-8-sig') as h:
        w = csv.writer(h, delimiter=';'); w.writerow(['tipo','nome','semelhanca','arquivo_mod','linha_mod','arquivo_jogo','linha_jogo','protecao_so_no_jogo','trechos_so_no_mod']); w.writerows(h2)
    print('hipoteses', len(h2))
    for r_ in h2: print(*r_[:5], r_[7][:150], sep=' | ')
if __name__ == '__main__': main()

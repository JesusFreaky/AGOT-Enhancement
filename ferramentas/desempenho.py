"""Pontos de desempenho por leitura estatica. O peso e uma estimativa para ordenar, nao uma medicao."""
import ck2lib as L, csv, os, collections
W = {'any_character':1000,'random_character':1000,'any_landed_title':500,'any_title':500,'any_province':150,'random_province':150,'any_playable_ruler':60,'random_playable_ruler':60,
 'any_bloodline':20,'random_bloodline':20,'any_independent_ruler':15,'random_independent_ruler':15,'any_society_member':10,'any_realm_character':10,'random_realm_character':10,'any_realm_lord':5,'any_realm_province':5,'any_dynasty_member':5,'any_dynasty_member_even_if_dead':20,'any_artifact_owner':1}
GLOB = {'any_character','random_character','any_landed_title','any_title','any_province','random_province','any_playable_ruler','random_playable_ruler','any_bloodline','random_bloodline','any_independent_ruler','random_independent_ruler'}
EVT = {'character_event','letter_event','narrative_event','long_character_event','province_event','diploresponse_event','society_quest_event'}
FREQ = {'on_yearly_pulse':('anual, cada governante jogavel',10),'on_bi_yearly_pulse':('a cada 2 anos',5),'on_five_year_pulse':('a cada 5 anos',2),'on_decade_pulse':('a cada 10 anos',1),'on_yearly_childhood_pulse':('anual, cada crianca',30),'on_focus_pulse':('pulso de foco',10),
 'on_combat_pulse':('durante combate',10),'on_siege_pulse':('durante cerco',10),'on_society_bi_yearly_pulse':('a cada 2 anos, cada membro',10),'on_death':('cada morte',60),'on_birth':('cada nascimento',40),'on_post_birth':('cada nascimento',40),'on_pregnancy':('cada gravidez',40),'on_marriage':('cada casamento',20),
 'on_adulthood':('cada maioridade',30),'on_adolescence':('cada adolescente',30),'on_unit_entering_province':('cada passo de exercito',80),'on_employer_change':('cada troca de corte',40),'on_host_change':('cada troca de anfitriao',40),'on_command_unit':('cada comando',20),'on_command_sub_unit':('cada comando',20),
 'on_new_holder':('cada troca de titulo',30),'on_new_holder_inheritance':('cada heranca',20),'on_offmap_monthly_pulse':('mensal',2),'on_crusade_monthly':('mensal',2),'on_character_convert_religion':('cada conversao',10),'on_character_convert_culture':('cada conversao',10),'on_create_title':('cada titulo criado',5)}
def main():
    ef, D = L.scripts('efetivo'); st = {}
    for f in D:
        if f.startswith(('common/scripted_triggers','common/scripted_effects')):
            for n in D[f][0].v:
                if n.b(): st[n.k] = n
    memo = {}
    def scan(n, pilha=()):
        """(peso, [linhas diretas], Counter de varreduras globais)"""
        t = 0; c = collections.Counter(); ls = []
        def rec(x, mult, prof):
            nonlocal t
            for y in x.v if x.b() else ():
                m = mult
                if y.k in W and y.b():
                    p = W[y.k]*mult; t += p
                    if y.k in GLOB: c[y.k] += 1; ls.append(y.l)
                    m = min(mult*max(1, W[y.k]//10), 100)
                elif y.k in st and not (not y.b() and y.v == 'no' and False) and y.k not in pilha:
                    if y.k not in memo: memo[y.k] = (0, [], collections.Counter()); memo[y.k] = scan(st[y.k], pilha+(y.k,))
                    a = memo[y.k]
                    if a[0]: t += a[0]*mult
                    for q, w in a[2].items(): c[q+' (via '+y.k+')' if '(via' not in q else q] += w
                    if a[2]: ls.append(y.l)
                rec(y, m, prof+1)
        rec(n, 1, 0); return t, ls, c
    out = []
    def txt(c): return ', '.join('%s x%d' % x for x in c.most_common(5))
    ev = {}
    for f in D:
        if not f.startswith('events/'): continue
        for n in D[f][0].v:
            if n.k in EVT and n.b() and n.g('id'): ev[n.g('id').v] = (f, n)
    tot = collections.Counter()
    for i, (f, n) in ev.items():
        t = n.g('is_triggered_only')
        if t and t.v == 'yes': continue
        tot['eventos sem is_triggered_only'] += 1
        g = {x.k: x.v for x in n.v if not x.b()}; tr = n.g('trigger')
        pop = 400 if n.k == 'province_event' else 25000; filtros = []
        for k, v, p in (('only_playable','yes',700),('only_rulers','yes',2500),('only_men','yes',None),('only_women','yes',None),('ai','no',5)):
            if g.get(k) == v: filtros.append(k if k != 'ai' else 'so jogador'); pop = min(pop, p or pop//2)
        if g.get('only_independent') == 'yes': filtros.append('only_independent'); pop = min(pop, 300)
        if 'has_character_flag' in g: filtros.append('has_character_flag='+g['has_character_flag']); pop = min(pop, 50)
        if 'has_global_flag' in g: filtros.append('so com has_global_flag='+g['has_global_flag'])
        for x in tr.v if tr and tr.b() else ():
            if x.k == 'ai' and x.v == 'no': pop = min(pop, 5); filtros.append('ai=no no trigger')
            if x.k == 'trait' : filtros.append('trait='+str(x.v)[:20]) if not x.b() else 0
        for k in ('capable_only','prisoner','min_age','max_age','religion','religion_group','culture','war','friends','lover'): 
            if k in g: filtros.append(k); pop = pop//2 if k not in ('capable_only',) else pop
        m = n.g('mean_time_to_happen'); s = scan(tr) if tr else (0, [], collections.Counter()); s2 = scan(m) if m and m.b() else (0, [], collections.Counter())
        if not m: tot['sem is_triggered_only e sem mean_time_to_happen'] += 1
        c = s[2]+s2[2]
        if c: tot['desses, com varredura global no trigger'] += 1
        cond = sum(1 for _ in tr.anda()) if tr and tr.b() else 0
        out.append(('evento sem is_triggered_only', f, (s[1]+s2[1]+[n.l])[0], i, pop*(cond+s[0]+s2[0])//1000, n.k+'; '+(', '.join(filtros) or 'sem filtro previo'), txt(c), 'populacao suposta %d, %d condicoes%s' % (pop, cond, '' if m else ', sem MTTH')))
    for f in D:
        if not f.startswith('decisions/'): continue
        for gr in D[f][0].v:
            for d in gr.v if gr.b() else ():
                if not d.b(): continue
                g = {x.k: x.v for x in d.v if not x.b()}
                for p in ('from_potential','potential','allow','ai_will_do','third_party_potential'):
                    x = d.g(p)
                    if not x or not x.b(): continue
                    s = scan(x)
                    if not s[2]: continue
                    tot['decisoes: varredura global em '+p] += 1
                    ia = any(y.k == 'ai' and y.v == 'no' for y in (d.g('potential') or d).v if not y.b()) or any(y.k == 'ai' and y.v == 'no' for y in (d.g('from_potential') or d).v if not y.b()) or g.get('ai') == 'no'
                    pop = 5 if ia else 700 if g.get('only_playable') == 'yes' or g.get('only_independent') == 'yes' else 2500 if g.get('only_rulers') == 'yes' else 5000
                    if gr.k == 'targetted_decisions': pop *= 5
                    antes = 0
                    for y in x.v:
                        if y.l >= s[1][0]: break
                        antes += 1
                    out.append(('decisao: '+p, f, s[1][0], d.k, pop*s[0]*(3 if g.get('is_high_prio') == 'yes' else 1)//(1000*(1+antes)), gr.k+('; so jogador' if ia else '')+('; is_high_prio' if g.get('is_high_prio') == 'yes' else '')+('; ai_check_interval='+str(g['ai_check_interval']) if 'ai_check_interval' in g else ''), txt(s[2]), '%d condicoes antes da varredura' % antes))
    for n in [n for f in D if f.startswith('common/on_actions/') for n in D[f][0].v]:
        if n.k not in FREQ: continue
        ids = []
        for x, c in n.anda():
            if not x.b() and x.v in ev: ids.append((x.v, x.k is not None))
        tot['on_action %s: eventos' % n.k] = len(ids)
        for i, al in ids:
            f, e = ev[i]; tr = e.g('trigger')
            for nome, alvo, mul in [('trigger', [tr] if tr and tr.b() else [], 1), ('efeito', e.todos('immediate','option','after'), .2)]:
                s = [scan(a) for a in alvo]; c = sum((a[2] for a in s), collections.Counter()); t = sum(a[0] for a in s); l = [q for a in s for q in a[1]]
                if c:
                    tot['on_actions frequentes: varredura global em '+nome] += 1
                    out.append(('on_action: '+nome, f, l[0], i, int(t*FREQ[n.k][1]*mul*(.3 if al else 1))//10, n.k+' ('+FREQ[n.k][0]+(', sorteado' if al else '')+')', txt(c), ''))
    ord_ = {}
    out.sort(key=lambda r: -r[4])
    with open(os.path.join(L.REPO, 'auditoria', 'desempenho.csv'), 'w', newline='', encoding='utf-8-sig') as h:
        w = csv.writer(h, delimiter=';'); w.writerow(['ponto','arquivo','linha','id','peso_estimado','contexto','varreduras_globais','observacao'])
        w.writerows(r for r in out if r[6] or r[0].startswith('evento'))
    for k, v in tot.items(): print(v, k)
    for t in ('evento','decisao','on_action'):
        print('==', t)
        for r in [r for r in out if r[0].startswith(t)][:22]: print(*r, sep=' | ')
main() if __name__ == '__main__' else None

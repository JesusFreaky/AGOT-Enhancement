"""Auditoria estatica do mod. Nao altera o mod. Saida: auditoria/*.csv e resumo na tela."""
import ck2lib as L, re, os, csv, sys, glob, zipfile, collections, bisect
OUT = os.environ.get('AUDIT_OUT') or (os.path.join(L.REPO, 'auditoria'))
EVT = {'character_event','letter_event','narrative_event','long_character_event','province_event','diploresponse_event','society_quest_event','unit_event','title_event'}
DATA = re.compile(r'^\d{1,4}\.\d{1,2}\.\d{1,2}$'); TIT = re.compile(r'^(?!c_\d+$)[ekdcb]_[\w\-\']+$')
def dt(s): return tuple(map(int, s.split('.')))
reg = []
def add(grupo, tipo, arq, linha, item, msg):
    reg.append((grupo, tipo, arq, linha, item, msg))
def main():
    ef, D = L.scripts('efetivo')
    mod = {k for k in D if ef[k.lower()][2] == 'mod'}
    def em(*pre): return sorted(k for k in D if k.startswith(pre))
    def topo(*pre):
        for f in em(*pre):
            for n in D[f][0].v: yield f, n
    # ---- sintaxe
    for f in sorted(mod):
        for l, m in D[f][1]: add('erro', 'sintaxe', f, l, '', m)
    # ---- localizacao
    loc = {}
    for k, (r, p, o) in sorted(ef.items()):
        if k.startswith('localisation/') and k.endswith('.csv'):
            for ln in L.ler(p).split('\n'):
                if ln and ln[0] != '#' and ';' in ln: loc.setdefault(ln.split(';', 1)[0].strip(), r)
    locl = {k.lower() for k in loc}
    # ---- definicoes
    defs = collections.defaultdict(dict)
    def define(cat, k, f, l):
        if k in defs[cat]: add('aviso', 'definicao repetida: '+cat, f, l, k, 'ja definido em %s:%d' % defs[cat][k])
        else: defs[cat][k] = (f, l)
    for cat, pre in (('traco','common/traits/'),('modificador','common/event_modifiers/'),('modificador','common/triggered_modifiers/'),
        ('opiniao','common/opinion_modifiers/'),('efeito','common/scripted_effects/'),('gatilho','common/scripted_triggers/'),
        ('apelido','common/nicknames/'),('cb','common/cb_types/'),('linhagem','common/bloodlines/'),('cargo','common/minor_titles/'),
        ('objetivo','common/objectives/'),('sociedade','common/societies/'),('pontuacao','common/scripted_score_values/')):
        for f, n in topo(pre):
            if n.k and n.b(): define(cat, n.k, f, n.l)
    for n in D['common/static_modifiers.txt'][0].v:
        if n.k: defs['modificador'].setdefault(n.k, ('common/static_modifiers.txt', n.l))
    for f, n in topo('common/artifacts/'):
        if n.k and n.k != 'slots' and n.b(): define('artefato', n.k, f, n.l)
    for f, n in topo('common/buildings/'):
        for x in n.v if n.b() else ():
            if x.b(): define('construcao', x.k, f, x.l)
    for f, n in topo('common/religions/'):
        if n.b() and n.k != 'secret_religion_visibility_trigger':
            defs['grupo_religiao'][n.k] = (f, n.l)
            for x in n.v:
                if x.b() and x.k not in ('color','male_names','female_names','interface_skin'): define('religiao', x.k, f, x.l)
    for f, n in topo('common/cultures/'):
        if n.b():
            defs['grupo_cultura'][n.k] = (f, n.l)
            for x in n.v:
                if x.b() and x.k not in ('graphical_cultures','unit_graphical_cultures','alternate_start'): define('cultura', x.k, f, x.l)
    for f, n in topo('common/governments/'):
        for x in n.v if n.b() else ():
            if x.b(): define('governo', x.k, f, x.l)
    for f in em('common/landed_titles/'):
        for n, c in D[f][0].anda():
            if n.k and n.b() and TIT.match(n.k) and all(p.k is None or TIT.match(p.k) for p in c): define('titulo', n.k, f, n.l)
    dec = {}
    for f, n in topo('decisions/'):
        for x in n.v if n.b() else ():
            if x.k and x.b(): define('decisao', x.k, f, x.l); dec.setdefault(x.k, (f, x))
    # ---- eventos
    ev = {}; ns = set(); sub = re.compile(r'^[A-Za-z_][\w+\-]*\.\d+$')
    for f, n in topo('events/'):
        if n.k == 'namespace': ns.add(n.v)
        elif n.k in EVT and n.b():
            i = n.g('id')
            if not i: add('erro', 'evento sem id', f, n.l, n.k, 'bloco de evento sem id'); continue
            if i.v in ev: add('erro', 'ID de evento duplicado', f, i.l, i.v, 'ja usado em %s:%d' % ev[i.v][:2])
            else: ev[i.v] = (f, i.l, n)
            for x, c in n.anda():
                if x.k in EVT and x.b() and (x.g('option') or x.g('is_triggered_only') or x.g('picture')): add('erro', 'evento dentro de outro', f, x.l, i.v, 'provavel chave } faltando antes')
        elif n.k is None or n.k not in EVT: add('aviso', 'item solto no topo de events', f, n.l, str(n.k or n.v)[:60], '')
    for i, (f, l, n) in ev.items():
        if sub.match(i) and i.split('.')[0] not in ns: add('erro', 'namespace nao declarado', f, l, i, 'o jogo pode ignorar o evento')
    evl = {i.lower(): i for i in ev}
    chamados = set()
    def ref_ev(f, l, i, via, orig):
        chamados.add(i)
        if i in ev or i == '0': return
        if i.lower() in evl: add('aviso', 'evento com maiuscula diferente', f, l, i, 'definido como %s' % evl[i.lower()]); chamados.add(evl[i.lower()])
        else: add('erro', 'chamada a evento inexistente', f, l, i, '%s%s' % (via, orig))
    # ---- referencias gerais
    flags = collections.defaultdict(set); lidas = collections.defaultdict(list)
    chave = {'trait':'traco','add_trait':'traco','remove_trait':'traco','give_nickname':'apelido','has_nickname':'apelido',
        'has_character_modifier':'modificador','has_province_modifier':'modificador','remove_character_modifier':'modificador','remove_province_modifier':'modificador',
        'has_dynasty_modifier':'modificador','has_holding_modifier':'modificador','remove_holding_modifier':'modificador','has_society_modifier':'modificador',
        'add_building':'construcao','has_building':'construcao','remove_building':'construcao','destroy_building':'construcao',
        'has_minor_title':'cargo','give_minor_title':'cargo','remove_minor_title':'cargo','has_job_title':None,
        'religion':'religiao','set_religion':'religiao','true_religion':'religiao','culture':'cultura','set_culture':'cultura','religion_group':'grupo_religiao','culture_group':'grupo_cultura',
        'society_member_of':'sociedade','join_society':'sociedade','has_objective':'objetivo','set_government_type':'governo','has_artifact':'artefato'}
    blocos = {'add_character_modifier':'modificador','add_province_modifier':'modificador','add_holding_modifier':'modificador','add_society_modifier':'modificador',
        'opinion':'opiniao','reverse_opinion':'opiniao','has_opinion_modifier':'opiniao','reverse_has_opinion_modifier':'opiniao','remove_opinion':'opiniao','reverse_remove_opinion':'opiniao'}
    dinam = re.compile(r'^(ROOT|FROM|PREV|THIS|event_target:|\$|0$|none$|[a-z_]*holder|liege|top_liege|host|yes$|no$)', re.I)
    tkeys = {'has_landed_title','title','target','owned_title','add_claim','add_pressed_claim','has_claim','grant_title','usurp_title','de_facto_liege','de_jure_liege','has_strong_claim','has_weak_claim','remove_claim','capital','set_capital','lower_tier_title','create_title'}
    voc = set(); pat = re.compile(r'"([A-Za-z_][\w]*)"')
    for p in glob.glob(os.path.join(L.OFICINA, 'Ferramentas', 'Audax.Validator', 'Extension', 'Data', '**', '*.pdox'), recursive=True): voc |= set(pat.findall(L.ler(p)))
    _, J = L.scripts('jogo')
    cod = ('events/','decisions/','common/scripted_','common/cb_types','common/objectives','common/job_actions','common/on_actions','common/societies','common/minor_titles','common/laws')
    for k, (r, e) in J.items():
        if k.startswith(cod):
            for n, _ in r.anda():
                if n.k: voc.add(n.k)
    voc = {v.lower() for v in voc}
    # efeitos e gatilhos que so existem no jogo base: o replace_path os tira do AGOT
    soj = {n.k: k for k, (r_, e) in J.items() if k.startswith(('common/scripted_effects','common/scripted_triggers')) for n in r_.v if n.k}
    faltam = {b for b in soj if b not in defs['efeito'] and b not in defs['gatilho']}
    nomes = {k.lower() for c in ('traco','efeito','gatilho','titulo','religiao','cultura','grupo_religiao','grupo_cultura','objetivo','sociedade','cargo','artefato','governo','modificador','opiniao','construcao','pontuacao','cb','linhagem') for k in defs[c]}
    desc = collections.defaultdict(list); pers = []
    vdef = {n.k for k, (r_, e) in J.items() if k.startswith(('common/',)) for n in r_.v if n.k} | {x.k for k, (r_, e) in J.items() if k.startswith(('common/religions','common/cultures','common/buildings')) for n in r_.v if n.b() for x in n.v if x.k}
    todos_cod = [k for k in D if k in mod and k.startswith(('events/','decisions/','common/','history/')) and not k.startswith(('common/dynasties','common/landed_titles/cust'))]
    for f in todos_cod:
        hist = f.startswith('history/')
        for n, c in D[f][0].anda():
            k = n.k; v = n.v; pai = c[-1].k
            if k in EVT and len(c) > 1:
                x = n.g('id') if n.b() else n
                if x and not x.b() and not (n.b() and (n.g('option') or n.g('picture'))): ref_ev(f, x.l, x.v, k, '')
            elif not n.b() and sub.match(v) and v.split('.')[0] in ns and not (k == 'id' and (pai in EVT)): ref_ev(f, n.l, v, 'em ', str(pai or k))
            elif f.startswith('common/on_actions') and not n.b() and v.isdigit() and (k is None and pai in ('events','delayed_events') or k and k.isdigit() and v!='0'): ref_ev(f, n.l, v, 'on_action ', str(c[1].k if len(c) > 1 else ''))
            if k == 'flags' and n.b():
                for x in n.v:
                    for t in ('artifact','bloodline','title','province','character','society','religion','global'): flags[t].add(x.k or x.v)
            if n.b():
                cat = blocos.get(k)
                if cat:
                    x = n.g('modifier') or n.g('name')
                    if x and not x.b() and x.v not in defs[cat] and not dinam.match(x.v) and not (cat == 'opiniao' and x.v in defs['modificador']): add('erro' if k.startswith('add') or k in ('opinion','reverse_opinion') else 'aviso', cat+' inexistente'+('' if k.startswith('add') or k in ('opinion','reverse_opinion') else ' em condicao'), f, x.l, x.v, k)
                if k in ('add_artifact',): pass
            else:
                cat = chave.get(k)
                if cat and v not in defs[cat] and not dinam.match(v):
                    if k in ('trait',) and v.isdigit(): pass
                    elif k == 'culture' and v in defs['grupo_cultura'] or k == 'religion' and v in defs['grupo_religiao']: add('aviso', 'grupo usado como '+cat, f, n.l, v, k)
                    elif v.lower() in {x.lower() for x in ()}: pass
                    elif cat in ('religiao','cultura','governo') and TIT.match(v): pass
                    elif v in ('random','historical','full_random'): pass
                    else:
                        efe = k.startswith(('add_','give_','remove_','destroy_','set_','join_')) or (k in ('trait','religion','culture') and pai in ('create_character','create_random_diplomat','create_random_soldier','spawn_unit'))
                        if efe or v not in vdef: add('erro' if efe and not k.startswith('remove') else 'aviso', cat+' inexistente'+('' if efe else ' em condicao'), f, n.l, v, k)
                        else: add('aviso', 'residuo do jogo base em condicao: '+cat, f, n.l, v, k)
                if k in tkeys and TIT.match(v) and v not in defs['titulo']: add('erro', 'titulo inexistente', f, n.l, v, k)
                m = re.match(r'^(set|clr|has|had)_(character|province|title|global|dynasty|society|artifact|offmap|bloodline|religion|unit|flag)?_?flag$', k or '')
                if m:
                    base = v.split('@')[0]; t = m.group(2)
                    if m.group(1) == 'set': flags[t].add(base)
                    elif m.group(1) == 'has': lidas[(t, base)].append((f, n.l))
            if k == 'had_character_flag' and n.b() and n.g('flag') and not n.g('flag').b(): lidas[('character', n.g('flag').v.split('@')[0])].append((f, n.l))
            if k == 'create_character' and n.b():
                for x in n.todos('trait'):
                    pass
            if n.b() and k and f.startswith(('events/','decisions/','common/scripted_')) and len(c) > 1:
                if TIT.match(k):
                    if k not in defs['titulo']: add('erro', 'titulo inexistente', f, n.l, k, 'usado como escopo')
            if not hist and k and re.match(r'^c_\d+$', k) and len(c) > 1: pers.append((f, n.l, k[2:]))
            if not hist and not n.b() and k in ('character','who','target','is_child_of','is_father','father','mother') and re.match(r'^\d{4,}$', v): pers.append((f, n.l, v))
            if k and f.startswith(cod) and len(c) > 1:
                if k in faltam: add('erro', ('efeito' if 'effects' in soj[k] else 'gatilho')+' do jogo base chamado e nao definido', f, n.l, k, 'definido so em '+soj[k]); continue
                kl = k.lower()
                if not (kl in voc or kl in nomes or kl in locl and False or re.match(r'^[\d.\-]+$|^c_\d+$|^(persistent_)?event_target:|^(root|from|prev|this|prevprev|fromfrom)|^job_', kl) or TIT.match(k) or k in dec or pai in ('laws','de_jure_laws','law_groups','succession_laws','trigger_switch','slots','random_events','set_character_modifier','troops')) : desc[k].append((f, n.l, pai))
    for k, l in desc.items():
        for f, ln, p in l: add('aviso', 'comando desconhecido', f, ln, k, 'dentro de %s (%d usos)' % (p, len(l)))
    for (t, b), l in lidas.items():
        if b not in flags[t] and '$' not in b: add('aviso', 'flag lida e nunca gravada', l[0][0], l[0][1], b, '%s, %d leituras' % (t, len(l)))
    for i, (f, l, n) in ev.items():
        t = n.g('is_triggered_only')
        if t and t.v == 'yes' and i not in chamados: add('aviso', 'evento nunca chamado', f, l, i, 'is_triggered_only sem chamada encontrada')
    # ---- alcance das chamadas quebradas (ignora condicoes)
    usa = collections.defaultdict(set); raizes = set(); quem = {}
    ef_g = set(defs['efeito']) | set(defs['gatilho'])
    for f in todos_cod:
        for n in D[f][0].v:
            if not n.b(): continue
            i = n.g('id')
            if f.startswith('events/'): eu = 'E'+i.v if i else None
            elif f.startswith(('common/scripted_effects','common/scripted_triggers')): eu = 'S'+n.k
            else: eu = 'R'
            if eu is None: continue
            t = n.g('is_triggered_only')
            if f.startswith('events/') and not (t and t.v == 'yes'): raizes.add(eu)
            fim_l = n.l
            for x, c in n.anda():
                fim_l = max(fim_l, x.l)
                if x.k in ef_g: usa[eu].add('S'+x.k)
                if not x.b():
                    if x.v in ev and not (x.k == 'id' and c[-1].k in EVT and len(c) == 1): usa[eu].add('E'+x.v)
            quem.setdefault(f, []).append((n.l, fim_l, eu))
    visto = {'R'} | raizes; p = list(visto)
    while p:
        for y in usa[p.pop()]:
            if y not in visto: visto.add(y); p.append(y)
    for q, r_ in enumerate(reg):
        if r_[1] in ('chamada a evento inexistente','modificador inexistente','opiniao inexistente','traco inexistente','titulo inexistente','construcao inexistente','apelido inexistente','efeito do jogo base chamado e nao definido','gatilho do jogo base chamado e nao definido'):
            e = next((z for a, b, z in quem.get(r_[2], ()) if a <= r_[3] <= b), 'R')
            if e not in visto: reg[q] = ('aviso', r_[1]+' em codigo sem chamada') + r_[2:5] + (r_[5]+' | dentro de '+e[1:],)
            else: reg[q] = r_[:5] + (r_[5]+(' | dentro de '+e[1:] if e != 'R' else ''),)
    # ---- textos
    ref = collections.defaultdict(list)
    def tx(f, l, k, onde):
        if k and k not in loc and not k.startswith(('event_target','$')): ref[k].append((f, l, onde))
    for i, (f, l, n) in ev.items():
        if (n.g('hide_window') and n.g('hide_window').v == 'yes'): continue
        tr = n.g('trigger'); ia = ' (IA)' if tr and any(x.k == 'ai' and x.v == 'yes' for x in tr.todos('ai')) else ''
        for x in n.todos('desc','title'):
            if x.b():
                for y in x.todos('text'): tx(f, y.l, y.v, 'evento '+i+ia)
            else: tx(f, x.l, x.v, 'evento '+i+ia)
        for o in n.todos('option'):
            tr = o.g('trigger'); io = ia or (' (IA)' if tr and any(x.v == 'yes' for x in tr.todos('ai')) else '')
            for x in o.todos('name'):
                if x.b():
                    for y in x.todos('text'): tx(f, y.l, y.v, 'opcao de '+i+io)
                else: tx(f, x.l, x.v, 'opcao de '+i+io)
    for f in todos_cod:
        if f.startswith('history/'): continue
        for n, c in D[f][0].anda():
            if n.k in ('custom_tooltip','hidden_tooltip','fail_text') :
                if n.k == 'custom_tooltip':
                    x = n.g('text') if n.b() else n
                    if x and not x.b(): tx(f, x.l, x.v, 'custom_tooltip')
    for k, (f, n) in dec.items():
        if f in mod:
            tx(f, n.l, k, 'decisao'); tx(f, n.l, k+'_desc', 'decisao')
    for cat, sufs in (('traco',('','_desc')),('modificador',('',)),('opiniao',('',)),('apelido',('',)),('titulo',('',)),('construcao',('','_desc')),('artefato',('','_desc')),('cargo',('',)),('religiao',('',)),('cultura',('',)),('governo',('',)),('sociedade',('',))):
        for k, (f, l) in defs[cat].items():
            if f == 'common/static_modifiers.txt': continue
            for s in sufs: tx(f, l, k+s, cat)
    for k, l in ref.items():
        o = l[0][2].split(' ')[0]; g = 'aviso' if k.lower() in locl or ' ' in k or o not in ('evento','opcao','custom_tooltip','decisao','apelido','cargo','artefato','cultura') or 'dynamic_coa' in l[0][0] or l[0][2].endswith('(IA)') else 'erro'
        t = 'texto com maiuscula diferente' if k.lower() in locl else 'texto fixo no codigo' if ' ' in k else 'texto ausente: '+o+(' so de IA' if l[0][2].endswith('(IA)') else '')
        add(g, t, l[0][0], l[0][1], k, '%s (%d usos)' % (l[0][2], len(l)))
    # ---- imagens
    img = {k for k in ef if k.startswith('gfx/')}; spr = {}
    for z in glob.glob(os.path.join(L.INSTALADO, 'dlc', '*.zip')):
        with zipfile.ZipFile(z) as h:
            for i in h.namelist():
                img.add(i.lower())
                if i.lower().endswith('.gfx'):
                    for n, _ in L.analisa(h.read(i).decode('cp1252', 'replace'))[0].anda():
                        if n.k == 'name' and not n.b(): spr[n.v] = 1
    sem = {os.path.splitext(k)[0] for k in img}
    for f in em('interface/'):
        for n, c in D[f][0].anda():
            if n.k == 'name' and not n.b() and f.endswith('.gfx'): spr.setdefault(n.v, 1)
            if n.k and n.k.lower() in ('texturefile','texturefile1','texturefile2') and not n.b() and n.v:
                p = re.sub(r'/+', '/', n.v.replace('\\', '/')).lower()
                if p not in img and p not in ef:
                    if os.path.splitext(p)[0] in sem: continue
                    add('erro' if f in mod else 'aviso', 'imagem ausente' if f in mod else 'imagem ausente em interface do jogo', f, n.l, n.v, 'textura citada nao existe no mod, no jogo nem nas DLCs')
    sl = {s.lower() for s in spr}
    for f in todos_cod:
        for n, c in D[f][0].anda():
            if not n.b() and n.v.startswith('GFX_') and n.v.lower() not in sl: add('erro', 'sprite inexistente', f, n.l, n.v, n.k or '')
    band = {os.path.splitext(k.rsplit('/', 1)[1])[0] for k in ef if k.startswith('gfx/flags/') and k.count('/') == 2}
    for t, (f, l) in defs['titulo'].items():
        if t[0] != 'b' and t.lower() not in band: add('aviso', 'bandeira de titulo ausente', f, l, t, 'gfx/flags')
    # ---- historia
    P = {}
    for f in em('history/characters/'):
        for n in D[f][0].v:
            if not n.k or not n.b(): add('aviso', 'item solto em characters', f, n.l, str(n.k or n.v), ''); continue
            if n.k in P: add('erro', 'personagem duplicado', f, n.l, n.k, 'ja em %s:%d' % P[n.k][:2]); continue
            nas = mor = None
            for x in n.v:
                if x.k and DATA.match(x.k) and x.b():
                    if x.g('birth'): nas = dt(x.k)
                    if x.g('death'): mor = dt(x.k) if not mor else min(mor, dt(x.k))
                elif x.b() and x.k and x.k not in ('effect',): pass
            P[n.k] = (f, n.l, nas, mor, n)
    for f, l, i in pers:
        if i not in P: add('erro', 'personagem inexistente citado no codigo', f, l, i, '')
    for i, (f, l, nas, mor, n) in P.items():
        if not nas: add('erro', 'personagem sem nascimento', f, l, i, '')
        elif mor and mor < nas: add('erro', 'morte antes do nascimento', f, l, i, '%s < %s' % (mor, nas))
        for q in ('father','mother'):
            x = n.g(q)
            if x and not x.b() and x.v != '0':
                p = P.get(x.v)
                if not p: add('erro', 'pai ou mae inexistente', f, x.l, x.v, '%s de %s' % (q, i)); continue
                if nas and p[2] and p[2] >= nas: add('erro', 'pai ou mae mais novo que o filho', f, x.l, i, '%s %s' % (q, x.v))
                elif nas and p[2] and nas[0]-p[2][0] < 12: add('aviso', 'pai ou mae com menos de 12 anos', f, x.l, i, '%s %s' % (q, x.v))
                if nas and p[3] and (nas[0]-p[3][0])*12+nas[1]-p[3][1] > (10 if q == 'father' else 0): add('erro', 'nascido depois da morte do pai ou mae', f, x.l, i, '%s %s morreu em %s' % (q, x.v, '.'.join(map(str, p[3]))))
        dy = n.g('dynasty')
        if dy and dy.v != '0' and dy.v not in dins(D, em): add('erro', 'dinastia inexistente', f, dy.l, dy.v, 'personagem '+i)
    bms = sorted({dt(n.g('date').v) for f, n in topo('common/bookmarks/') if n.b() and n.g('date')})
    bnome = collections.defaultdict(list)
    for f, n in topo('common/bookmarks/'):
        if n.b() and n.g('date'):
            bnome[dt(n.g('date').v)].append(n.k)
            for x in n.todos('selectable_character'):
                i = x.g('id'); p = P.get(i.v) if i else None; d = dt(n.g('date').v)
                if not p: add('erro', 'personagem de cenario inexistente', f, x.l, i.v if i else '?', n.k)
                elif not p[2] or p[2] > d or (p[3] and p[3] <= d): add('erro', 'personagem de cenario morto ou nao nascido', f, x.l, i.v, '%s em %s; nasce %s, morre %s' % (n.k, n.g('date').v, p[2], p[3]))
    HT = {}; ini, fim = dt(D['common/defines.txt'][0].g('start_date').v), dt(D['common/defines.txt'][0].g('last_start_date').v)
    for f in em('history/titles/'):
        t = os.path.basename(f)[:-4]
        if t not in defs['titulo']: add('aviso', 'historia de titulo inexistente', f, 1, t, 'arquivo ignorado pelo jogo')
        h = []; s = []; ant = None
        for x in D[f][0].v:
            if x.k and DATA.match(x.k) and x.b():
                a = dt(x.k)
                for y in x.v:
                    if y.k == 'holder' and not y.b(): h.append((a, y.l, y.v))
                    if y.k in ('liege','de_jure_liege') and not y.b():
                        if y.k == 'liege': s.append((a, y.l, y.v))
                        if y.v not in ('0','---','-','') and y.v not in defs['titulo']: add('erro', 'suserano inexistente na historia', f, y.l, y.v, y.k)
            elif x.k not in (None,) or x.v: add('aviso', 'item sem data em history/titles', f, x.l, str(x.k or x.v), '')
        h.sort(key=lambda z: z[0]); s.sort(key=lambda z: z[0]); HT[t] = (f, h, s)
        for q, (a, l, v) in enumerate(h):
            if v in ('0','-',''): continue
            p = P.get(v)
            if not p: add('erro', 'dono de titulo inexistente', f, l, v, t); continue
            ate = h[q+1][0] if q+1 < len(h) else (9999, 1, 1)
            if p[2] and p[2] > a: add('erro' if ate > ini and a <= fim else 'aviso', 'dono recebe titulo antes de nascer', f, l, v, '%s em %s, nasce em %s' % (t, '.'.join(map(str, a)), '.'.join(map(str, p[2]))))
            if p[3] and p[3] < ate and max(p[3], ini) < min(ate, fim): add('aviso', 'titulo com dono morto em parte do periodo jogavel', f, l, v, '%s: morre em %s, proximo dono em %s' % (t, '.'.join(map(str, p[3])), '.'.join(map(str, ate)) if ate[0] < 9999 else 'nunca'))
    def em_data(l, d):
        r = None
        for x in l:
            if x[0] <= d: r = x
        return r
    for d in bms:
        for t, (f, h, s) in HT.items():
            if t not in defs['titulo']: continue
            x = em_data(h, d); vivo = False
            if x and x[2] not in ('0','-',''):
                p = P.get(x[2])
                if p:
                    if p[3] and p[3] == d: add('aviso', 'dono morre no dia do inicio', f, x[1], x[2], t)
                    elif p[3] and p[3] < d: add('erro', 'dono morto na data de inicio', f, x[1], x[2], '%s em %s (%s); morreu em %s' % (t, '.'.join(map(str, d)), ','.join(bnome[d]), '.'.join(map(str, p[3]))))
                    elif p[2] and p[2] > d: add('erro', 'dono nao nascido na data de inicio', f, x[1], x[2], '%s em %s (%s); nasce em %s' % (t, '.'.join(map(str, d)), ','.join(bnome[d]), '.'.join(map(str, p[2]))))
                    else: vivo = True
            if vivo:
                y = em_data(s, d)
                if y and y[2] not in ('0','-','') and y[2] in defs['titulo']:
                    z = em_data(HT.get(y[2], ('', [], []))[1], d)
                    if not z or z[2] in ('0','-',''): add('aviso', 'suserano sem dono na data de inicio', f, y[1], y[2], 'vassalo %s em %s' % (t, '.'.join(map(str, d))))
    # ---- saida
    os.makedirs(OUT, exist_ok=True); reg.sort(key=lambda r: (r[0] != 'erro', r[1], r[2], r[3]))
    cab = ['grupo','tipo','arquivo','linha','item','detalhe']
    for g in ('erro', 'aviso'):
        with open(os.path.join(OUT, {'erro':'erros.csv','aviso':'avisos.csv'}[g]), 'w', newline='', encoding='utf-8-sig') as h:
            w = csv.writer(h, delimiter=';'); w.writerow(cab); w.writerows(r for r in reg if r[0] == g)
    c = collections.Counter((r[0], r[1]) for r in reg); u = collections.defaultdict(set)
    for r in reg: u[r[0], r[1]].add(r[4])
    for k, v in sorted(c.items()): print('%-6s %6d %6d unicos  %s' % (k[0], v, len(u[k]), k[1]))
    print({k: len(v) for k, v in defs.items()}, 'eventos', len(ev), 'personagens', len(P), 'textos', len(loc), 'cenarios', len(bms))
_d = None
def dins(D, em):
    global _d
    if _d is None: _d = {n.k for f in em('common/dynasties/') for n in D[f][0].v if n.k}
    return _d
if __name__ == '__main__': main()

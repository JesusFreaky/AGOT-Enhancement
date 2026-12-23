"""Etapa 1: corte de regioes. Le auditoria/corte_alvo.json e edita mod/. O que ele nao decide sozinho sai em 'MANUAL'."""
import os, re, sys, collections, glob
import edita as X, ck2lib as L, alvo
A=alvo.le(); PROV=set(map(str,A['provincias'])); TIT=set(A['titulos']); REG=set(A['regioes']); PER=set(A['personagens'])
CON={'limit','trigger','potential','allow','modifier','is_valid','can_use','can_use_gui','can_use_title','from_potential','third_party_potential','ai_potential','is_possible','should_be_visible','post_trigger','trade_post_display_trigger','active','is_active','regent_trigger','can_join','show_as_potential','target_potential','dead_character_trigger','allowed_to_hold','can_outlaw','can_revoke','creation_requirements','condition','picture_trigger','abort','success','is_visible','ignore_potential','ai_target_filter','fallback_trigger','custom_trigger','ai_ally_potential','trigger_if'}
PAR={'regional_percentage','distance','has_alternate_start_parameter','check_variable','has_opinion_modifier','reverse_has_opinion_modifier','can_use_cb','relative_power','has_truce'}
LOG={'text','tooltip','count','factor','desc'}
manual=[]; mortos=[]; feito=collections.Counter()
def cita(n):
    """a chave ou o valor aponta para algo que sai"""
    k=n.k
    if k and (k in TIT or (k[:2]=='c_' and k[2:] in PER)): return True
    if k and k.isdigit() and k in PROV and n.b(): return not(n.p and n.p.k in('random_list','attributes','random_traits'))
    if not n.b():
        v=n.v
        if v in TIT and v[1:2]=='_': return True
        if k=='region' and v in REG: return True
        if k in('province_id','capital','location','province','who','where','target_province','holy_site') and v in PROV: return True
        if k in('character','holder','who') and v in PER and len(v)>4: return True
    return False
def ev(n,ed):
    """'F', 'T' ou None para uma condicao; poe em ed as podas internas"""
    if not n.b(): return 'F' if cita(n) else None
    if cita(n): return 'F'
    if n.k in PAR: return 'F' if any(cita(x) for x in n.anda()) else None
    if n.k in('if','else_if','else','trigger_if'):
        for x in n.v:
            if x.k!='limit' and ev(x,ed) or x.k=='limit' and any(cita(y) for y in x.anda()): manual.append((n,'if dentro de condicao'))
        return None
    r=[(x,ev(x,ed)) for x in n.v if x.k not in LOG]
    fs=[x for x,s in r if s=='F']; ts=[x for x,s in r if s=='T']; res=len(r)
    if not fs and not ts: return None
    if n.k=='OR':
        if ts: return 'T'
        if len(fs)==res: return 'F'
        ed+=[(x.a,x.z,None) for x in fs]; return None
    if n.k in('NOT','NOR'):
        if ts: return 'F'
        if len(fs)==res: return 'T'
        ed+=[(x.a,x.z,None) for x in fs]; return None
    if n.k=='NAND':
        if fs: return 'T'
    elif fs: return 'F'
    if len(ts)==res: return 'T' if n.k!='NAND' else 'F'
    ed+=[(x.a,x.z,None) for x in ts]; return None
def dentro(n): return (n.va+1,n.z-1)
def prox(n):
    s=n.p.v; i=next(j for j,x in enumerate(s) if x is n); return s[i+1] if i+1<len(s) else None
def ant(n):
    s=n.p.v; i=next(j for j,x in enumerate(s) if x is n); return s[i-1] if i else None
def tira(p,ed):
    """apaga um bloco de efeito cuja condicao nunca vale, consertando o else que o segue"""
    q=prox(p)
    if p.k in('if','else_if') and q is not None and q.k in('else','else_if'):
        if p.k=='if':
            if q.k=='else_if': ed.append((q.a,q.a+7,'if'))
            else:   # o else passa a valer sempre
                ed.append((q.a,q.a+4,'if')); ed.append((q.va+1,q.va+1,' limit = { always = yes }'))
    ed.append((p.a,p.z,None))
def cond(c,ed,arq):
    loc=[]; r=[(x,ev(x,loc)) for x in c.v if x.k not in LOG or (x.b() and x.k!='desc')]
    fs=[x for x,s in r if s=='F']; ts=[x for x,s in r if s=='T']
    if c.k in('OR','AND'): return
    if not fs:
        ed+=loc; feito['condicao podada']+=bool(loc)
        if ts:
            if len(ts)==len(r) and c.k!='modifier':
                a,z=dentro(c); ed.append((a,z,' always = yes '))
            else: ed+=[(x.a,x.z,None) for x in ts]
            feito['condicao sempre verdadeira']+=1
        return
    p=c.p; k=p.k or ''
    if c.k=='modifier' and c.g('factor') is not None: ed.append((c.a,c.z,None)); feito['peso retirado']+=1; return
    ev_top=p.p is not None and p.p.k is None and p.p.p is None
    if c.k=='limit':
        if p.b() and any(x.k in('else','else_if') and (i==0 or p.v[i-1].k not in('if','else_if')) for i,x in enumerate(p.v)): manual.append((c,'else dentro do if'))
        elif k in('if','else_if','while') or k.startswith(('any_','random_')) or k in('capital_scope','owner','location','event_target'): tira(p,ed); feito['efeito que nunca roda']+=1; vazio(p,ed); return
        else: manual.append((c,'limit em '+k))
    elif c.k=='trigger' and k=='option': ed.append((p.a,p.z,None)); feito['opcao retirada']+=1; return
    elif c.k=='trigger' and k.endswith('_event') and ev_top: mortos.append((arq,'evento',(p.g('id').v if p.g('id') else '?'),p)); return
    elif c.k in('trigger','picture_trigger') and (k in('text','desc','name','picture','title','border','tooltip') or k.isdigit()): ed.append((p.a,p.z,None)); feito['texto ou sorteio retirado']+=1; return
    elif c.k in('potential','allow','from_potential') and p.p is not None and (p.p.k or '').endswith('decisions'): mortos.append((arq,'decisao',p.k,p)); return
    a,z=dentro(c); ed.append((a,z,' always = no ')); feito['condicao sempre falsa']+=1; mortos.append((arq,'nunca vale','%s > %s'%(k,c.k),None))
SEMEF={'limit','trigger','text','tooltip','factor','modifier','name'}
def vazio(n,ed):
    """se o pai ficou sem efeito nenhum, sai tambem"""
    p=n.p
    if p is None or p.k is None: return
    mortas={(a,z) for a,z,t in ed if t is None}
    if any(x.k not in SEMEF and (x.a,x.z) not in mortas for x in p.v): return
    if p.k in('if','else_if','hidden_tooltip','custom_tooltip','while') or p.k.isdigit() or p.k.startswith(('any_','random_')) and p.k!='random_list': tira(p,ed); vazio(p,ed)
    elif p.k=='else' or p.k=='random_list': ed.append((p.a,p.z,None)); vazio(p,ed)
    elif p.k in('immediate','option'): manual.append((p,'ficou vazio'))
def efeito(n,ed,arq):
    for c in n.v if n.b() else ():
        if c.k in CON and c.b(): cond(c,ed,arq); continue
        if cita(c):
            if n.k=='new_character' and (arq.endswith('unoccupied_province_events.txt') or arq.endswith('wildfire_events.txt')):
                q=ant(n); ed.append((n.a,n.z,None))
                if q is not None and q.k.startswith('create_'): ed.append((q.a,q.z,None))
                feito['personagem que nao e mais criado']+=1; break
            ed.append((c.a,c.z,None)); feito['efeito retirado']+=1; vazio(c,ed); continue
        efeito(c,ed,arq)
def arquivo(f,ed0=()):
    p=os.path.join(L.MOD,f); t=X.le(p); R=X.arv(t); ed=list(ed0)
    if 'scripted_triggers' in f:
        for c in R.v:
            if c.b(): cond(c,ed,f)
    else: efeito(R,ed,f)
    return t,R,ed

"""Edicao de scripts por trecho exato: preserva codificacao, comentarios e fins de linha (texto em latin-1 = bytes)."""
import re, os
TOK=re.compile(r'#[^\n]*|"[^"\n]*"|"[^"\n]*(?=\n|$)|[{}]|[<>=!]=|[=<>]|[^\s{}=<>#"]+')
OPS={'=','==','<','>','<=','>=','!='}
class T:
    __slots__=('k','v','a','z','l','p','va')   # chave, valor(texto ou lista), inicio, fim, linha, pai, inicio do valor
    def __init__(s,k,v,a,z,l,p,va): s.k,s.v,s.a,s.z,s.l,s.p,s.va=k,v,a,z,l,p,va
    def b(s): return isinstance(s.v,list)
    def g(s,k): return next((x for x in s.v if x.k==k),None) if s.b() else None
    def pais(s):
        r=[]; q=s.p
        while q is not None and q.k is not None or (q is not None and q.p is not None): r.append(q); q=q.p
        return r
    def anda(s):
        p=list(reversed(s.v)) if s.b() else []
        while p:
            n=p.pop(); yield n
            if n.b(): p.extend(reversed(n.v))
def le(p): return open(p,'rb').read().decode('latin-1')
def grava(p,t): open(p,'wb').write(t.encode('latin-1'))
def arv(t):
    raiz=T(None,[],0,len(t),0,None,0); at=raiz; pend=None; op=False; l=1; pos=0
    for m in TOK.finditer(t):
        s=m.group(); a,z=m.span(); l+=t.count('\n',pos,a); pos=a
        if s[0]=='#': continue
        if s=='{':
            if pend and op: n=T(pend[0],[],pend[1],0,pend[3],at,a)
            else:
                if pend: at.v.append(T(None,pend[0],pend[1],pend[2],pend[3],at,pend[1]))
                n=T(None,[],a,0,l,at,a)
            at.v.append(n); at=n; pend=None; op=False
        elif s=='}':
            if pend: at.v.append(T(None,pend[0],pend[1],pend[2],pend[3],at,pend[1]))
            pend=None; op=False
            if at.p is not None: at.z=z; at=at.p
        elif s in OPS: op=bool(pend)
        else:
            v=s.strip('"')
            if pend and op: at.v.append(T(pend[0],v,pend[1],z,pend[3],at,a)); pend=None; op=False
            else:
                if pend: at.v.append(T(None,pend[0],pend[1],pend[2],pend[3],at,pend[1]))
                pend=(v,a,z,l)
    if pend: at.v.append(T(None,pend[0],pend[1],pend[2],pend[3],at,pend[1]))
    return raiz
def aplica(t,ed):
    """ed: lista (a,z,novo). novo=None apaga, com a linha inteira se ela ficar vazia. Trechos dentro de outro sao ignorados."""
    ed=sorted(set(ed),key=lambda e:(e[0],-e[1])); out=[]; pos=0
    for a,z,n in ed:
        if a<pos: continue
        if n is None:
            i=a
            while i>0 and t[i-1] in ' \t': i-=1
            j=z
            while j<len(t) and t[j] in ' \t': j+=1
            c=t[j:j+1]=='#'
            if (i==0 or t[i-1]=='\n') and (c or j>=len(t) or t[j] in '\r\n'):
                k=t.find('\n',j); k=len(t) if k<0 else k+1
                a,z=max(i,pos),k
            n=''
        out.append(t[pos:a]); out.append(n); pos=z
    out.append(t[pos:]); return ''.join(out)
TR={'limit','trigger','potential','allow','modifier','is_valid','can_use','can_use_gui','can_use_title','conditions','break','from_potential','third_party_potential','ai_potential','is_possible','should_be_visible','NOT','NOR','AND','OR','NAND','post_trigger','trade_post_display_trigger','active','is_active','regent_trigger','can_join','show_as_potential','crownlaw_title','ignore_potential','target_potential','dead_character_trigger','while_trigger','allowed_to_hold','can_outlaw','can_revoke','chance','weight_multiplier','mean_time_to_happen','ai_will_do','factor','creation_requirements','ai_check_interval_trigger','potency','condition','picture_trigger','abort','success','potential_creator','is_visible','allow_trigger','hide_name_trigger','fallback','extra_conditions'}
EF={'immediate','option','effect','on_success','on_success_title','on_fail','on_fail_title','on_reverse_demand','on_reverse_demand_title','on_add','on_add_title','on_attacker_leader_death','on_defender_leader_death','on_thirdparty_death','on_invalidation','on_action','hidden_tooltip_effect','after','random_list','random','on_execute','on_spawn','else_effect','creator','abort_effect','on_success_posttitle','gain_effect','create_character','if','else','else_if','while'}
def ctx(n,arq):
    q=n.p; ant=n
    while q is not None and (q.k is not None or q.p is not None):
        if q.k in TR: return 'T'
        if q.k in EF: return 'E'
        q=q.p
    a=arq.lower()
    if 'scripted_triggers' in a: return 'T'
    if 'scripted_effects' in a: return 'E'
    return '?'

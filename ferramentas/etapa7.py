"""Etapa 6: corrige os erros que restavam na auditoria. Uso: python etapa7.py [--grava]"""
import os,sys,re,subprocess,collections
import ck2lib as L, alvo
alvo.le=lambda: dict(provincias=[],titulos=[],regioes=[],personagens=[])
import edita as X, cortar as C, etapa1 as E
C.TIT.clear(); TX=E.TX; n=collections.Counter()
TROCA={'38182':'38282','38188':'38288','38190':'38290','20613':'20313'}
TIRA={'MNM.1213','SoA.3019','HF.25070','MNM.6260','MNM.6950','andal.2','andal.6','andal.7','andal.59'}
def nl(f): return '\r\n' if '\r\n' in TX[f] else '\n'
def chamadas():
    for f in TX:
        if not f.startswith(('events/','common/','decisions/')) or not any(i in TX[f] for i in list(TROCA)+list(TIRA)+['142']): continue
        ed=[]
        for x in X.arv(TX[f]).anda():
            p=x.p
            if x.k!='id' or x.b() or p.p is None or not p.p.k or not (p.k or '').endswith('event'): continue
            if x.v in TROCA: s=TX[f][x.a:x.z]; ed.append((x.a,x.z,s.replace(x.v,TROCA[x.v]))); n['chamada para o ID certo']+=1
            elif x.v=='142' and f.endswith('bankruptcy_events.txt'): s=TX[f][x.a:x.z]; ed.append((x.a,x.z,s.replace('142','bankruptcy.142'))); n['chamada para o ID certo']+=1
            elif x.v in TIRA:
                ed.append((p.a,p.z,None)); n['chamada sem destino retirada']+=1
                q=p.p
                if q.k=='random' and not any(y is not p and y.k not in('chance','modifier') for y in q.v): ed[-1]=(q.a,q.z,None); C.vazio(q,ed)
                else: C.vazio(p,ed)
        if ed: TX[f]=X.aplica(TX[f],dedup(ed))
def dedup(ed):
    """tira o que ja esta dentro de outro trecho apagado"""
    ap=[(a,z) for a,z,t in ed if t is None]; o=[]
    for e in sorted(set(ed)):
        if any((a,z)!=(e[0],e[1]) and a<=e[0] and e[1]<=z for a,z in ap): continue
        o.append(e)
    return o
def bloco(f,cond,oque,minimo=1):
    ed=[]
    for x in X.arv(TX[f]).anda():
        if cond(x): ed.append((x.a,x.z,None)); C.vazio(x,ed)
    assert len(ed)>=minimo,(f,oque,len(ed)); TX[f]=X.aplica(TX[f],dedup(ed)); n[oque]+=len(ed)
def cita(x,v): return any(not y.b() and y.v in v for y in x.anda())
def texto(f,a,b,q=1):
    a=a.replace('\n',nl(f)); b=b.replace('\n',nl(f)); assert TX[f].count(a)==q,(f,a,TX[f].count(a)); TX[f]=TX[f].replace(a,b); n['troca de texto']+=q
LOC=[]
def main():
    E.carrega(); chamadas()
    s=subprocess.run(['git','show','e85e4a7:mod/AGOT Enhancement/events/bankruptcy_events.txt'],capture_output=True,cwd=L.REPO).stdout.decode('cp1252')
    e=next(x for x in X.arv(s).v if x.b() and x.g('id') and x.g('id').v=='bankruptcy.142'); f=next(k for k in TX if k.endswith('/bankruptcy_events.txt'))
    TX[f]=TX[f].rstrip()+nl(f)*2+s[e.a:e.z].replace('\r\n','\n').replace('\n',nl(f))+nl(f)
    fa=next(k for k in TX if k.endswith('HF_alternate_start_events.txt')); fw=next(k for k in TX if k.endswith('HF_warrior_lodge_mission_events.txt'))
    bloco(fa,lambda x:x.k=='if' and x.g('add_building') and x.g('add_building').v in('no_harbor_1','no_fishing_village_1'),'predio nomade que nao existe',2)
    texto(fa,'ct_shipyard_1','ct_port_1',2); texto(fw,'ct_shipyard_1','ct_port_1',3)
    se='common/scripted_effects/00_scripted_effects.txt'
    lo={'warrior_lodge_'+z for z in('baltic','slavic','west_african','zun','hellenic')}
    bloco(se,lambda x:x.k=='if' and x.g('join_society') and x.g('join_society').v in lo,'ramo de sociedade que nao existe',5)
    bloco(se,lambda x:x.k=='if' and x.g('add_trait') and x.g('add_trait').v=='winter_soldier','ramo de traco que nao existe',1)
    st='common/scripted_triggers/00_scripted_triggers.txt'
    bloco(st,lambda x:x.k=='NOT' and x.v and any(y.k in('c_189','c_49174413') for y in x.v),'personagem que nao existe',2)
    va=next(k for k in TX if k.endswith('/valyria_events.txt')); texto(va,'religion="ruins"','religion="ruin_rel"')
    ps='common/scripted_score_values/01_scripted_score_values_papal_ai_behavior.txt'; T2={'k_papal_state','d_fraticelli'}
    bloco(ps,lambda x:x.k=='additive_modifier' and x.g('localisation_key') and x.g('localisation_key').v=='POPE_AIREASON_MODIFIER_RULER_PROTECTS_ANTIPOPE','condicao com titulo do Papa')
    bloco(ps,lambda x:x.k=='FROM' and x.b() and len(x.v)==1 and x.v[0].k=='NOR' and all(not y.b() and y.v in T2 for y in x.v[0].v),'condicao com titulo do Papa')
    gr=next(k for k in TX if k.endswith('/game_rule_events.txt')); bloco(gr,lambda x:x.k=='NOT' and x.b() and len(x.v)==1 and not x.v[0].b() and x.v[0].v=='k_papal_state','condicao com titulo do Papa',4)
    co=next(k for k in TX if k.endswith('/HF_coronation_events.txt')); bloco(co,lambda x:x.k=='modifier' and x.g('has_landed_title') and x.g('has_landed_title').v=='e_hre','condicao com titulo do Papa')
    bl='common/bloodlines/02_earned_bloodlines.txt'; TX[bl]=re.sub(r'GFX_bloodlines_symbol_pagan\b','GFX_bloodlines_symbol_generic_pagan',TX[bl]); n['imagem certa']+=2
    for g,a,b in(('scenario_events.txt','GFX_evt_monk_illuminating_book','GFX_evt_monastery_monks'),('soa_misc_religious_events.txt','GFX_evt_burning_house_muslim','GFX_evt_burning_house'),('soa_misc_religious_events.txt','GFX_evt_marriage_zoroastrian','GFX_evt_marriage')):
        k=next(z for z in TX if z.endswith('/'+g)); TX[k],q=re.subn(a+r'\b',b,TX[k]); assert q==1,(a,q); n['imagem certa']+=1
    nk=next(k for k in TX if k.endswith('/AGOT_nicknames.txt')); TX[nk]=TX[nk].rstrip()+nl(nk)+'nick_the_thrice_hanged = {}'+nl(nk)
    # interface
    for f,a,b in(('interface/AGOT_treasury.gfx','GFX_lead_link "','GFX_lead_link"'),('interface/AGOT_treasury.gfx','lead_link .tga','lead_link.tga')):
        G.setdefault(f,X.le(os.path.join(L.MOD,f))); assert G[f].count(a)==1,a; G[f]=G[f].replace(a,b); n['imagem certa']+=1
    f='interface/AGOT_decision_icons.gfx'; t=X.le(os.path.join(L.MOD,f)); i=t.index('decision_icon_craft_a_weirwood_weapon.tga'); a=t.rfind('spriteType',0,i); z=t.index('}',i)+1; a=t.rfind('\n',0,a)+1; z=t.index('\n',z)+1; assert t[a:z].count('spriteType')==1; G[f]=t[:a]+t[z:]; n['imagem certa']+=1
    csv(); mud=[f for f in TX if TX[f]!=E.ORIG[f]]; print(dict(n)); print(len(mud),mud); print('vazios',[(m[0].l,m[0].k) for m in C.manual])
    if '--grava' in sys.argv:
        for f in mud: X.grava(os.path.join(L.MOD,f),TX[f])
        for f in G: X.grava(os.path.join(L.MOD,f),G[f])
        X.grava(os.path.join(L.MOD,'localisation','00_agot_enhancement.csv'),'#CODE;ENGLISH;FRENCH;GERMAN;;SPANISH;;;;;;;;;x\r\n'+''.join('%s;%s;%s;%s;;%s;;;;;;;;;x\r\n'%(k,v,v,v,v) for k,v in LOC))
G={}
def csv():
    t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'textos_novos.txt'),encoding='utf-8').read()
    for li in t.split('\n'):
        if li and li[0]!='#': k,v=li.split('|',1); assert ';' not in v,k; LOC.append((k,v))
    assert len({k for k,_ in LOC})==len(LOC)
if __name__=='__main__': main()

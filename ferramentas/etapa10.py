"""Erros certos da revisao de sistemas: torneios, alquimista, eventos sem chamada e marcas escondidas sem uso."""
import os,sys,re,ck2lib as L,edita as X
def P(f): return os.path.join(L.MOD,f)
def ev(t,i): return next(n for n in X.arv(t).v if n.b() and n.g('id') is not None and n.g('id').v==i)
def lin(t,n): return t[t.rfind('\n',0,n.a)+1:n.a]
def nl(t): return '\r\n' if '\r\n' in t else '\n'
def torneios():
    for f,i,op,m in(('events/tournament_events.txt','70001','EVTOPTB70001','tourny_in_progress'),('events/northern_melee_events.txt','northern_melee.3',None,'tourny_in_progress'),('events/archery_events.txt','archery.2','EVTOPTB70001','archery_tourny_in_progress')):
        t=X.le(P(f)); e=ev(t,i); O=[o for o in e.v if o.k=='option' and any(x.k=='clr_character_flag' and x.v=='do_not_disturb' for x in o.v)]; assert len(O)==1,(i,len(O))
        assert op is None or O[0].g('name').v==op
        c=next(x for x in O[0].v if x.k=='clr_character_flag' and x.v=='do_not_disturb'); ed=[(c.z,c.z,nl(t)+lin(t,c)+'clr_character_flag = '+m)]
        if i=='archery.2':
            d=[x.g('days') for x in e.anda() if x.k=='character_event' and x.g('id').v=='archery.999']; assert len(d)==2 and all(y.v=='500' for y in d); ed+=[(y.va,y.z,'320') for y in d]
        X.grava(P(f),X.aplica(t,ed)); print(i,'ok')
def alquimista():
    f='decisions/wildfire_decisions.txt'; t=X.le(P(f)); d=next(n for n in X.arv(t).anda() if n.k=='hire_alchemist'); a=d.g('allow').v[0]; n=nl(t); i=lin(t,a)
    s=''.join('conditional_tooltip = {%s\ttrigger = { society_rank == %d }%s\twealth = %d%s}%s'%(n+i,r,n+i,w,n+i,n+i) for r,w in((1,50),(2,30),(3,15)))
    X.grava(P(f),t[:a.a]+s+t[a.a:]); print('alquimista ok')
def limpeza():
    for f,i in(('hf_warrior_lodge_legends_events','HF.12104'),('HF_warrior_lodge_powers_events','HF.25020'),('hf_warrior_lodge_war_aid_events','HF.50106'),('mnm_hermetics_events','MNM.1852'),('essos_events','essos.161'),('HF_battle_events','HFP.11041')):
        p=P('events/'+f+'.txt'); t=X.le(p); e=next(n for n in X.arv(t).v if n.b() and n.g('id') is not None and n.g('id').v.rstrip(';')==i); X.grava(p,X.aplica(t,[(e.a,e.z,None)])); print('fora',i)
    for f,m in(('adventures_the_old_gods','planning_duchy_adventure'),('hunting_events','grand_hunt_timer'),('oldgods_mongol_events','held_nerge_timer'),('rumours_events','laughing_timer')):
        p=P('events/'+f+'.txt'); t=X.le(p); q=[n for n in X.arv(t).anda() if n.k=='add_character_modifier' and n.g('name') is not None and n.g('name').v==m]; assert len(q)==1; n=q[0]
        while n.p.k=='hidden_tooltip' and len(n.p.v)==1: n=n.p
        X.grava(p,X.aplica(t,[(n.a,n.z,None)])); print('marca',m)
        for g in os.listdir(P('common/event_modifiers')):
            p=P('common/event_modifiers/'+g); t=X.le(p); q=[n for n in X.arv(t).v if n.k==m]
            if q: X.grava(p,X.aplica(t,[(n.a,n.z,None) for n in q])); print('  definicao em',g,[x.k for x in q[0].v])
if __name__=='__main__': {'torneios':torneios,'alquimista':alquimista,'limpeza':limpeza}[sys.argv[1]]()

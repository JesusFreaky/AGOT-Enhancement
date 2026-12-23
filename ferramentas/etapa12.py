"""Precos do aco valiriano aprovados por Arthur em 22/12/2026. Uso: etapa12.py mercador|ferreiro|forja"""
import sys,re,edita as X
from etapa10 import P,ev,lin,nl
V=P('events/valyrian_steel_events.txt')
def op(e,n): return next(o for o in e.v if o.k=='option' and o.g('name') is not None and o.g('name').v==n)
def num(n,novo): return (n.va,n.z,str(novo))
def mercador():
    t=X.le(V); e=ev(t,'250281'); o=e.g('trigger').g('OR'); assert o.v[0].v=='500'; ed=[(o.a,o.z,'wealth = 2500')]
    a=op(e,'EVTOPTA250281').g('trigger').v[-1]; ed.append((a.z,a.z,nl(t)+lin(t,a)+'wealth = 2550'))
    b=op(e,'EVTOPTB250281').g('wealth'); assert b.v=='-750'; ed.append(num(b,-2500))
    w=[n for n in ev(t,'250282').anda() if n.k=='wealth' and n.v=='750']; assert len(w)==1; ed.append(num(w[0],2500))
    w=[n for n in ev(t,'250284').anda() if n.k=='wealth' and n.v=='-750']; assert len(w)==1; ed.append(num(w[0],-2500)); X.grava(V,X.aplica(t,ed))
    p=P('localisation/00_valyrian_steel.csv'); t=X.le(p); m=re.search(r'(?m)^TOOLTIP250281B;[^\r\n]*',t); print(m.group().count('750')); X.grava(p,t[:m.start()]+m.group().replace('750','2500')+t[m.end():])
def ferreiro():
    p=P('events/wikid.txt'); t=X.le(p); e=ev(t,'wikid.320'); c=op(e,'EVTOPTCwikid.320'); o=c.g('trigger').g('OR'); w=c.g('wealth'); assert w.v=='-600'
    r=e.g('immediate').g('random'); m=r.g('modifier'); i=lin(t,m); n=nl(t)
    s=('modifier = {%s\tfactor = 0%s\tNOT = { wealth = 1000 }%s\tNOT = { monthly_income = 25 }%s}'%((n+i,)*4))+n+i
    X.grava(p,X.aplica(t,[(o.a,o.z,'wealth = 2500'),num(w,-2500),(m.a,m.a,s)]))
def forja():
    p=P('decisions/valyrian_steel_decisions.txt'); t=X.le(p); d=next(n for n in X.arv(t).anda() if n.k=='forge_valyrian_steel' and n.b()); a,b=d.g('allow').g('wealth'),d.g('effect').g('wealth'); assert (a.v,b.v)==('400','-400')
    X.grava(p,X.aplica(t,[num(a,1500),num(b,-1500)])); t=X.le(V); e=ev(t,'valyrian_steel.190'); ed=[]
    for o,v in(('B','400'),('C','200')):
        x=op(e,'EVTOPT%svalyrian_steel.190'%o); assert x.g('wealth').v=='-'+v; q=next(n for n in x.g('trigger').v if n.k=='OR'); ed.append((q.a,q.z,'wealth = '+v))
    X.grava(V,X.aplica(t,ed))
def armadura():
    p=P('events/wikid.txt'); t=X.le(p); e=ev(t,'wikid.320'); d=op(e,'EVTOPTDwikid.320'); o=d.g('trigger').g('OR'); w=d.g('wealth'); assert w.v=='-1200'
    m=e.g('immediate').g('random').g('modifier'); q=[n for n in m.v if n.k=='NOT']; assert len(q)==2 and q[0].g('wealth').v=='1000'
    X.grava(p,X.aplica(t,[(o.a,o.z,'wealth = 3000'),num(w,-3000),num(q[0].g('wealth'),2500),(q[1].a,q[1].z,None)]))
if __name__=='__main__': globals()[sys.argv[1]]()

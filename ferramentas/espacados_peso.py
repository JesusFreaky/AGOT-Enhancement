"""Condicoes testadas por ano, antes e depois de espacar (mesma conta de eventos.py). Grava auditoria/espacados_peso.json"""
import json,os,collections,alcance as A,pulsos as P,ck2lib as L
from espacar import DADOS
def main():
    m,ef=A.carrega(); pop=P.foto(m.D,P.DATAS[2]); pl=P.pulsos(m); J=json.load(open(DADOS))
    mt=[i for i,(f,n) in m.ev.items() if not(n.g('is_triggered_only') and n.g('is_triggered_only').v=='yes')]
    r=P.medir(m,pop,mt+[x[0] for x in pl]); ger=len(pop); gov=sum(p['tier']>=1 for p in pop); vez=(gov*365/20+(ger-gov)*365/50)/ger
    pul=collections.Counter()
    for i,o,l,w in pl:
        if i in r: a,b,c,cus,im,op=r[i]; pul[o,i in J]+=P.FREQ[o]*(cus+(c*(im+op) if l=='sempre' else 0))
    so=sum(r[i][3]*(365/20 if m.ev[i][1].k=='province_event' else vez) for i in mt if i in r); an={i:r[i][3]*vez for i in J}; de={i:r[i][3]*12/J[i]['T'] for i in J}
    assert not set(J)&set(mt) and len({x[0] for x in pl if x[0] in J})==len(J)
    print('vivos',ger,'vezes/ano',round(vez,1)); print('sozinhos antes',round(so+sum(an.values())),'depois',round(so)); print('movidos',round(sum(an.values())),'->',round(sum(de.values())))
    for o in P.FREQ: print(o,round(pul[o,False]),'+',round(pul[o,True]))
    json.dump({i:(round(an[i]),round(de[i])) for i in J},open(os.path.join(L.REPO,'auditoria','espacados_peso.json'),'w'))
    print(sorted(((round(so_),i) for i in mt if i in r for so_ in [r[i][3]*vez]),reverse=True)[:14])
if __name__=='__main__': main()

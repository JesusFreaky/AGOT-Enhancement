"""Congela em auditoria/corte_alvo.json o que sai no corte de regioes. Rodar so sobre a base (v0.1.0)."""
import csv, os, json, re
import ck2lib as L, corte as K, fronteira as F
ARQ=os.path.join(L.REPO,'auditoria','corte_alvo.json')
PATRICIOS={'b_adiur','b_brenaris','b_ennyrion','b_nahion','b_paenohrin','b_vhassorlan'}   # casas das republicas de Asshai e Gogossos
def le(): return json.load(open(ARQ,encoding='utf-8'))
def main():
    ef,D,pais,prov=F.base(); cut={p for p,(t,_,_) in prov.items() if F.cortado(pais,t)}; ct={t for t in pais if F.cortado(pais,t)}|PATRICIOS|{'k_naath','e_dawn'}
    cand={x['id'] for x in csv.DictReader(open(os.path.join(L.REPO,'auditoria','corte_personagens.csv'),encoding='utf-8-sig'),delimiter=';')}-{'999006666'}
    C=K.pers(D); fora={}
    for f in D:
        if f.startswith('history/titles/'):
            t=f[15:-4]
            for x,_ in D[f][0].anda():
                if x.k=='holder' and not x.b(): fora.setdefault(x.v,set()).add(t)
    for i,s in fora.items():
        if i in C and s&ct and s<=ct: cand.add(i)
    muda=True
    while muda:   # filhos sem titulo de quem sai
        muda=False
        for i,(n,f) in C.items():
            if i not in cand and not fora.get(i) and f.split('/')[-1] in('asshai.txt','basilisk islands.txt') and any(x.k in('father','mother') and not x.b() and x.v in cand for x,_ in n.anda()): cand.add(i); muda=True
    reg={n.k:n for n in D['map/geographical_region.txt'][0].v}; memo={}
    def P(k):
        if k in memo: return memo[k]
        s=set()
        for x in reg[k].v:
            for y in x.v:
                if x.k=='regions': s|=P(y.v)
                elif x.k=='provinces': s.add(int(y.v))
                else: s|={p for p,(t,_,_) in prov.items() if t==y.v or y.v in pais.get(t,[])}
        memo[k]=s; return s
    rc=sorted(k for k in reg if P(k)&prov.keys() and P(k)&prov.keys()<=cut)
    laco=[(i,f,x.l,x.k,x.v) for i,(n,f) in C.items() if i not in cand for x,_ in n.anda() if not x.b() and x.v in cand and x.k not in('id','name','dynasty')]
    json.dump(dict(provincias=sorted(cut),titulos=sorted(ct),regioes=rc,personagens=sorted(cand)),open(ARQ,'w',encoding='utf-8'),indent=0)
    print(len(cut),len(ct),len(rc),len(cand),'lacos restantes',laco,'mistos',[(i,sorted(s-ct)) for i,s in fora.items() if s&ct and s-ct])
if __name__=='__main__': main()

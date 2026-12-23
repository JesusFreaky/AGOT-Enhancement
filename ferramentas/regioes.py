"""Peso de cada imperio e reino de jure: condados, titulos, personagens e donos nas datas de inicio."""
import ck2lib as L, csv, os, re, collections
T=re.compile(r"^[ekdcb]_"); DT=re.compile(r'^\d+\.\d+\.\d+$')
dt=lambda s: tuple(map(int,s.split('.')))
def main():
    ef,D=L.scripts('efetivo'); cam={}
    for f in sorted(D):
        if f.startswith('common/landed_titles/'):
            for n,c in D[f][0].anda():
                if n.k and n.b() and T.match(n.k) and all(p.k is None or T.match(p.k) for p in c): 
                    pais=[p.k for p in c if p.k]
                    if n.k not in cam or len(pais)>len(cam[n.k]): cam[n.k]=pais
    cult=collections.Counter(); C={}
    for f in D:
        if f.startswith('history/characters/'):
            for n in D[f][0].v:
                if n.b() and n.k:
                    b=[dt(x.k) for x in n.v if x.k and DT.match(x.k) and x.b() and x.g('birth')]; m=[dt(x.k) for x in n.v if x.k and DT.match(x.k) and x.b() and x.g('death')]
                    C[n.k]=(b[0] if b else (0,),m[0] if m else (9999,),n.g('culture').v if n.g('culture') else '')
    R=collections.defaultdict(collections.Counter); donos=collections.defaultdict(set); cul=collections.defaultdict(collections.Counter)
    prov={}
    for f in D:
        if f.startswith('history/provinces/'):
            t=D[f][0].g('title')
            if t: prov[t.v]=D[f][0]
    for t,p in cam.items():
        for g in ([p[0]] if p else [t]) + ([p[1]] if len(p)>1 and p[0][0]=='e' else []) :
            R[g][t[0]]+=1
            if t in prov:
                R[g]['prov']+=1; c=prov[t].g('culture'); 
                if c: cul[g][c.v]+=1
        f='history/titles/%s.txt'%t
        if f in D:
            for x in D[f][0].v:
                if x.b():
                    for h in x.todos('holder'):
                        if not h.b():
                            for g in ([p[0]] if p else [t]) + ([p[1]] if len(p)>1 and p[0][0]=='e' else []): donos[g].add(h.v)
    pc=collections.Counter(v[2] for v in C.values()); viv={d:collections.Counter(v[2] for v in C.values() if v[0]<=d<v[1]) for d in ((7898,1,1),(8282,9,15),(8299,3,3))}
    out=[(g,r['prov'],r['k'],r['d'],r['c'],r['b'],len(donos[g]),', '.join('%s %d'%z for z in cul[g].most_common(5))) for g,r in R.items() if r['prov']]
    out.sort(key=lambda r:-r[1])
    with open('auditoria/regioes.csv' if os.path.isdir('auditoria') else os.path.join(L.REPO,'auditoria','regioes.csv'),'w',newline='',encoding='utf-8-sig') as h:
        w=csv.writer(h,delimiter=';'); w.writerow(['regiao_de_jure','provincias','reinos','ducados','condados','baronias','donos_historicos','culturas']); w.writerows(out)
    print('provincias com titulo',len(prov),'personagens',len(C)); 
    for r in out:
        if r[0][0]=='e' or r[1]>=8: print(*r,sep=' | ')
    print('vivos por data',{k:sum(v.values()) for k,v in viv.items()}); print(pc.most_common(45)); print(viv[(8299,3,3)].most_common(30))
main() if __name__=='__main__' else None

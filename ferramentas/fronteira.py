"""Provincias por reino de jure e vizinhas entre a area do corte e a que fica (adjacencias lidas de provinces.bmp)."""
import ck2lib as L, os, re, csv, collections, struct
T=re.compile(r'^[ekdcb]_'); M=L.MOD
CORTE={'e_yi_ti','e_jkhalasar','k_jogos_nhai','k_jhogwin','k_asshai','k_leng','k_moraq','k_asabhad','k_nghai','k_basilisk_isles','k_sothoryos','d_jade_gate','c_great_sand_road'}
def defs():
    r={};n={}
    for l in L.ler(os.path.join(M,'map','definition.csv')).split('\n')[1:]:
        p=l.split(';')
        if len(p)>4 and p[0].isdigit(): r[(int(p[1]),int(p[2]),int(p[3]))]=int(p[0]); n[int(p[0])]=p[4]
    return r,n
def adj(r):
    """vizinhanca por pixel e tambem as travessias do adjacencies.csv"""
    b=open(os.path.join(M,'map','provinces.bmp'),'rb').read(); off,=struct.unpack_from('<I',b,10); w,h=struct.unpack_from('<ii',b,18); bpp,=struct.unpack_from('<H',b,28)
    assert bpp==24,bpp
    st=(w*3+3)//4*4; A=collections.defaultdict(collections.Counter); cen=collections.defaultdict(lambda:[0,0,0]); ant=None
    for y in range(abs(h)):
        o=off+y*st; lin=b[o:o+w*3]; row=[r.get((lin[i+2],lin[i+1],lin[i]),0) for i in range(0,w*3,3)]
        for x in range(w):
            p=row[x]; c=cen[p]; c[0]+=1;c[1]+=x;c[2]+=y
            if x and row[x-1]!=p: A[p][row[x-1]]+=1;A[row[x-1]][p]+=1
            if ant and ant[x]!=p: A[p][ant[x]]+=1;A[ant[x]][p]+=1
        ant=row
    tr=[]
    for l in L.ler(os.path.join(M,'map','adjacencies.csv')).split('\n')[1:]:
        p=l.split(';')
        if len(p)>3 and p[0].isdigit() and p[1].isdigit(): tr.append((int(p[0]),int(p[1]),p[2],p[3]))
    return A,cen,tr,w
def base():
    ef,D=L.scripts('efetivo'); pais={}
    for f in sorted(D):
        if f.startswith('common/landed_titles/') :
            for n,c in D[f][0].anda():
                if n.k and n.b() and T.match(n.k) and all(p.k is None or T.match(p.k) for p in c):
                    q=[p.k for p in c if p.k]
                    if n.k not in pais or len(q)>len(pais[n.k]): pais[n.k]=q
    prov={}
    for f in D:
        m=re.match(r'history/provinces/(\d+)',f)
        if m and D[f][0].g('title'): prov[int(m[1])]=(D[f][0].g('title').v,D[f][0],f)
    return ef,D,pais,prov
def reino(pais,t): return next((x for x in reversed(pais.get(t,[])) if x[0]=='k'),None) or (pais.get(t) or [None])[0]
def cortado(pais,t): return t in CORTE or any(x in CORTE for x in pais.get(t,[]))
def main():
    r,nom=defs(); ef,D,pais,prov=base(); A,cen,tr,w=adj(r)
    cut={p for p,(t,_,_) in prov.items() if cortado(pais,t)}
    print('corte',len(cut),'fica',len(prov)-len(cut),'largura mapa',w)
    por=collections.defaultdict(list)
    for p in sorted(prov): por[reino(pais,prov[p][0])].append(p)
    d=lambda p:'%d %s(%s,%s) x=%d'%(p,nom.get(p),prov[p][0] if p in prov else '-',reino(pais,prov[p][0]) if p in prov else 'mar/ermo',cen[p][1]//max(1,cen[p][0]))
    for k in ('k_hyrkoon','k_qarth','k_ibben','k_lhazar','k_nghai','k_jhogwin','k_jogos_nhai','k_asabhad','k_trader_town','k_moraq','k_leng','k_asshai','k_basilisk_isles','k_sothoryos','k_summer_islands','k_the_five_forts','k_sarnor','k_ifeqevron'):
        print('##',k,'CORTE' if por[k] and por[k][0] in cut else 'fica'); print('; '.join('%d %s/%s/%s x%d'%(p,nom.get(p),prov[p][0],(pais.get(prov[p][0]) or ['?'])[-1],cen[p][1]//max(1,cen[p][0])) for p in por[k]))
    print('## fronteira terrestre')
    for p in sorted(prov):
        if p not in cut:
            v=[q for q in A[p] if q in cut]
            if v: print(d(p),'<->',[d(q) for q in v])
    print('## travessias corte/fica'); 
    for a,b,t,x in tr:
        if (a in cut)!=(b in cut) and (a in prov and b in prov): print(d(a),'<->',d(b),t,x)
    lim=min(cen[p][1]//cen[p][0] for p in cut if cen[p][0] and reino(pais,prov[p][0]) not in('k_basilisk_isles','k_sothoryos'))
    print('x minimo do corte',lim); print('ficam a leste:',[d(p) for p in prov if p not in cut and cen[p][0] and cen[p][1]//cen[p][0]>=lim-40])
    print('sem pixels:',sum(1 for p in nom if not cen[p][0]),'com titulo e sem pixels',[p for p in prov if not cen[p][0]])
if __name__=='__main__': main()

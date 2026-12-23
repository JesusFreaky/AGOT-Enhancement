"""Em cada bookmark: dragoes vivos, dono pelo history (add_friend datado), se o dono vive e tem dragon_rider, e idade do evento de preparo."""
import ck2lib as L,re,os,glob
def d(s):
    m=re.fullmatch(r'(\d+)\.(\d+)\.(\d+)',s or ''); return tuple(map(int,m.groups())) if m else None
def main():
    C={}
    for f in glob.glob(L.MOD+'/history/characters/*.txt'):
        for n in L.analisa(L.ler(f))[0].v:
            if n.b() and n.k and n.k.isdigit(): C[n.k]=(n,os.path.basename(f))
    B=[]
    for f in glob.glob(L.MOD+'/common/bookmarks/*.txt'):
        for n in L.analisa(L.ler(f))[0].v:
            if n.b() and n.g('date'): B.append((d(n.g('date').v),n.k))
    def vida(n):
        a=z=None
        for x in n.v:
            t=d(x.k)
            if t and x.b():
                if x.g('birth'): a=t
                if x.g('death'): z=t
        return a,z
    def ate(n,t):
        for x in n.v:
            u=d(x.k)
            if u is None: yield (0,0,0),x
            elif u<=t and x.b():
                for y in x.v: yield u,y
    nome=lambda i: C[i][0].g('name').v if i in C else '?'
    dr=[i for i,(n,f) in C.items() if n.g('culture') and n.g('culture').v=='dragon_culture']; print('dragoes no history',len(dr))
    for b,k in sorted(B):
        R=[]; vivos=[i for i in dr if vida(C[i][0])[0] and vida(C[i][0])[0]<=b and not(vida(C[i][0])[1] and vida(C[i][0])[1]<=b)]
        for i in vivos:
            am=[]; ev=[]
            for u,x in sorted(ate(C[i][0],b),key=lambda z:z[0]):
                for y,cd in ([(x,())] if not x.b() else [(x,())]+list(x.anda())):
                    if y.k=='add_friend' and not y.b():
                        v=y.v
                        if v=='ROOT': v=next((p.k.replace('c_','') for p in reversed(cd) if p.k and re.fullmatch(r'(c_)?\d{3,}',p.k)),'dono de '+' '.join(p.k for p in cd if p.k and re.match(r'[ekdcb]_',p.k)))
                        am.append(v)
                    if y.k=='remove_friend' and not y.b() and y.v in am: am.remove(y.v)
                    if y.k=='character_event' and y.b(): ev.append((u,y.g('id').v,y.g('days').v if y.g('days') else '0'))
            s=[]
            for a in am:
                if a not in C: s.append(a if a.startswith('dono') else a+' INEXISTENTE'); continue
                v=vida(C[a][0]); 
                if v[1] and v[1]<=b: continue
                if v[0] and v[0]>b: s.append(nome(a)+' NAO NASCEU'); continue
                r=0
                for u,x in sorted(ate(C[a][0],b),key=lambda z:z[0]):
                    for y in [x]+([q for q,_ in x.anda()] if x.b() else []):
                        if y.k in('add_trait','trait') and y.v=='dragon_rider': r=1
                        if y.k=='remove_trait' and y.v=='dragon_rider': r=0
                s.append(nome(a)+('' if r else ' (sem dragon_rider)'))
            R.append(nome(i)+': '+('/'.join(s) or 'SEM DONO')+(' ['+','.join('%s +%s'%(e[1],e[2]) for e in ev)+']' if ev else ' [sem evento]'))
        print('\n##',k,'.'.join(map(str,b)),len(vivos)); print('  ','; '.join(R))
if __name__=="__main__": main()

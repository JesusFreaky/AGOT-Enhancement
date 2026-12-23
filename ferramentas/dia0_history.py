"""Passos 4 e 5 de auditoria/INICIO.md: bosques sagrados e tracos de coroa dos fundadores, do evento do dia 0 para o history.

bosques | coroas   move o grupo (uma vez so)
confere <ref>      compara com o commit de antes, em toda data em que o history muda de 7898 a 8305
"""
import sys, re, os, glob, subprocess
import edita as X
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M='mod/AGOT Enhancement/'; EV=M+'events/roberts_rebellion_events.txt'
d=lambda s:tuple(map(int,s.split('.'))); DT=re.compile(r'^\d+\.\d+\.\d+$')
FICA={'b_storms_end_sept'}  # a condicao do evento (queimado em 8299.6) nao cabe em data fixa
BOS=re.compile(r'(?m)^(\t+)(b_\w+) = \{[^\n]*\n((?:\t+add_building = tp_\w+\r?\n)+)\1\}\r?\n')
COR=re.compile(r'(?m)^\t\tc_(\d+) = \{ #\w+\r?\n(.*?)^\t\t\}\r?\n',re.S)
def trechos(t): return t.index('# Godswoods'),t.index('#Royal privileges'),t.index('##Historical crown portraits'),t.index('##Scarred setup')
def bosques():
    p=os.path.join(R,EV); t=X.le(p); i,j=trechos(t)[:2]; s=t[i:j]; L=[(m[2],re.findall(r'add_building = (\w+)',m[3])) for m in BOS.finditer(s) if m[2] not in FICA]
    prov={}
    for f in glob.glob(os.path.join(R,M,'history/provinces/*.txt')):
        a=X.le(f)
        for b,_ in L:
            if re.search(r'(?m)^[^#\n]*\b'+b+r'\s*=\s*temple',a): prov[b]=f
    for b,cs in L:
        a=X.le(prov[b]); nl='\r\n' if '\r\n' in a else '\n'; ns=X.arv(a).v
        raiz=any(n.k==b and n.v=='temple' for n in ns); bl=next((n for n in ns if n.b() and n.k and DT.match(n.k) and (n.k=='1.1.1' if raiz else any(y.k==b and y.v=='temple' for y in n.v))),None)
        txt=''.join('\t%s = %s%s'%(b,c,nl) for c in cs)
        if bl is None:
            assert raiz; pos=next(n.a for n in ns if n.k and DT.match(n.k)); a=a[:pos]+'1.1.1 = {'+nl+txt+'}'+nl+a[pos:]
        else: z=bl.z-1; assert a[z]=='}'; pre=a[:z].rstrip(' \t'); a=pre+('' if pre.endswith('\n') else nl)+txt+a[z:]
        X.grava(prov[b],a)
    # o mundo aleatorio pode herdar as construcoes das provincias, e la o evento nunca as punha
    tira='if = { #Random worlds may keep province buildings, and never had these\r\n\t\t\tlimit = { is_alternate_start = yes }\r\n'+''.join('\t\t\t%s = { %s }\r\n'%(b,' '.join('remove_building = '+c for c in reversed(cs))) for b,cs in L)+'\t\t}\r\n\t\t'
    s=BOS.sub(lambda m:m.group() if m[2] in FICA else '',s).replace('# Godswoods','# Godswoods: fixed ones are in history/provinces',1)+tira; X.grava(p,t[:i]+s+t[j:]); print('templos',len(L),'construcoes',sum(len(c) for _,c in L))
def coroas():
    p=os.path.join(R,EV); t=X.le(p); i,j=trechos(t)[2:]; s=t[i:j]; L=[(m[1],re.search(r'add_trait = (\w+)',m[2])[1]) for m in COR.finditer(s)]; arqs={f:X.le(f) for f in glob.glob(os.path.join(R,M,'history/characters/*.txt'))}
    for c,tr in L:
        f=next(f for f,a in arqs.items() if re.search(r'(?m)^%s\s*=\s*\{'%c,a)); a=arqs[f]; n=next(x for x in X.arv(a).v if x.k==c); ps=a.rfind('\n',0,next(y for y in n.v if y.k and DT.match(y.k)).a)+1
        nas=next(y for y in n.v if y.k and DT.match(y.k)); assert nas.g('birth'); nl='\r\n' if '\r\n' in a else '\n'; fim=a.index('\n',nas.z)+1
        arqs[f]=a[:fim]+'\t%s = { add_trait=%s } #crown for the portrait'%(nas.k,tr)+nl+a[fim:]; X.grava(f,arqs[f])
    def troca(m):
        b=m[2]; k=b.index('add_trait'); q=b.index('any_dynasty_member_even_if_dead'); ind=re.search(r'\t+$',b[:k]).group()
        return m.group().replace(b,b[:k]+'if = { limit = { is_alternate_start = yes } '+re.match(r'add_trait = \w+',b[k:]).group()+' } #otherwise in history\r\n'+ind+b[q:],1)
    s=COR.sub(troca,s); X.grava(p,t[:i]+s+t[j:]); print('fundadores',len(L),L)
def datas(txts): return {d(x) for t in txts for x in re.findall(r'(?<![\d.])(\d{4}\.\d+\.\d+)(?![\d.])',t)}
def confere(ref):
    g=lambda p:subprocess.run(['git','show',ref+':'+p],cwd=R,capture_output=True).stdout.decode('latin-1'); nov=lambda p:X.le(os.path.join(R,p))
    ant,dep=g(EV),nov(EV); i,j,k,l=trechos(ant); TB={m[2] for m in BOS.finditer(ant[i:j])}; TC=[(m[1],re.search(r'add_trait = (\w+)',m[2])[1]) for m in COR.finditer(ant[k:l])]
    PF={}
    for f in glob.glob(os.path.join(R,M,'history/provinces/*.txt')):
        a=X.le(f)
        for b in TB:
            if re.search(r'(?m)^[^#\n]*\b'+b+r'\s*=\s*temple',a): PF[b]=M+'history/provinces/'+os.path.basename(f)
    D=datas(X.le(f) for pt in('history/provinces','history/titles','common/bookmarks') for f in glob.glob(os.path.join(R,M,pt,'*.txt'))); D|={d(x.replace(a,b)) for x in() for a,b in()}
    D|={(y,m,1) for y in range(8298,8303) for m in range(1,13)}; D=sorted(q for q in D if (7898,1,1)<=q<=(8305,1,1))
    def est(ev,rd,q):
        i,j=trechos(ev)[:2]; e={}
        for b in TB:
            tipo=None; cs=[]
            for n in A[rd,PF[b]]:
                if n.k==b and not n.b(): (cs.append(n.v) if n.v.startswith('tp_') else None); tipo=n.v if not n.v.startswith('tp_') else tipo
                elif n.b() and n.k and DT.match(n.k) and d(n.k)<=q:
                    for y in n.v:
                        if y.k==b and not y.b():
                            if y.v.startswith('tp_'): assert tipo=='temple',(b,n.k); cs.append(y.v)
                            else: tipo=y.v
            e[b]=[tipo,cs]
        for m in BOS.finditer(ev[i:j]):
            b=m[2]
            if b in FICA and q[0]>=8299 and q[1]>=6: continue
            if e[b][0]=='temple': e[b][1]+=re.findall(r'add_building = (\w+)',m[3])
        assert all(len(set(c))==len(c) for _,c in e.values()); return {b:(t,frozenset(c)) for b,(t,c) in e.items()}
    A={(rd,p):X.arv(rd(p)).v for rd in(g,nov) for p in set(PF.values())}
    dif=[q for q in D if est(ant,g,q)!=est(dep,nov,q)]; print('templos',len(TB),'datas',len(D),'com diferenca',len(dif),dif[:3],'| em 7898:',sum(t is not None for t,_ in est(dep,nov,D[0]).values()),'existem')
    H={f:(g(M+'history/characters/'+os.path.basename(f)),X.le(f)) for f in glob.glob(os.path.join(R,M,'history/characters/*ancestors.txt'))}; bad=0; s=trechos(dep); blocos=dict((m[1],m[2]) for m in COR.finditer(dep[s[2]:s[3]]))
    for c,tr in TC:
        a,b=next(z for z in H.values() if re.search(r'(?m)^%s\s*=\s*\{'%c,z[1])); r=[]
        for t in(a,b):
            n=next(x for x in X.arv(t).v if x.k==c); r.append((sorted((y.k,re.sub(r'\s+','',t[y.a:y.z])) for y in n.v if 'dead_' not in t[y.a:y.z]),[y.k for y in n.v if tr in t[y.a:y.z]],max(d(y.k) for y in n.v if y.k and DT.match(y.k) and y.g('death'))))
        noev='is_alternate_start = yes' in blocos[c]
        if r[0][0]!=r[1][0] or r[0][1] or len(r[1][1])!=1 or not noev or r[1][2]>=(7898,1,1): bad+=1; print('coroa',c,tr,r[0][1],r[1][1],noev,r[1][2])
    print('fundadores',len(TC),'com problema',bad)
if __name__=='__main__': {'bosques':bosques,'coroas':coroas}[sys.argv[1]]() if len(sys.argv)==2 else confere(sys.argv[2])

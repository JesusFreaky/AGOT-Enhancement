"""Compara, nas 22 datas, dono, suserano, leis e nome de cada titulo entre um commit e a pasta atual."""
import sys, subprocess, re, io, tarfile, os, glob, collections
import edita as X, ck2lib as L
d=lambda s:tuple(map(int,s.split('.'))); DT=re.compile(r'^\d+\.\d+\.\d+$'); H='mod/AGOT Enhancement/history/titles/'
def est(t,datas,gr):
    v=sorted([(d(x.k),x.a,x) for x in X.arv(t).v if x.k and DT.match(x.k) and x.b()],key=lambda z:z[:2]); r=[]
    for dd in datas:
        e={}; ef=[]
        for z,_,x in v:
            if z>dd: break
            for y in x.v:
                if y.k=='effect': ef.append(re.sub(r'\s+|#[^\n]*','',t[y.a:y.z])); continue
                k=('law',gr.get(y.v,y.v)) if y.k=='law' else y.k
                e[k]=y.v if not y.b() else re.sub(r'\s+','',t[y.a:y.z])
        for k in('holder','liege'):
            if e.get(k) in('0','-','---'): e.pop(k)
        e['ef']=tuple(ef); r.append(e)
    return r
def main(ref):
    ef,D=L.scripts('efetivo'); gr={}
    for f in D:
        if f.startswith('common/laws'):
            for n in D[f][0].v:
                for m in n.v: gr[m.k]=m.g('group').v if m.b() and m.g('group') else n.k
    datas=sorted({d(n.g('date').v) for f in D if f.startswith('common/bookmarks/') for n in D[f][0].v if n.b() and n.g('date')})
    tar=tarfile.open(fileobj=io.BytesIO(subprocess.run(['git','archive',ref,H],cwd=L.REPO,capture_output=True).stdout))
    a={os.path.basename(m.name):tar.extractfile(m).read().decode('latin-1') for m in tar if m.isfile()}
    b={os.path.basename(p):X.le(p) for p in glob.glob(os.path.join(L.REPO,H,'*.txt'))}; c=collections.Counter(); ex=collections.defaultdict(list)
    for f in a:
        if a[f]==b.get(f): continue
        for dd,x,y in zip(datas,est(a[f],datas,gr),est(b.get(f,''),datas,gr)):
            for k in set(x)|set(y):
                if x.get(k)!=y.get(k): c[str(k)]+=1; ex[str(k)].append((f,dd[0],x.get(k),y.get(k)))
    print('titulos',len(a),'->',len(b),'diferencas de estado',dict(c))
    for k in ex: print(k,sorted({(e[0],e[2],e[3]) for e in ex[k]} if k!="ef" else {e[0] for e in ex[k]})[:40])
if __name__=='__main__': main(sys.argv[1])

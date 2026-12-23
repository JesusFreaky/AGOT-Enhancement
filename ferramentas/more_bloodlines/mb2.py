import sys,os,re,subprocess,json,collections,tempfile
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'ferramentas'); sys.argv=[sys.argv[0],sys.argv[1]]
MB=sys.argv[1]; O='../A Game of Thrones'; N='mod/AGOT Enhancement'; W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mrg'); os.makedirs(W,exist_ok=True)
def idx(r): return {os.path.relpath(os.path.join(d,f),r).replace('\\','/').lower():os.path.join(d,f) for d,_,fs in os.walk(r) for f in fs}
m,o,n=idx(MB),idx(O),idx(N); rd=lambda p:open(p,'rb').read()
norm=lambda b:b'\n'.join(re.sub(rb'[ \t]+',b' ',x).strip() for x in b.replace(b'\r',b'').split(b'\n'))+b'\n'
def merge(k):
    ps=[]
    for t,d in(('n',n),('o',o),('m',m)):
        p=os.path.join(W,k.replace('/','_')+'.'+t); open(p,'wb').write(norm(rd(d[k]))); ps.append(p)
    r=subprocess.run(['git','merge-file','-p','--diff3']+ps,capture_output=True); 
    for p in ps: os.remove(p)
    return k,r.returncode,r.stdout
K=[k for k in m if k in o and k in n and k.endswith(('.txt','.csv','.gfx','.gui','.map','.lua')) and rd(m[k])!=rd(o[k]) and rd(n[k])!=rd(o[k])]
with ThreadPoolExecutor(6) as e: R=list(e.map(merge,K))
print('alterados pelos dois',len(K),'sem conflito',sum(r[1]==0 for r in R),'com conflito',sum(r[1]>0 for r in R),'total',sum(max(0,r[1]) for r in R))
for k,c,_ in sorted(R,key=lambda r:-r[1]):
    if c>0 and not k.startswith('history/'): print('  ',c,k)
h=collections.Counter(k.split('/')[1] for k,c,_ in R if c and k.startswith('history/')); print('history com conflito',h)
print('nosso apagou, MB traz',[k for k in m if k in o and k not in n])
json.dump({k:c for k,c,_ in R},open(os.path.join(W,'r.json'),'w'))

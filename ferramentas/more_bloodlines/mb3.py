import sys,os,re,collections
sys.path.insert(0,'ferramentas'); import edita as X
MB=sys.argv[1]; O='../A Game of Thrones'
def bl(r):
    d={}
    for f in sorted(os.listdir(r+'/common/bloodlines')):
        for t in X.arv(X.le(r+'/common/bloodlines/'+f)).v:
            if t.b(): d[t.k]=t
    return d
o,m=bl(O),bl(MB); n=[k for k in m if k not in o]; print('AGOT',len(o),'MB',len(m),'novas',len(n),'sumiram',[k for k in o if k not in m])
print('com member/founder no arquivo',sum(bool(m[k].g('member') or m[k].g('founder')) for k in n), collections.Counter(x.k for k in n for x in m[k].v).most_common(70))
num=collections.defaultdict(list)
for k in n:
    for x in m[k].v:
        if not x.b():
            try: num[x.k].append((float(x.v),k))
            except: pass
base=collections.defaultdict(list)
for k in o:
    for x in o[k].v:
        if not x.b():
            try: base[x.k].append(float(x.v))
            except: pass
for k,v in sorted(num.items()):
    v.sort(key=lambda z:-abs(z[0])); print(k,len(v),v[:4],'| AGOT max',max(base[k],key=abs) if base[k] else None)

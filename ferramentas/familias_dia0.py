"""Modelo: quantos personagens do history sao alvo de .150 (conjuges) e .151 (pais, irmaos, filhos) em cada epoca. Aproximado."""
import sys,re,glob,os,collections as c; sys.path.insert(0,'ferramentas'); import edita as X, estado_titulos as ET, ck2lib as L
d=ET.d; DT=ET.DT; M='mod/AGOT Enhancement/'
canon=set(re.findall(r'c_(\d+)',re.search(r'(?ms)^have_canon_family_trigger = \{.*?^\}',''.join(X.le(f) for f in glob.glob(M+'common/scripted_triggers/*.txt')))[0]))
datas=sorted({d(m) for f in glob.glob(M+'common/bookmarks/*.txt') for m in re.findall(r'date\s*=\s*(\d+\.\d+\.\d+)',re.sub('#.*','',X.le(f)))})
P={}; tam=0
for f in glob.glob(M+'history/characters/*.txt'):
    tx=X.le(f); tam+=len(tx)
    for n in X.arv(tx).v:
        if not(n.k and n.k.isdigit() and n.b()): continue
        q=dict(pa=None,ma=None,dy=None,fem=False,cu=None,n=None,m=None,sp=[],bas=False)
        for x in n.v:
            if x.k=='father': q['pa']=x.v
            elif x.k=='mother': q['ma']=x.v
            elif x.k=='dynasty': q['dy']=x.v
            elif x.k=='culture': q['cu']=x.v.strip('"')
            elif x.k=='female': q['fem']=x.v=='yes'
            elif x.k in('add_trait','trait') and x.v and 'bastard' in x.v: q['bas']=True
            elif x.b() and x.k and DT.match(x.k):
                t=d(x.k)
                for y in x.v:
                    if y.k=='birth': q['n']=t
                    elif y.k=='death': q['m']=q['m'] or t
                    elif y.k in('add_spouse','add_matrilineal_spouse','remove_spouse'): q['sp'].append((t,y.k[0]=='a',y.v))
                    elif y.k in('add_trait','trait') and isinstance(y.v,str) and 'bastard' in y.v and 'legit' not in y.v: q['bas']=True
        P[n.k]=q
for i,q in list(P.items()):
    for t,a,o in q['sp']:
        if o in P and a: P[o]['sp'].append((t,a,i))
F=c.defaultdict(list)
for i,q in P.items():
    for k in('pa','ma'):
        if q[k]: F[q[k]].append(i)
casa=c.defaultdict(list)
for i,q in P.items():
    if q['dy'] not in(None,'0'): casa[q['dy']].append(i)
vivo=lambda i,t:i in P and P[i]['n'] and P[i]['n']<=t and not(P[i]['m'] and P[i]['m']<=t)
def casado(i,t):
    s=set()
    for u,a,o in sorted(P[i]['sp'],key=lambda z:z[0]):
        if u<=t: (s.add if a else s.discard)(o)
    return any(vivo(o,t) for o in s)
def falta(i,t): q=P[i]; return any(P[k]['n'] and P[k]['n']<=t and not P[k]['bas'] and not P[k]['pa' if q['fem'] else 'ma'] for k in F[i])
Ti={}
for f in glob.glob(M+'history/titles/*.txt'): Ti[os.path.basename(f)[:-4]]=ET.est(X.le(f),datas,{})
print('chars',len(P),'bytes',tam,'media',tam//len(P)); tot=sum(1 for i in P if falta(i,(9999,1,1))); print('na historia toda: falta conjuge/mae p/',tot)
print('data | governantes conde+ | baroes | .150 governantes | .150 cortesaos e baroes (max) | .151 condes+ | .151 baroes | sem parente vivo da casa')
for n,t in enumerate(datas):
    H=c.defaultdict(str)
    for ti,e in Ti.items():
        h=e[n].get('holder')
        if h and vivo(h,t): H[h]=max(H[h],ti[0],key='bcdke'.find)
    A={h for h,x in H.items() if x!='b'}; Z=set(H)-A; ad=lambda i:t[0]-P[i]['n'][0]>=16
    w=[i for i in A if ad(i) and not casado(i,t) and falta(i,t)]; z=[i for i in P if i not in A and vivo(i,t) and ad(i) and P[i]['dy'] not in(None,'0') and falta(i,t) and not casado(i,t)]
    cu=t[0]<8260; s=[i for i in A if i not in canon and P[i]['dy'] not in(None,'0')]; sb=[i for i in Z if i not in canon and P[i]['dy'] not in(None,'0')]
    so=[i for i in s if not any(vivo(k,t) for k in casa[P[i]['dy']] if k!=i)]; sp=[i for i in s if not P[i]['pa'] or not P[i]['ma']]
    print('.'.join(map(str,t)),len(A),len(Z),len(w),len(z),len(s) if cu else '(so culturas distantes)',len(sb) if cu else '-',len(so),'sem pai ou mae',len(sp))

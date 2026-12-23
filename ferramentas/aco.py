"""Lista toda criacao de aco valiriano: evento, item, gatilho, chance, custo e quem chama."""
import glob,os,re,ck2lib as L,edita as X
fs=[f for d in('events','decisions','common/scripted_effects','common/on_actions') for f in glob.glob(L.MOD+'/'+d+'/*.txt')]; T={f:X.le(f) for f in fs}
def topo(n):
    while n.p is not None and n.p.k is not None: n=n.p
    return n
for f,t in T.items():
    if 'valyrian_steel' not in t: continue
    vis={}
    for n in X.arv(t).anda():
        if n.k in('add_artifact','artifact_type') and isinstance(n.v,str) and n.v.startswith('valyrian_steel') and (n.k=='add_artifact' or n.p.k in('create_artifact','spawn_artifact')): vis.setdefault(id(topo(n)),(topo(n),[]))[1].append(n)
    for e,ns in vis.values():
        i=e.g('id').v if e.g('id') is not None else e.k
        print('\n##',os.path.basename(f),i,'x%d'%len(ns),'|',(re.search(r'desc = "?\w*[^\n]*',t[e.a:e.z]) or [''])[0][:110])
        for n in ns[:3]:
            ch=[]
            for q in n.pais():
                if (q.k or '').isdigit(): ch.append(q.k+'/'+'+'.join(x.k for x in q.p.v if (x.k or '').isdigit()))
                if q.k=='random' and q.g('chance') is not None: ch.append(q.g('chance').v+'%')
                if q.k in('if','else_if') and q.g('limit') is not None: ch.append('se '+' '.join(t[q.g('limit').va:q.g('limit').z].split())[:160])
            print('   ',n.l,n.v,ch)
        print('    custo',[(x.k,x.v) for x in e.anda() if x.k in('wealth','prestige','piety','scaled_wealth') and isinstance(x.v,str)][:6])
        g=e.g('trigger'); print('    gatilho',' '.join(t[g.va:g.z].split())[:350] if g is not None else '-'); m=e.g('mean_time_to_happen'); print('    mtth',' '.join(t[m.va:m.z].split())[:60] if m is not None else '-')
        r=re.compile(r'(?<![\w.])'+re.escape(i)+r'(?![\w.])'); c=[]
        for g2,u in T.items():
            for q in r.finditer(u):
                l=u[u.rfind('\n',0,q.start())+1:q.start()+30].split('\n')[0].strip()
                if l.startswith('#') or 'desc' in l or 'name' in l: continue
                b=u.rfind('\n\tid = ',0,q.start()); d=u[b:b+40].split('\n')[1].strip()[:26] if b>0 else ''
                if g2==f and abs(u.count('\n',0,q.start())+1-e.l)<3: continue
                c.append('%s:%d %s <%s>'%(os.path.basename(g2)[:28],u.count('\n',0,q.start())+1,l[:50],d))
        print('    chamado por',c[:5])

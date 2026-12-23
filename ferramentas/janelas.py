"""Janelas visiveis do comeco (ate o dia 10) a partir de on_startup: condicao, efeitos na abertura e na opcao, sorteio, criacao."""
import re,inicio as I,ck2lib as L,collections,csv,os
def main():
    ef,D=L.scripts('efetivo'); ev={}
    for f in D:
        if f.startswith('events/'):
            for n in D[f][0].v:
                if n.k in I.EVT and n.b() and n.g('id'): ev.setdefault(n.g('id').v,(f,n))
    oa=D['common/on_actions/00_on_actions.txt'][0]; fila=[(x.v,0,'on_startup','') for x in oa.g('on_startup').g('events').v]; vis={}
    while fila:
        fila.sort(key=lambda z:z[1]); i,d,de,c=fila.pop(0)
        if i in vis or i not in ev or d>10: continue
        vis[i]=(d,de,c); n=ev[i][1]
        for x,cd in n.anda():
            if x.k in I.EVT and x.b() and x.g('id') and not x.g('id').b():
                q=x.g('days'); dd=int(q.v) if q and not q.b() and q.v.isdigit() else 0
                if x.g('months') or x.g('years'): continue
                lim=[T(p.g('limit')) for p in cd if p.k and p.b() and p.g('limit')]; op='opcao ' if any(p.k=='option' for p in cd) else ''
                fila.append((x.g('id').v,d+dd,i,op+' & '.join(lim)))
    TX={'name','desc','title','picture','ai_chance','trigger','tooltip_info','custom_tooltip','tooltip','show_portrait','sound'}
    def efeitos(b):
        c=collections.Counter(); p=list(b.v)
        while p:
            x=p.pop()
            if x.k in TX or x.k in('limit','modifier') and x.b() or x.k is None: continue
            if x.b() and x.k in('if','else','else_if','hidden_tooltip','random','random_list') or x.b() and (x.k or '').isdigit(): p.extend(x.v)
            c[x.k]+=1
        return dict(c)
    R=[]
    for i,(d,de,c) in vis.items():
        f,n=ev[i]; h=n.g('hide_window')
        if h and h.v=='yes': continue
        im=n.g('immediate'); ops=[o for o in n.v if o.k=='option']
        R.append((d,i,f.split('/')[1],n.l,de,c[:200],n.g('ai').v if n.g('ai') else '',T(n.g('trigger'))[:300] if n.g('trigger') else '',efeitos(im) if im else {},[(o.g('name').v if o.g('name') and not o.g('name').b() else '?',efeitos(o)) for o in ops]))
    print('cadeia',len(vis),'visiveis',len(R)); w=csv.writer(open(os.path.join(L.REPO,'auditoria','janelas_dia1.csv'),'w',newline='',encoding='utf-8-sig'),delimiter=';'); w.writerow('dia evento arquivo linha chamado_por condicao ia gatilho abertura opcoes'.split())
    for r in sorted(R,key=lambda z:(z[0],z[2],z[3])): w.writerow(r); print(r[0],r[1],r[2]+':'+str(r[3]),'<',r[4],'| ia',r[6],'|',r[7][:110],'| imm',str(r[8])[:110],'| op',str(r[9])[:230])
def T(n):
    if not n.b(): return '%s=%s'%(n.k,n.v) if n.k else str(n.v)
    return (n.k+'=' if n.k else '')+'{'+' '.join(T(x) for x in n.v)+'}'
if __name__=='__main__': main()

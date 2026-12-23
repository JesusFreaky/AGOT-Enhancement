"""Por bookmark: janelas chamadas de dentro do history (blocos com data ate o inicio, personagem vivo, travas de ano avaliadas)."""
import ck2lib as L,inicio as I,janelas as J,glob,os,re,csv
def d(s):
    m=re.fullmatch(r'(\d+)\.(\d+)\.(\d+)',s or ''); return tuple(map(int,m.groups())) if m else None
def ok(l,b):
    """False so quando uma trava de data exclui este inicio com certeza."""
    for x in l.v:
        if x.k=='year' and not x.b() and b[0]<int(x.v): return False
        if x.k=='month' and not x.b() and b[1]<int(x.v): return False
        if x.k=='start_date' and not x.b() and d(x.v) and b<d(x.v): return False
        if x.k=='NOT' and x.b() and len(x.v)==1 and x.v[0].k in('year','month','start_date') and not x.v[0].b() and ok(x,b): return False
    return True
def main():
    ef,D=L.scripts('efetivo'); ev={}
    for f in D:
        if f.startswith('events/'):
            for n in D[f][0].v:
                if n.k in I.EVT and n.b() and n.g('id'): ev.setdefault(n.g('id').v,(f,n))
    B=[]
    for f in glob.glob(L.MOD+'/common/bookmarks/*.txt'):
        for n in L.analisa(L.ler(f))[0].v:
            if n.b() and n.g('date'): B.append((d(n.g('date').v),n.k))
    C=[]
    for p in sorted(glob.glob(L.MOD+'/history/characters/*.txt')):
        for a in L.analisa(L.ler(p))[0].v:
            if not a.b(): continue
            morte=next((d(x.k) for x in a.v if d(x.k) and x.b() and x.g('death')),None)
            for blk in a.v:
                if not(d(blk.k) and blk.b()): continue
                for x,cd in blk.anda():
                    if x.k in I.EVT and x.b() and x.g('id') and not x.g('id').b(): C.append((a.k,a.g('name').v if a.g('name') else '?',d(blk.k),morte,x.g('id').v,x.g('days').v if x.g('days') else '0',[c.g('limit') for c in cd if c.k and c.g('limit')]))
    R=[]; oc={}
    for b,k in sorted(B):
        v=[]
        for c,n,dt,mo,e,dias,ls in C:
            if dt>b or(mo and mo<=b) or not all(ok(l,b) for l in ls): continue
            if e not in ev: continue
            h=ev[e][1].g('hide_window')
            if h and h.v=='yes': oc.setdefault(k,{}).setdefault(e,0); oc[k][e]+=1; continue
            if int(dias) <=5: v.append((int(dias),e,n,'.'.join(map(str,dt)),len([o for o in ev[e][1].v if o.k=='option'])))
        v=sorted(set(v)); R+= [(k,)+x for x in v]
        print('##',k,'.'.join(map(str,b)),len(v),'|',', '.join('%s>%s(d%d,%dop%s)'%(e,n,di,o,'' if d(q)==b else ' '+q) for di,e,n,q,o in v)); print('   ocultos:',oc.get(k))
    with open(L.REPO+'/auditoria/janelas_history.csv','w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f,delimiter=';'); w.writerow('bookmark dia evento personagem data_no_history opcoes'.split()); w.writerows(R)
if __name__=="__main__": main()

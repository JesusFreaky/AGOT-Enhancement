"""Janelas de introducao dos cenarios: tira as que sao so texto e esconde as que tambem preparam a partida.
Uso: python -B ferramentas/introducoes.py aplica | confere <ref>"""
import sys,re,os,glob,subprocess
sys.path.insert(0,os.path.dirname(__file__)); import edita as X
M='mod/AGOT Enhancement/'
EV=[M+'events/%s_events.txt'%x for x in('scenario','roberts_rebellion','clash_of_kings','feast_for_crows')]
A=['century_of_blood.2','blackfyre_rebellion.1','ninepenny_kings.1']+['conquest_of_dorne.%d'%i for i in range(10,14)]+['roberts_rebellion.%d'%i for i in(3,4,13,14,15,16,17,18,19,21)]
B=['roberts_rebellion.%d'%i for i in range(5,13)]+['blackfyre_rebellion.2','rogue_prince.1','ninepenny_kings.2','dance_of_dragons.1','dance_of_dragons.2','clash_of_kings.50']+['clash_of_kings.50%d'%i for i in(2,3,4,6,7)]
NOVO='feast_for_crows.500'   # o inicio de 8300 usava a janela feast_for_crows.50, que continua para a conquista de Meereen
VISUAL={'id','desc','title','picture','hide_from','hide_new','is_triggered_only','trigger','immediate','option','only_rulers','border','sound'}
def limpa(n):
    "forma canonica sem textos de dica"
    if not n.b(): return (n.k,n.v)
    f=[limpa(x) for x in n.v if x.k!='tooltip' and not so_dica(x)]
    return (n.k,tuple(f))
def so_dica(n):
    if n.k=='custom_tooltip' and n.b(): return all(x.k=='text' for x in n.v)
    if n.k=='hidden_tooltip' and n.b() and not n.v: return True
    return bool(n.b() and n.k not in('limit','trigger','hidden_tooltip') and n.v and any(x.k!='limit' for x in n.v) and all(x.k=='limit' or so_dica(x) for x in n.v))
def efeitos(ev,t=None):
    "efeitos do evento, na ordem em que correm: immediate e depois a opcao"
    r=[]
    for k in('immediate','option'):
        for b in ev.v:
            if b.k==k: r+=[x for x in b.v if x.k!='name' and not so_dica(x)]
    return r
def acha(t,i): 
    a=[n for n in X.arv(t).v if n.b() and n.g('id') and n.g('id').v==i]; assert len(a)==1,(i,len(a)); return a[0]
def ini(t,i): return t.rfind('\n',0,i)+1
def fim(t,i): e=t.find('\n',i); return len(t) if e<0 else e+1
def corta(t,n):
    a,z=ini(t,n.a),fim(t,n.z)
    if not t[a:n.a].strip() and (not t[n.z:z].strip() or t[n.z:z].strip()[0]=='#'): return t[:a]+t[z:]
    return t[:n.a]+t[n.z:].lstrip(' \t')
def recua(s,alvo=2):
    L=s.split('\r\n'); k=min(len(l)-len(l.lstrip('\t')) for l in L if l.strip())
    return '\r\n'.join('\t'*alvo+l[k:].rstrip() if l.strip() else '' for l in L)
def esconde(t,i,novo=None,filtro=None,nota=''):
    e=acha(t,i); assert {x.k for x in e.v}<=VISUAL,{x.k for x in e.v}
    tr=e.g('trigger'); corpo=[]
    for b in(e.g('immediate'),e.g('option')):
        if not b: continue
        for x in b.v:
            if x.k=='name' or so_dica(x): continue
            corpo.append(recua(t[ini(t,x.a) if not t[ini(t,x.a):x.a].strip() else x.a:x.z]))
    s='character_event = { #'+(nota or 'prepara a partida sem abrir janela')+'\r\n\tid = %s\r\n\thide_window = yes\r\n\tis_triggered_only = yes\r\n'%(novo or i)
    if tr: s+='\r\n'+recua(t[ini(t,tr.a):tr.z],1)+'\r\n'
    s+='\r\n\timmediate = {\r\n'+'\r\n'.join(corpo)+'\r\n\t}\r\n\r\n\toption = {\r\n\t\tname = OK\r\n\t}\r\n}'
    s=re.sub(r' tooltip = TOOLTIP[\w.]+','',s)
    return e,s
def chama(n): return n.b() and n.k and n.k.endswith('_event') and n.g('id')
def aplica():
    chaves=set(); 
    for p in EV:
        t=X.le(p); ids=[i for i in A+B if re.search(r'\n\s*id = %s\s'%re.escape(i),t)]
        for i in ids:
            e=acha(t,i)
            for x in e.anda():
                if not x.b() and x.k in('desc','title','name','text','tooltip'): chaves.add(x.v.strip('"'))
            if i in A:
                assert not efeitos(e),i
                assert not e.g('immediate') and not e.g('trigger') and len([x for x in e.v if x.k=='option'])==1,i
                t=corta(t,e)
            else:
                e,s=esconde(t,i); t=t[:e.a]+s+t[e.z:]
        if 'feast' in p:
            e,s=esconde(t,'feast_for_crows.50',NOVO,nota='inicio de 8300: o mesmo que feast_for_crows.50 faz nesse cenario, sem janela')
            # as escolhas por affc_scenario viram fixas: neste evento o cenario e sempre o de 8300
            while 1:
                f=next((x for x in X.arv(s).v[0].anda() if x.k=='if' and x.g('limit') and 'affc_scenario' in s[x.g('limit').a:x.g('limit').z]),None)
                if not f: break
                l=f.g('limit')
                if any(q.k in('NOT','NOR') for q in l.v): s=corta(s,f)
                else:
                    d=''.join(recua(s[ini(s,x.a):x.z])+'\r\n' for x in f.v if x.k!='limit'); a=ini(s,f.a); z=fim(s,f.z); s=s[:a]+d+s[z:]
            assert 'affc_scenario' not in s and 'FROM' not in s
            t=t[:e.a]+s+'\r\n\r\n'+t[e.a:]
        X.grava(p,t)
    for p in sorted(glob.glob(M+'history/characters/*.txt')):
        t=o=X.le(p)
        while 1:
            c=next((n for n in X.arv(t).anda() if chama(n) and n.g('id').v in A),None)
            if not c: break
            while c.p is not None and c.p.k and not [x for x in c.p.v if x is not c and x.k!='limit']:
                c=c.p
            if c.p is not None:
                j=c.p.v.index(c); assert not(j+1<len(c.p.v) and str(c.p.v[j+1].k).startswith('else'))
            print(p[-28:],c.k,re.sub(r'\s+',' ',t[c.a:c.z])[:150]); t=corta(t,c)
        for i in B: t=re.sub(r'\b\w+_event( = \{ id = %s[ }])'%re.escape(i),r'character_event\1',t)
        t=re.sub(r'narrative_event = \{ id = feast_for_crows\.50 days = 1 \}','character_event = { id = %s days = 1 }'%NOVO,t)
        if t!=o: X.grava(p,t)
    # textos que ficaram sem uso
    tudo=' '.join(X.le(p) for d in('common','events','decisions','interface','history','gfx') for e in('txt','gui','gfx') for p in glob.glob(M+d+'/**/*.'+e,recursive=True))
    usa=set(re.findall(r'[\w.\-]+',tudo)); some={k for k in chaves if k and k not in usa and k!='OK'}
    print('textos em uso, ficam:',sorted(chaves-some)); n=0
    for p in glob.glob(M+'localisation/*.csv'):
        t=X.le(p); L=t.split('\n'); F=[l for l in L if l.split(';')[0] not in some]; n+=len(L)-len(F)
        if len(L)!=len(F): X.grava(p,'\n'.join(F))
    print('textos tirados',n)
def confere(ref):
    def antes(p): return subprocess.run(['git','show','%s:%s'%(ref,p)],capture_output=True).stdout.decode('latin-1')
    ok=True; g=lambda n:[limpa(x) for x in efeitos(n)]
    for p in EV:
        a,d=antes(p),X.le(p); ia={n.g('id').v:n for n in X.arv(a).v if n.b() and n.g('id')}; id_={n.g('id').v:n for n in X.arv(d).v if n.b() and n.g('id')}
        for i in ia:
            if i in A: x=i not in id_ and not efeitos(ia[i]); 
            elif i in B: x=g(ia[i])==g(id_[i]) and (limpa(ia[i].g('trigger')) if ia[i].g('trigger') else None)==(limpa(id_[i].g('trigger')) if id_[i].g('trigger') else None) and id_[i].g('hide_window')
            else: x=limpa(ia[i])==limpa(id_[i]) if i in id_ else False
            if not x: ok=False; print('DIFERE',i)
        print(p[-32:],len(ia),'->',len(id_),'novos',set(id_)-set(ia),'LF solto',len(re.findall(r'(?<!\r)\n',d)),'chaves',d.count('{')-d.count('}'),'antes',a.count('{')-a.count('}'))
    print('evento',NOVO); 
    todo=[(p,X.le(p)) for d in('common','events','decisions','history') for p in glob.glob(M+d+'/**/*.txt',recursive=True)]
    for i in A:
        for p,t in todo:
            if re.search(r'id = %s(?![\d])'%re.escape(i),t): ok=False; print('SOBROU',i,p)
    print('OK' if ok else 'FALHOU')
if __name__=='__main__': aplica() if sys.argv[1]=='aplica' else confere(sys.argv[2])

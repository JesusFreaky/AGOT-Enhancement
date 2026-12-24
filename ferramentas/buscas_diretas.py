"""Casas achadas por sorteio na montagem das linhagens (roberts_rebellion.1): estado por data, para trocar random_character por um membro fixo.
lista | aplica | confere <ref>"""
import sys,re,os,glob,subprocess
import edita as X
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M='mod/AGOT Enhancement/'; EV=M+'events/roberts_rebellion_events.txt'
DT=re.compile(r'^\d+\.\d+\.\d+$'); d=lambda s:tuple(map(int,s.split('.')))
def gente():
    P={}
    for f in sorted(glob.glob(os.path.join(R,M,'history/characters/*.txt'))):
        for n in X.arv(X.le(f)).v:
            if not(n.k and n.k.isdigit() and n.b()): continue
            q=dict(id=n.k,n=None,m=None,din=[],bas=[],arq=os.path.basename(f))
            def ev(x,t):
                if x.b():
                    # so o que age no proprio personagem
                    if x.k in(None,'effect','if','else','limit','hidden_tooltip') and x.k!='limit':
                        for y in x.v: ev(y,t)
                    elif x.k=='death': q['m']=q['m'] or t
                    return
                v=(x.v or '').strip('"')
                if x.k=='dynasty': q['din'].append((t,v))
                elif x.k in('add_trait','trait','remove_trait') and v=='bastard': q['bas'].append((t,x.k!='remove_trait'))
                elif x.k=='birth': q['n']=t
                elif x.k=='death': q['m']=q['m'] or t
            for y in n.v:
                if y.k and DT.match(y.k):
                    for z in (y.v if y.b() else []): ev(z,d(y.k))
                else: ev(y,(0,0,0))
            P[n.k]=q
    return P
def em(l,t,p=None):
    r=p
    for a,v in sorted(l,key=lambda x:x[0]):
        if a<=t: r=v
    return r
vivo=lambda q,t:q['n'] and q['n']<=t and not(q['m'] and q['m']<=t)
def blocos(t):
    i=t.index('#Find Targ bloodline founder'); j=t.index('any_character = { #Add matrilineal bloodline descent'); r=[]
    for m in re.finditer(r'random_character = \{\r?\n',t[i:j]):
        a=i+m.start(); k=t.index('{',a); n=0; z=k
        while 1:
            n+=(t[z]=='{')-(t[z]=='}'); z+=1
            if n==0: break
        r.append((a,z,re.search(r'dynasty = (\d+)',t[k:z])[1],'trait = bastard' in t[k:t.index('\n',t.index('limit',k))]))
    return r
def datas():
    D=set()
    for f in glob.glob(os.path.join(R,M,'common/bookmarks/*.txt')): D|={d(x) for x in re.findall(r'\bdate\s*=\s*"?(\d+\.\d+\.\d+)',X.le(f))}
    return sorted(D)
def analise(P,t):
    B=datas(); casas=sorted({b[2] for b in blocos(t)},key=int); I=sorted({x for q in P.values() for x in(q['n'],q['m']) if x and (7898,1,1)<=x<=(8300,3,1)}|set(B)); r={}
    for c in casas:
        G=[q for q in P.values() if any(v==c for _,v in q['din'])]
        ok=lambda q,t:em(q['din'],t)==c and not em(q['bas'],t,False)
        nv=lambda t:sum(1 for q in G if vivo(q,t) and ok(q,t))
        fix=[q for q in G if q['n'] and q['m'] and q['m']<(7898,1,1) and len(q['din'])==1 and not q['bas']]
        r[c]=dict(fix=min(fix,key=lambda q:(q['n'],int(q['id']))) if fix else None,b={t:nv(t) for t in B},furos=[t for t in I if nv(t)==0],n=len(G),I=len(I))
    return B,r
# um so exemplar possivel no comeco: um add_artifact em todo o history, ou so o sorteio inicial com max_amount = 1 (o mundo aleatorio nao acrescenta outro)
ART=['baelors_crown','daenerys_crown','lions_tooth','renlys_crown','stannis_crown','roberts_hammer','gardener_crown']
ARE=r'random_playable_ruler = \{(\s+limit = \{ has_artifact = %s \}\s+)random_artifact = \{(\s+limit = \{ artifact_type = %s \}\s+set_original_owner = PREVPREV\s+\}\s+\})'
def fontes():
    r={a:[0,0] for a in ART}
    for pasta in('history','events','common','decisions'):
        for f in glob.glob(os.path.join(R,M,pasta,'**/*.txt'),recursive=True):
            s=re.sub('#.*','',X.le(f))
            for a in ART:
                n=len(re.findall(r'add_artifact\s*=\s*"?%s\b'%a,s)); r[a][pasta!='history']+=n if pasta in('history','common','decisions') else 0
                if 'artifact_spawns' in f: r[a][0]+=len(re.findall(r'(?m)^%s = \{\s*max_amount = 1\b'%a,s)); assert len(re.findall(r'(?m)^\s*%s = \{'%a,s)) in(0,2)
    return r
def artefatos(t):
    for a in ART: t,n=re.subn(ARE%(a,a),r'any_playable_ruler = {\1any_artifact = {\2',t); assert n==1,a
    return t
def linhagens(t,P=None):
    B,r=analise(P or gente(),t); n=0
    for a,z,c,_ in reversed(blocos(t)):
        x=r[c]
        if not x['fix'] or x['furos'] or not min(x['b'].values()): continue
        f=x['fix']['id']; nl=t.rfind('\n',0,a)+1; ind=t[nl:a]; assert not ind.strip()
        old=t[a:z].replace('\r\n','\n').split('\n'); lim=old[1].strip(); nota=lim[lim.index('#')+1:].strip() if '#' in lim else ''; corpo=old[2:-1]
        novo=['c_%s = { #fixed member of this house%s, no random search'%(f,' ('+nota+')' if nota else ''),ind+'\tif = {',ind+'\t\tlimit = { is_alternate_start = no dynasty = %s }'%c]+['\t'+l if l.strip() else l for l in corpo]+[ind+'\t}',ind+'}',
              ind+'if = { #random world, or member missing',ind+'\tlimit = { OR = { is_alternate_start = yes NOT = { c_%s = { dynasty = %s } } } }'%(f,c)]+[ind+'\t'+old[0].strip()]+['\t'+l for l in old[1:]]+[ind+'}']
        t=t[:a]+'\r\n'.join(novo)+t[z:]; n+=1
    return t,n
def norma(s): return re.sub(r'\s+',' ',re.sub('#.*','',s)).strip()
def confere(ref):
    a=subprocess.run(['git','show',ref+':'+EV],cwd=R,capture_output=True).stdout.decode('latin-1'); b=X.le(os.path.join(R,EV)); P=gente()
    print('fontes de cada artefato (history ou sorteio inicial, resto)',fontes()); assert all(v==[1,0] for v in fontes().values())
    # desfaz a troca e compara com o arquivo de antes
    u=b
    desf=lambda s:[s:=re.sub(ARE.replace('random_playable_ruler','any_playable_ruler').replace('random_artifact','any_artifact')%(x,x),r'random_playable_ruler = {\1random_artifact = {\2',s) for x in ART][-1]
    u=desf(b); a=desf(a)
    B,r=analise(P,a); n=0; usados=set()
    while 1:
        m=re.search(r'c_(\d+) = \{ #fixed member of this house[^\n]*\n',u)
        if not m: break
        def fim(k):
            q=0
            while 1:
                q+=(u[k]=='{')-(u[k]=='}'); k+=1
                if u[k-1]=='}' and q==0: return k
        z1=fim(m.start()); k=u.index('if = {',z1); z2=fim(k); dire,velho=u[m.start():z1],u[k:z2]; v=velho[velho.index('random_character'):velho.rindex('}')]
        c=re.search(r'dynasty = (\d+)',v)[1]; q=r[c]
        cd=norma(dire); cd=cd[cd.index('dynasty = %s }'%c)+len('dynasty = %s }'%c):cd.rindex('} }')]; cv=norma(v); cv=cv[cv.index('{ limit'):]; cv=re.sub(r'^\{ limit = \{ dynasty = \d+ (NOT = \{ trait = bastard \} )?\}','',cv)[:-1]
        assert norma(cd)==norma(cv),(c,cd[:90],cv[:90]); assert q['fix']['id']==m[1] and not q['furos'] and min(q['b'].values())>0,c
        u=u[:m.start()]+v.rstrip()+u[z2:]; n+=1; usados.add(c)
    print('casas trocadas',len(usados),'blocos',n,'| cenarios',len(B),'datas',next(iter(r.values()))['I'],'| menor numero de vivos na casa',min((min(r[c]['b'].values()) for c in usados),default=None)); A,U=norma(a),norma(u); print('resto do evento igual',A==U,'| ficaram com sorteio',sorted(set(r)-usados,key=int))
if __name__=='__main__':
    p=os.path.join(R,EV); t=X.le(p); o=sys.argv[1]
    if o=='lista':
        B,r=analise(gente(),t); print('cenarios',len(B),'casas',len(r))
        for c,x in r.items(): print(c,'membros',x['n'],'fixo',x['fix'] and x['fix']['id'],'min vivos',min(x['b'].values()),'datas sem ninguem',len(x['furos']),'de',x['I'])
    elif o=='artefatos': X.grava(p,artefatos(t))
    elif o=='linhagens': t,n=linhagens(t); X.grava(p,t); print('blocos',n)
    else: confere(sys.argv[2])

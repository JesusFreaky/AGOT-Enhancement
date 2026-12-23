"""Passo 3 de auditoria/INICIO.md: marcas de_facto_* fixas dos titulos, do evento do dia 0 para o history.

aplica          move as marcas (uma vez so)
confere <ref>   compara com o commit de antes, em toda data em que o history de titulos muda
"""
import sys, re, os, glob, subprocess, collections
import edita as X
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M='mod/AGOT Enhancement/'; H=M+'history/titles/'; EV=M+'events/roberts_rebellion_events.txt'
FICA={'e_mexikha'}   # active = no no history: nenhum save prova que o efeito vale nele
LIN=re.compile(r'(?m)^\t\t([ek]_\w+) = \{ set_variable = \{ which = "(de_facto_(?:empire|kingdom))" value = (\d+) \} \}[^\n]*\n')
DT=re.compile(r'^\d+\.\d+\.\d+$'); d=lambda s:tuple(map(int,s.split('.'))); DATA='900.1.1'
def efeito(par): return ''.join('\t\tset_variable = { which = "%s" value = %s }\r\n'%p for p in par)
def aplica():
    p=os.path.join(R,EV); t=X.le(p); i=t.index('#Set mega war title law flags'); j=t.index('#Set mega war links',i)
    s=t[i:j]; k=s.index('\t\te_iron_throne = {\r\n'); marcas=[m.groups() for m in LIN.finditer(s[:k])]; porT=collections.OrderedDict()
    for tt,v,n in marcas:
        if tt not in FICA: porT.setdefault(tt,collections.OrderedDict())[v]=n
    corpo=''.join('\t'+m.group() for m in LIN.finditer(s[:k]) if m[1] not in FICA)
    fica=''.join(m.group() for m in LIN.finditer(s[:k]) if m[1] in FICA)
    novo=('#Set mega war title law flags\r\n\t\t#The fixed values are in history/titles. Random worlds do not run history, and shattered realms rebuild the titles\r\n\t\tif = {\r\n\t\t\tlimit = {\r\n\t\t\t\tOR = {\r\n\t\t\t\t\tis_alternate_start = yes\r\n\t\t\t\t\tNOT = { has_game_rule = { name = shattered_realms value = off } }\r\n\t\t\t\t}\r\n\t\t\t}\r\n'
        +corpo+'\t\t}\r\n'+fica+'\t\t\r\n')
    X.grava(p,t[:i]+novo+s[k:]+t[j:])
    for tt,par in porT.items():
        f=os.path.join(R,H,tt+'.txt'); ef='\teffect = { #fixed mega war values\r\n'+efeito(par.items())+'\t}\r\n'; bl=DATA+' = {\r\n'+ef+'}\r\n'
        if not os.path.exists(f): X.grava(f,bl); continue
        s=X.le(f); assert '\n' not in s.replace('\r\n',''),f
        ds=[x for x in X.arv(s).v if x.k and DT.match(x.k) and x.b()]; ig=[x for x in ds if x.k==DATA]
        if ig:
            q=ig[0]; e=q.g('effect'); assert e,(tt,'bloco sem efeito')
            s=s[:e.va+1]+'\r\n'+efeito(par.items())+'\t'+s[e.va+1:].lstrip(' \t') if s[e.va+1:e.va+3]!='\r\n' else s[:e.va+1]+'\r\n'+efeito(par.items()).rstrip('\r\n')+s[e.va+1:]
        else:
            pos=next((x.a for x in ds if d(x.k)>d(DATA)),len(s)); s=s[:pos]+bl+s[pos:]
        X.grava(f,s)
    print('marcas no evento',len(marcas),'movidas',sum(map(len,porT.values())),'titulos',len(porT),'ficam',FICA)
def estado(le_ev,le_h,datas):
    """{data:{(titulo,marca):valor}}: history ate a data e depois as linhas do evento que rodam numa partida normal."""
    t=le_ev(); i=t.index('#Set mega war title law flags'); j=t.index('#Set mega war links',i); s=t[i:j]
    k=s.index('\t\te_iron_throne = {\r\n'); fixo={(a,b):c for a,b,c in (m.groups() for m in LIN.finditer(s[:k]))}
    h={}
    for tt in TIT:
        x=le_h(tt); h[tt]=[]
        if x is None: continue
        for n in X.arv(x).v:
            if n.k and DT.match(n.k) and n.b():
                for e in n.v:
                    if e.k=='effect' and e.b():
                        for y in e.v:
                            if y.k=='set_variable': h[tt].append((d(n.k),y.g('which').v,y.g('value').v))
    r={}
    for q in datas:
        e={}
        for tt,l in h.items():
            for dd,v,n in sorted(l,key=lambda z:z[0]):
                if dd<=q and v.startswith('de_facto'): e[tt,v]=n
        e.update(fixo); r[q]={a:float(b) for a,b in e.items()}
    return r
def confere(ref):
    global TIT
    g=lambda p:subprocess.run(['git','show',ref+':'+p],cwd=R,capture_output=True)
    def gh(tt): z=g(H+tt+'.txt'); return z.stdout.decode('latin-1') if z.returncode==0 else None
    def lh(tt): p=os.path.join(R,H,tt+'.txt'); return X.le(p) if os.path.exists(p) else None
    ant=g(EV).stdout.decode('latin-1'); i=ant.index('#Set mega war title law flags'); TIT=sorted({m[1] for m in LIN.finditer(ant[i:ant.index('#Set mega war links',i)])})
    datas=set()
    for p in glob.glob(os.path.join(R,H,'*.txt')): datas|={d(x) for x in re.findall(r'(?m)^\s*(\d+\.\d+\.\d+)\s*=',X.le(p))}
    for p in glob.glob(os.path.join(R,M,'common/bookmarks/*.txt')): datas|={d(x) for x in re.findall(r'date\s*=\s*"?(\d+\.\d+\.\d+)',X.le(p))}
    datas=sorted(q for q in datas if (7898,1,1)<=q<=(8305,1,1))
    a=estado(lambda:ant,gh,datas); b=estado(lambda:X.le(os.path.join(R,EV)),lh,datas); dif=[(q,sorted(set(a[q].items())^set(b[q].items()))) for q in datas if a[q]!=b[q]]
    print('titulos',len(TIT),'datas comparadas',len(datas),'marcas por data',{len(x) for x in a.values()},{len(x) for x in b.values()},'datas com diferenca',len(dif),dif[:3])
if __name__=='__main__': aplica() if sys.argv[1]=='aplica' else confere(sys.argv[2])

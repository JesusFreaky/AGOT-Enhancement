"""Itens 1 a 5 de auditoria/PROXIMOS.md. Uso: itens1a5.py <1..5> | confere <ref>"""
import sys,re,os,glob,subprocess
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=os.path.join(R,'mod','AGOT Enhancement')+os.sep
CULT='gogossosi kayakayanayan bayasabhadi farosi moraqi zabhadi vahari yi_ti asabhadi lengi shadowlander jogos_nhai nghai naathi'.split()
LINH='e_yi_ti_bl gogossosi_bl moraqi_group_bl asabhadi_bl lengi_bl yi_ti_bl shadowlander_bl asshai_bl nghai_bl naathi_bl'.split()
CONS='ca_hyrkooni_fortress ca_nefer ca_five_forts ca_sothoryos_1 ca_sothoryos_2 ca_sothoryos_3 ct_sothoryos_1 ct_sothoryos_2 ct_sothoryos_3'.split()
TRI=(('court_events.txt','73557'),('assassins_events.txt','faceless.10'),('nightswatch_events.txt','nightswatch.1'))
le=lambda p:open(M+p,'rb').read().decode('latin-1')
def grava(p,s): open(M+p,'wb').write(s.encode('latin-1'))
def fim(s,i):
    """fim do bloco que abre depois de i, sem contar chaves em comentario"""
    q=0; k=s.index('{',i)
    while 1:
        c=s[k]
        if c=='#': k=s.index('\n',k); continue
        q+=(c=='{')-(c=='}'); k+=1
        if q==0: return k
def linha(s,b): e=s.find('\n',b); return len(s) if e<0 else e+1
def tira(s,rx):
    m=re.search(rx,s,re.M); assert m,rx; e=linha(s,fim(s,m.start())); return s[:m.start()]+s[e:]
def filhos(s):
    """divide o miolo de um bloco em itens inteiros, cada um com suas linhas"""
    r=[]; k=0
    while k<len(s):
        e=linha(s,k); l=s[k:e].split('#')[0]
        if '{' in l and l.count('{')>l.count('}'): e=linha(s,fim(s,k))
        r.append(s[k:e]); k=e
    return [x for x in r if x.strip()]
def ordena(b,chaves):
    """b: 'x = {\\r\\n ... }'. Itens que casam com chaves vem primeiro, na ordem delas; '-' marca os que vao para o fim"""
    i=linha(b,0); j=b.rfind('\n',0,b.rstrip().rfind('}'))+1; F=filhos(b[i:j]); tag=lambda x:re.sub(r'\s+',' ',x.strip())
    a=[]; z=[]
    for c in chaves:
        alvo=[x for x in F if tag(x).startswith(c.lstrip('-'))]; assert len(alvo)==1,(c,len(alvo)); F.remove(alvo[0]); (z if c[0]=='-' else a).append(alvo[0])
    return b[:i]+''.join(a+F+z)+b[j:]
def bloco(s,i,rx):
    m=re.compile(rx,re.M).search(s,i); return m.start(),linha(s,fim(s,m.start()))
def item2():
    for f,i in TRI:
        p='events/'+f; s=le(p); k=re.search(r'(?m)^\tid = %s\b'%re.escape(i),s).start(); a,b=bloco(s,k,r'^\ttrigger = \{'); t=s[a:b]
        if i=='73557':
            x,y=bloco(t,0,r'^\t\tOR = \{'); t=t[:x]+ordena(t[x:y],['-liege = { liege = { ROOT = { any_claim'])+t[y:]
            x,y=bloco(t,0,r'^\t\tliege = \{'); l=t[x:y]; u,v=bloco(l,0,r'^\t\t\tliege = \{'); l=l[:u]+ordena(l[u:v],['NOT = { character = PREV }','wealth = 25','-reverse_opinion'])+l[v:]; t=t[:x]+l+t[y:]
            t=ordena(t,['NOT = { trait = content }','OR = { diplomacy = 16','OR = { #High valyrians','liege = {'])
        elif i=='faceless.10': t=ordena(t,['intrigue = 15','is_married = no','is_betrothed = no','is_ruler = no'])
        else: t=ordena(t,['is_married = no','NOT = { has_character_flag = asked_nightswatch }','NOT = { trait = wildling }','OR = { NOT = { num_of_children = 1 }'])
        grava(p,s[:a]+t+s[b:])
def texto(chaves):
    for p in glob.glob(M+'localisation/*.csv'):
        p=p[len(M):]; s=le(p); L=re.findall(r'[^\n]*\n|[^\n]+$',s); n=[x for x in L if x.split(';')[0] not in chaves]
        if len(n)!=len(L): print(p,len(L)-len(n)); grava(p,''.join(n))
def faz(n):
    if n==1:
        p='events/reeducation.txt'; s=le(p); k=s.index('id = reeducation.11\r\n'); e=s.index('#reeducation.12',k); assert s[k:e].count('years = 100')==2; grava(p,s[:k]+s[k:e].replace('years = 100','years = 20')+s[e:])
    if n==2: item2()
    if n==3:
        p='events/invasion_events.txt'; s=le(p); a=s.index('### Brindleman Invaders ###'); a=s.rfind('#####',0,a-2); a=s.rfind('\n',0,a)+1; m=re.search(r'(?m)^\tid = invasions\.12\r?$',s); b=linha(s,fim(s,s.rfind('event = {',0,m.start()))); c=s[a:b]
        ids=re.findall(r'(?m)^\tid = (\S+)',c); assert ids==['invasions.1099','invasions.10','invasions.11','invasions.12'],ids; grava(p,s[:a].rstrip()+'\r\n'+s[b:])
        p='common/landed_titles/a_summer_islands_titles.txt'; grava(p,tira(le(p),r'^d_brindleman_invaders = \{')); os.remove(M+'gfx/flags/d_brindleman_invaders.tga')
        texto({'d_brindleman_invaders','EVTDESCinvasions.10','EVTOPTAinvasions.10','EVTDESCinvasions.12','EVTTITLEinvasions.12'})
    if n==4:
        p='common/bloodlines/00_bloodlines.txt'; s=le(p)
        for x in LINH: s=tira(s,r'^%s = \{'%x)
        grava(p,s)
        for p in('common/buildings/castles.txt','common/buildings/cities.txt'):
            s=le(p)
            for x in CONS:
                if re.search(r'(?m)^\t%s = \{'%x,s): m=re.search(r'(?m)^\t%s = \{'%x,s); assert 'potential = { always = no }' in s[m.start():fim(s,m.start())]; s=tira(s,r'^\t%s = \{'%x)
            grava(p,re.sub(r'(?m)^\t#Sothoryos Wealth\r\n','',s))
        p='events/unoccupied_province_events.txt'; s=le(p); s,k=re.subn(r'(?m)^\t+remove_building = c[at]_sothoryos_1\r\n','',s); assert k==2; grava(p,s)
        texto(set(LINH)|set(CONS)|{x+'_desc' for x in CONS}|{'ca_sothoryos_desc'})
    if n==5:
        k=0
        for p in glob.glob(M+'common/cultures/*.txt'):
            p=p[len(M):]; s=o=le(p)
            for c in CULT:
                m=re.search(r'(?m)^\t%s = \{[^\n]*\n'%c,s)
                if m: assert 'used_for_random' not in s[m.start():fim(s,m.start())]; s=s[:m.end()]+'\t\tused_for_random = no #Homeland is wasteland in this mod\r\n'+s[m.end():]; k+=1
            if s!=o: grava(p,s)
        assert k==len(CULT),k
def confere(ref):
    import ck2lib as L
    git=lambda p:subprocess.run(['git','show','%s:mod/AGOT Enhancement/%s'%(ref,p)],cwd=R,capture_output=True).stdout.decode('cp1252','replace').replace('\r\n','\n')
    def can(n): return (n.k,n.o,n.v if not n.b() else tuple(sorted((can(y) for y in n.v),key=repr)))
    for f,i in TRI:
        ev=lambda t:next(n for n in L.analisa(t)[0].v if n.b() and n.g('id') and n.g('id').v==i); a=ev(git('events/'+f)); b=ev(L.ler(M+'events/'+f))
        print(i,'mesmas condicoes, so em outra ordem:',can(a)==can(b),'| fora do trigger igual:',[can(x) if x.k=='trigger' else repr(can(x)) for x in a.v if x.k!='trigger']==[can(x) if x.k=='trigger' else repr(can(x)) for x in b.v if x.k!='trigger'])
    ruim=set(LINH+CONS+['d_brindleman_invaders','brindleman_invasion','invasions.1099','invasions.10','invasions.11','invasions.12','brindleman_dragon']); ach=[]
    for d,_,fs in os.walk(M):
        for f in fs:
            if f.lower().endswith(('.txt','.gfx','.gui','.csv','.lua','.asset')):
                s=open(os.path.join(d,f),encoding='latin-1').read()
                if f.endswith('.txt'): s=re.sub('#[^\n]*','',s)
                ach+=[(f,w) for w in set(re.findall(r'[\w.]+',s))&ruim]
    print('citacoes ao que saiu:',ach); D=L.scripts('efetivo')[1]; us={x.v for f in D if f.startswith(('history/characters/','history/provinces/')) for x,_ in D[f][0].anda() if x.k=='culture'}; print('culturas bloqueadas com gente ou terra no history:',sorted(us&set(CULT)))
if __name__=='__main__':
    if sys.argv[1]=='confere': confere(sys.argv[2])
    else: faz(int(sys.argv[1]))

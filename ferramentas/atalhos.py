"""Leva ao AGOT Enhancement os atalhos de teclado do Vanilla Enhancement 2.0, botao por botao.
Uso, da raiz do repositorio: python -B ferramentas/atalhos.py aplica | confere
So troca a linha do atalho. Arquivo que o AGOT nao tem parte do CK2 original; nenhum arquivo do VE e copiado."""
import re,glob,os,sys,collections
R='../'; V=R+'Ck2 - Arquivos Originais/interface/'; VE=R+'Vanilla Enhancement 2.0/interface/'; A='mod/AGOT Enhancement/interface/'
FICA={ # (arquivo, janela, botao): motivo de nao seguir o VE
('eventwindow.gui','eventwindowcharacter','message_ok'):'janela com campo de nome: continua Enter',
('eventwindow.gui','eventwindowlongcharacter','message_ok'):'janela com campo de nome: continua Enter',
('character_selection.gui','character_selection','button_close'):'janela com campo de busca: continua Esc',
('buildview.gui','build_buildings_view','raise_levy'):'atalho proprio do AGOT (Shift+L)',
('buildview.gui','build_buildings_view','raise_ships'):'atalho proprio do AGOT (Shift+K)',
('ledger.gui','ledger','prev'):'setas do CK2 original',
('ledger.gui','ledger','next'):'setas do CK2 original',
('title_history.gui','title_history_view','cancel_button'):'Esc do CK2 original',
('unitpanel.gui','unitpanel','toggle_looter_button'):'atalho do CK2 original',
('main.gui','main','icon_topbar_technology'):'o AGOT tirou o F5 da tecnologia',
}
TOK=re.compile(r'#[^\n]*|"[^"\n]*"|[{}=]|[^\s{}="#]+')
le=lambda p:open(p,'rb').read().decode('latin-1')
def els(t):
    st=[]; out=[]; pr=[]
    for m in TOK.finditer(t):
        s=m.group()
        if s[0]=='#': continue
        if s=='{': st.append(dict(k=pr[-2] if len(pr)>1 and pr[-1]=='=' else '',n=None,ne=0,s=None,sp=None)); pr=[]
        elif s=='}':
            if st:
                e=st.pop()
                if e['n']: e['c']='/'.join((x['n'] or x['k']) for x in st).lower(); out.append(e)
            pr=[]
        elif len(pr)>1 and pr[-1]=='=' and st:
            k=pr[-2].lower(); v=s.strip('"')
            if k=='name' and st[-1]['n'] is None: st[-1].update(n=v,ne=m.end())
            if k=='shortcut': st[-1].update(s=v,sp=m.span())
            pr=[]
        else: pr=(pr+[s])[-3:]
    return out
def mapa(p):
    r={}; c=collections.Counter()
    for e in els(le(p)): k=(e['c'],e['n'].lower()); c[k]+=1; r[k+(c[k],)]=e
    return r
ls=lambda d:{os.path.basename(p).lower():p for p in glob.glob(d+'*.gui')}
def main(aplica):
    v,ve,a=ls(V),ls(VE),ls(A); n=0; tab=[]
    for f in sorted(ve):
        b=a.get(f) or v.get(f)
        if not b: continue
        o=mapa(b); t=le(b); ed=[]
        for k,e in mapa(ve[f]).items():
            x=o.get(k); w=k[0].split('/')[-1]
            if x is None or (x['s'] or '')==(e['s'] or ''): continue
            if (f,w,k[1]) in FICA: continue
            tab.append((f,w,x['n'],x['s'] or '-',e['s'] or '-'))
            if e['s'] is None: # tira a linha do atalho
                z=x['sp']; i=t.rfind('shortcut',0,z[0]); i=i if i>=0 else t.lower().rfind('shortcut',0,z[0]); ed.append((i,z[1],''))
            elif x['sp']: ed.append((*x['sp'],'"%s"'%e['s']))
            else:
                l=t.rfind('\n',0,x['ne'])+1; ind=re.match(r'\s*',t[l:])[0].replace('\r','').replace('\n',''); ed.append((x['ne'],x['ne'],'\r\n'+ind+'shortcut = "%s"'%e['s']))
        if ed and aplica:
            for i,j,s in sorted(ed,reverse=True): t=t[:i]+s+t[j:]
            open(A+os.path.basename(b),'wb').write(t.encode('latin-1'))
    for l in tab: print(*l,sep=' | ')
    print(len(tab),'diferencas','trocadas' if aplica else 'restantes')
    # mesma tecla duas vezes na mesma janela
    for f in sorted(set(ls(A))|set(v)):
        def dup(p):
            c=collections.defaultdict(list)
            for e in els(le(p)):
                if e['s']: c[e['c'].split('/')[1] if '/' in e['c'] else e['n'],e['c'],e['s']].append(e['n'])
            return {(k[1],k[2]):x for k,x in c.items() if len(x)>1}
        p=ls(A).get(f)
        if p:
            d=dup(p); base=dup(ve[f]) if f in ve else {}
            for k,x in d.items(): print('MESMA TECLA',f,k[0].split('/')[-1],k[1],x,'(igual no VE)' if k in base else '(SO AQUI)')
if __name__=='__main__': main(sys.argv[1:]==['aplica'])

"""Segunda conferencia dos 'remover com seguranca', por outro metodo: so texto e expressao regular, sem o leitor de scripts nem o ponto fixo.
Para cada evento, acha toda linha (sem comentario) com o ID e o bloco de topo onde ela esta; aprova se todo citador tambem esta na lista."""
import ck2lib as L, corte as K, csv, re, os, collections
def main():
    R=[x for x in csv.DictReader(open(os.path.join(L.REPO,'auditoria','eventos_todos.csv'),encoding='utf-8-sig'),delimiter=';') if x['classe']=='remover com seguranca']
    S=[x for x in csv.DictReader(open(os.path.join(L.REPO,'auditoria','eventos_decisoes_e_scripts.csv'),encoding='utf-8-sig'),delimiter=';') if x['classe']=='remover com seguranca']
    al={x['evento'] for x in R}|{x['nome'] for x in S}; tk=re.compile(r'[A-Za-z_0-9][\w.+\-]*'); gr=collections.defaultdict(list); on=collections.defaultdict(list)
    for k,(r,p,o) in L.efetivos().items():
        if not k.endswith(('.txt','.gui','.gfx','.lua')) or k.startswith('localisation/') and 'custom' not in k: continue
        pr=0; topo=None; ini=0; ide=None; pend=[]
        ev=k.startswith('events/')
        for n,li in enumerate(L.ler(p).split('\n'),1):
            c=re.sub(r'"[^"]*"',lambda z:z.group().replace('#',' ').replace('{',' ').replace('}',' '),li).split('#')[0]
            if pr==0:
                z=re.match(r'\s*([\w.]+)\s*=',c)
                if z: topo=z[1]; ide=None; pend=[]
            z=re.match(r'\s*(?:[\w]+\s*=\s*\{\s*)?id\s*=\s*([\w.+\-]+)',c)
            dono=False
            if ev and z and ide is None and pr<=1: ide=z[1]; dono=True
            for z in re.findall(r'(?:set_\w*flag|save_\w*target\w*|name|modifier|flag)\s*=\s*"?([\w]+)',c):
                if re.search(r'\bset_|save_|name\s*=|add_\w*modifier',c): gr[z].append((k,n))
            for t in tk.findall(c):
                if t in al and not(dono and t==ide) and not(pr==0 and t==topo): pend.append((t,n))
            pr=max(0,pr+c.count('{')-c.count('}'))
            if pr==0 and pend:
                q=ide if ev else topo
                for t,l in pend: on[t].append((k,l,q))
                pend=[]
    lin=[]; ok=collections.Counter()
    for tipo,x,mo in [('evento',x['evento'],x['motivo']) for x in R]+[(x['tipo'],x['nome'],x['motivo']) for x in S]:
        imp='impossivel' in mo or 'nunca aparece' in mo
        fora=[u for u in on[x] if u[2]!=x and u[2] not in al]
        if imp:
            fl=re.findall(r'(?:flag nunca gravada|modificador nunca aplicado|alvo de evento nunca gravado): ([\w]+)',mo)
            v='conferir a mao' if not fl else 'NAO confirmado: %s aparece em %s'%(fl[0],gr[fl[0]][:3]) if gr[fl[0]] else 'confirmado: nada grava '+fl[0]
        else: v='confirmado' if not fora else 'NAO confirmado: '+'; '.join('%s:%d em %s'%u for u in fora[:3])
        ok[(tipo,v.split(':')[0])]+=1; lin.append((tipo,x,v,mo))
    # o que nao se confirma volta para duvidoso, nas listas principais
    ruim={(z[0],z[1]):z[2] for z in lin if z[2].startswith('NAO')}
    for nome,ch,tp in(('eventos_todos.csv','evento',None),('eventos_decisoes_e_scripts.csv','nome','tipo')):
        t=list(csv.reader(open(os.path.join(L.REPO,'auditoria',nome),encoding='utf-8-sig'),delimiter=';')); c=t[0]
        for x in t[1:]:
            q=ruim.get((x[c.index(tp)] if tp else 'evento',x[c.index(ch)]))
            if q: x[c.index('classe')]='duvidoso'; x[c.index('motivo')]+='; segunda conferencia: '+q
        K.grava(nome,c,t[1:])
    K.grava('eventos_segunda_conferencia.csv',['tipo','nome','resultado','motivo'],lin); print(ok)
    for z in lin:
        if not z[2].startswith('confirmado') : print(z[:3],z[3][:90])
    print([ (z[1],z[3]) for z in lin if 'nada grava' in z[2]])
if __name__=='__main__': main()

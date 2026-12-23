"""Eventos disparados de dentro do history: quem, quando, atraso, janela visivel ou oculta, efeitos."""
import ck2lib as L,inicio as I,janelas as J,glob,os,re,collections
def main():
    ef,D=L.scripts('efetivo'); ev={}
    for f in D:
        if f.startswith('events/'):
            for n in D[f][0].v:
                if n.k in I.EVT and n.b() and n.g('id'): ev.setdefault(n.g('id').v,(f,n))
    U=collections.OrderedDict()
    for d in('characters','titles','provinces'):
        for p in sorted(glob.glob(L.MOD+'/history/'+d+'/*.txt')):
            for a in L.analisa(L.ler(p))[0].v:
                for x,cd in ([(a,())]+list(a.anda()) if a.b() else []):
                    if x.k in I.EVT and x.b() and x.g('id') and not x.g('id').b():
                        dt=next((c.k for c in list(cd)+[a] if c.k and re.fullmatch(r'\d+\.\d+\.\d+',c.k)),''); lim=' & '.join(J.T(c.g('limit')) for c in cd if c.k and c.g('limit'))
                        U.setdefault(x.g('id').v,[]).append((d[:4],a.k if d=='characters' else os.path.basename(p)[:-4],dt,x.g('days').v if x.g('days') else '0',lim[:120]))
    for i,q in U.items():
        if i not in ev: print('INEXISTENTE',i,q[:3]); continue
        f,n=ev[i]; h=n.g('hide_window'); vis=not(h and h.v=='yes')
        ops=[o for o in n.v if o.k=='option']; c=collections.Counter(x.k for x,_ in n.anda() if x.k in('random','random_list','create_character','spawn_unit','spawn_fleet','add_artifact','declare_war','war'))
        print('VISIVEL' if vis else 'oculto',i,f[7:]+':'+str(n.l),'x%d'%len(q),q[:2],'| ops',len(ops),dict(c),'| imm','sim' if n.g('immediate') else 'nao','| efeitos na opcao',[sorted(k for k in x.keys()) if (x:=__import__('janelas') and EF(o)) else [] for o in ops][:4])
def EF(o):
    TX={'name','ai_chance','trigger','tooltip_info','custom_tooltip','show_portrait','text'}
    return {x.k:1 for x in o.v if x.k not in TX}
if __name__=='__main__': main()

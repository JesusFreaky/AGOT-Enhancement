"""Candidatos a conteudo inutil: eventos e efeitos sem caminho ate eles, arquivos vazios ou repetidos, modificadores nao citados."""
import ck2lib as L, corte as K, os, re, collections, hashlib
EVT={'character_event','letter_event','narrative_event','long_character_event','province_event','diploresponse_event','unit_event','society_quest_event'}
def main():
    ef,D=L.scripts('efetivo'); J=L.scripts('jogo')[1]; ev={}; sc={}; G=collections.defaultdict(set); raiz=set(); rep=[]
    idj={n.g('id').v for f in J if f.startswith('events/') for n in J[f][0].v if n.k in EVT and n.b() and n.g('id')}
    for f in D:
        for n in D[f][0].v:
            if f.startswith('events/') and n.k in EVT and n.b() and n.g('id'):
                if n.g('id').v in ev: rep.append((n.g('id').v,n))
                ev.setdefault(n.g('id').v,(f,n))
            elif f.startswith(('common/scripted_effects/','common/scripted_triggers/')) and n.b() and n.k: sc[n.k]=(f,n)
    def cita(n):
        s=set()
        for x,_ in n.anda():
            if not x.b() and x.v in ev and x.k in('id',None) : s.add('e'+x.v)
            elif not x.b() and x.v in ev and x.k and (x.k.isdigit() or 'event' in x.k): s.add('e'+x.v)
            if x.k in sc: s.add('s'+x.k)
        return s
    for i,(f,n) in ev.items():
        G['e'+i]=cita(n)-{'e'+i}
        if not(n.g('is_triggered_only') and n.g('is_triggered_only').v=='yes'): raiz.add('e'+i)
    for i,n in rep: G['e'+i]|=cita(n)-{'e'+i}
    for i,(f,n) in sc.items(): G['s'+i]=cita(n)-{'s'+i}
    for f in D:
        if f.startswith(('events/','common/scripted_effects/','common/scripted_triggers/')): continue
        raiz|=cita(D[f][0])
    viv=set(raiz); p=list(raiz)
    while p:
        for y in G[p.pop()]:
            if y not in viv: viv.add(y); p.append(y)
    direto=set().union(*G.values())|raiz; lin=[]
    for i,(f,n) in ev.items():
        if 'e'+i not in viv: lin.append((i,f,n.l,'mod' if ef[f.lower()][2]=='mod' else 'jogo base','nao' if 'e'+i not in direto else 'so por eventos mortos','sim' if i in idj else 'nao'))
    K.grava('inutil_eventos.csv',['evento','arquivo','linha','origem','alguem_chama','id_existe_no_jogo_base'],lin)
    print('eventos',len(ev),'sem caminho',len(lin),collections.Counter((l[3],l[4],'id do jogo' if l[5]=='sim' else 'so do AGOT') for l in lin)); print(collections.Counter(l[1] for l in lin).most_common(40))
    tt=collections.Counter(f for f,_ in ev.values()); cc=collections.Counter(l[1] for l in lin); print('arquivos de evento inteiros sem caminho',[(f,tt[f]) for f in tt if cc[f]==tt[f]])
    sm=[(i,f,n.l) for i,(f,n) in sc.items() if 's'+i not in viv]; K.grava('inutil_scripted.csv',['nome','arquivo','linha'],sm); print('scripted sem uso',len(sm),'de',len(sc),collections.Counter(s[1] for s in sm))
    # modificadores
    tok=collections.Counter()
    for f in D:
        for x,_ in D[f][0].anda():
            if not x.b(): tok[x.v]+=1
            if x.k: tok['K'+x.k]+=1
    for pa in('event_modifiers','opinion_modifiers','triggered_modifiers','nicknames','cb_types','minor_titles','objectives','artifacts'):
        t=[(n.k,f,n.l) for f in D if f.startswith('common/'+pa+'/') for n in D[f][0].v if n.b() and n.k]; u=[x for x in t if not tok[x[0]]]
        nj={n.k for f in J if f.startswith('common/'+pa+'/') for n in J[f][0].v}
        K.grava('inutil_%s.csv'%pa,['nome','arquivo','linha','existe_no_jogo_base'],[x+('sim, talvez usado pelo motor' if x[0] in nj else 'nao',) for x in u]) if pa in('event_modifiers','opinion_modifiers','nicknames','artifacts') else 0
        print(pa,len(t),'nunca citados',len(u),'so do AGOT',sum(1 for x in u if x[0] not in nj))
    vaz=[]
    h=collections.defaultdict(list); tam=0; par=collections.Counter()
    for k,(r,p,o) in ef.items():
        if o!='mod': continue
        z=os.path.getsize(p); par[r.split('/')[0]]+=z
        if r.endswith('.txt') and r.lower().startswith(L.SCRIPT) and not(D.get(r) and D[r][0].v): vaz.append((r,z))
        if z>200: h[hashlib.sha256(open(p,'rb').read()).hexdigest()].append((r,z))
    dup=[v for v in h.values() if len(v)>1]; K.grava('inutil_arquivos_repetidos.csv',['tamanho','quantidade','arquivos'],sorted([(v[0][1],len(v),' | '.join(x[0] for x in v)) for v in dup],reverse=True))
    print('vazios ou so comentario',len(vaz),collections.Counter('/'.join(v[0].split('/')[:2]) for v in vaz)); K.grava('inutil_arquivos_vazios.csv',['arquivo','bytes'],vaz)
    print('grupos repetidos',len(dup),'bytes a mais',sum(v[0][1]*(len(v)-1) for v in dup)); print('peso',[(a,b>>20) for a,b in par.most_common(12)])
    print('restos',[r for r,p,o in ef.values() if o=='mod' and re.search(r'(test|copy|backup|\bold\b|\.bak|unused|~|thumbs|\.psd|\.xcf|\.rar|\.zip|TODO|desktop\.ini)',r,re.I)][:80])
    txt=[r for r in ef if False]
    # arquivos graficos sem citacao
    cit=set(os.path.basename(x.v.replace('\\','/')).lower() for f in D for x,_ in D[f][0].anda() if not x.b() and '.' in x.v)
    g=[(r,os.path.getsize(p)) for r,p,o in ef.values() if o=='mod' and r.startswith('gfx/') and r.lower().endswith(('.dds','.tga')) and not r.startswith(('gfx/flags','gfx/coats','gfx/models','gfx/loadingscreens','gfx/characters')) and os.path.basename(r).lower() not in cit and os.path.basename(r).lower().rsplit('.',1)[0]+'.dds' not in cit and os.path.basename(r).lower().rsplit('.',1)[0]+'.tga' not in cit]
    K.grava('inutil_imagens.csv',['arquivo','bytes'],g); print('imagens nunca citadas em gfx/gui',len(g),sum(z for _,z in g)>>20,'MB',collections.Counter('/'.join(r.split('/')[:3]) for r,_ in g).most_common(10))
    # territorio morto: religioes e culturas sem provincia, personagem ou citacao
    for pa in('cultures','religions'):
        for f in D:
            if f.startswith('common/'+pa+'/'):
                m=[y.k for n in D[f][0].v if n.b() for y in n.v if y.b() and y.k not in('color','graphical_cultures','male_names','female_names','alternate_start','holy_order_names') and (y.g('male_names') or y.g('color'))]; u=[y for y in m if not any(y==z for z in tok) ]
                print(f,len(m),'nunca citadas',len(u),u[:60])
if __name__=='__main__': main()

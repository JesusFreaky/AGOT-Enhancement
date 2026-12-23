"""Eventos do primeiro dia: cadeia a partir de on_startup, com sorteio, varredura global e texto/efeito local."""
import ck2lib as L, csv, os, collections, re
EVT={'character_event','letter_event','narrative_event','long_character_event','province_event','diploresponse_event','society_quest_event'}
GL={p+x for p in ('any_','random_') for x in ('character','playable_ruler','independent_ruler','province','title','landed_title','bloodline','player')}
LOCAL={'is_local_human_observer','log','is_save_game','supported_checksum','multiplayer','has_dlc','has_game_rule'}
def main():
    ef,D=L.scripts('efetivo'); ev={}; se={}
    for f in D:
        for n in D[f][0].v:
            if f.startswith('events/') and n.k in EVT and n.b() and n.g('id'): ev.setdefault(n.g('id').v,(f,n))
            if f.startswith(('common/scripted_effects','common/scripted_triggers')) and n.b(): se[n.k]=n
    oa=D['common/on_actions/00_on_actions.txt'][0]
    raiz=[x.v for x in oa.g('on_startup').g('events').v]
    def nos(n,vis):
        for x,c in n.anda():
            yield x,c
            if x.k in se and x.k not in vis:
                vis.add(x.k); yield from nos(se[x.k],vis)
    fila=[(i,0,i,'cada personagem que recebe on_startup') for i in raiz]; visto={}; 
    while fila:
        i,dia,r,lc=fila.pop(0)
        if i in visto or i not in ev or dia>3: continue
        f,n=ev[i]; c=collections.Counter()
        for x,cd in nos(n,set()):
            if x.k in ('random','random_list') : c['sorteio']+=1
            elif x.k and x.k.startswith('random_') and x.b(): c['random_*']+=1
            if x.k in GL: c['global '+x.k]+=1
            if x.k=='random' and not x.b(): c['atraso sorteado']+=1
            if x.k in LOCAL: c['local '+x.k]+=1
            if x.k=='ai': c['ai='+str(x.v)]+=1
            if x.k in ('create_character','spawn_unit','create_random_soldier','create_bloodline','create_title','transfer_artifact','add_artifact'): c[x.k]+=1
            if x.k in EVT and x.b() and x.g('id') and not x.g('id').b():
                d=x.g('days'); dd=int(d.v) if d and not d.b() and d.v.isdigit() else 0
                if not x.g('months') and not x.g('years'): fila.append((x.g('id').v,dia+dd,r,' > '.join([p.k for p in cd if p.k and p.k.startswith(('any_','random_')) and p.k!='random_list'] + (['sorteio'] if any(p.k in('random','random_list') for p in cd) else [])) or 'sem laco (chamado por '+i+')'))
        visto[i]=(f,n.l,dia,r,c,lc)
    with open(os.path.join(L.REPO,'auditoria','primeiro_dia.csv'),'w',newline='',encoding='utf-8-sig') as h:
        w=csv.writer(h,delimiter=';'); w.writerow(['evento','arquivo','linha','dia','origem_on_startup','laco_da_primeira_chamada','cria_ou_altera','sorteios','varreduras_globais','conteudo'])
        for i,(f,l,d,r,c,lc) in visto.items(): w.writerow([i,f,l,d,r,lc,sum(c[k] for k in ('create_character','spawn_unit','create_bloodline','create_title','transfer_artifact','add_artifact')),c['sorteio']+sum(v for k,v in c.items() if k=='random_*')+c['atraso sorteado'],sum(v for k,v in c.items() if k.startswith('global')),', '.join('%s x%d'%z for z in c.most_common())])
    print('on_startup',len(raiz),'inexistentes',[i for i in raiz if i not in ev],'cadeia ate dia 3',len(visto))
    for i,(f,l,d,r,c,lc) in sorted(visto.items(),key=lambda z:-sum(v for k,v in z[1][4].items() if k.startswith(('global','sorteio','random_*'))))[:32]: print(i,f+':'+str(l),'dia',d,'via',lc[:90],dict(c.most_common(9)))
    nt=[(i,f,n) for i,(f,n) in ev.items() if not(n.g('is_triggered_only') and n.g('is_triggered_only').v=='yes') and not n.g('mean_time_to_happen')]
    print('sem MTTH',len(nt),[(i,f.split('/')[1]+':'+str(n.l)) for i,f,n in nt])
main() if __name__=='__main__' else None

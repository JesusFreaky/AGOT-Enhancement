"""Classe de cada evento da configuracao inicial: F fixo no history, S sorteado que pode virar fixo, N nao cabe no history, X nao roda em campanha nova comum ou dispensavel. Leitura do codigo, sem teste em jogo."""
import csv,re,collections,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
C={
'F':{'unoccupied.1':'donos de ruina; 73 dos 123 comandos ja foram para o history'},
'S':{'roberts_rebellion.150':'conjuges e pais que faltam','roberts_rebellion.151':'filhos e irmaos','wildfire.40':'mestres alquimistas','nightswatch.999':'oficiais da Patrulha','slavery.4004':'escravos e mercadores','kingsguard.16':'vagas da Guarda Real','dothraki.203':'Dosh Khaleen','dothraki.870':'casamento de filhos nomades','free_cities.11027':'principes de Lorath','free_cities.223':'sacerdotes de Norvos','dynastic_rivalry.200':'rivais fixos','dynastic_rivalry.201':'rivais fixos','dynastic_rivalry.202':'rivais fixos','dynastic_rivalry.203':'rivais fixos','dynastic_rivalry.204':'rivais fixos','combat_trait.8':'tracos de combate','religious.1':'traco de sacerdote com terra','essos.52':'eunucos e guerreiros de Hyrkoon','religious.65':'fe sincretica da IA','volantis.301':'partido dos triarcas','high_valyrian.1':'origem valiriana de casas (depende tambem de regra)'},
'N':{'roberts_rebellion.1':'orquestra tudo; blocos separados na tabela abaixo','roberts_rebellion.2':'criador de governantes: so existe depois do lobby','roberts_rebellion.160':'separa jogador de IA','roberts_rebellion.161':'meistre e sacerdote de quem e jogador','maintenance.59':'regioes ativas pela capital dos jogadores','GR.566':'escolha do anfitriao','customizer_houses.1':'casa do criador de governantes','dynamic_coa.0':'regra de jogo','dynamic_coa.1':'regra de jogo','mega_wars.3':'lados da guerra conforme quem manda em quem na data','mega_wars.42':'opiniao de vassalo conforme quem manda em quem na data','bankruptcy.20':'bancos e dividas, variaveis entre personagens vivos','faction_event_new.90':'medo, calculado do reino atual','cadet.10':'opiniao entre casas vivas','free_cities.17':'opiniao entre membros vivos','maintenance.42':'capital conforme as terras da data','maintenance.49':'cargos da IA','maintenance.50':'foco conforme a idade na data','maintenance.54':'modificadores que se ligam sozinhos','maintenance.34':'reposicao de tropas','maintenance.2':'relogio de 5 anos','maintenance.4':'relogio de 10 anos','reeducation.22':'nivel de estudo conforme a idade na data','689':'regra de eleicao conforme a lei atual','HF.23205':'efeito de religiao conforme as doutrinas','HF.23778':'chefe religioso conforme as doutrinas','HFP.11051':'bonus de quem e comandante na data','royal_proclamations.998':'sistema que continua na partida','religious.102':'autoridade conforme o tamanho do reino','slavery.1000':'nivel conforme a construcao atual','traditional_claims.199':'depende de regra e das linhagens','traditional_claims.220':'linhagem herdada da mae','66115':'titulo de principe conforme a familia viva'},
'X':{'JD.60005':'so jogo salvo','CM.10002':'so jogo salvo','maintenance.498':'so jogo salvo','maintenance.499':'so jogo salvo','REP.908':'so jogo salvo','REP.905':'so jogo salvo (via REP.908)','HF.1':'so mundo despedacado','HF.2':'so mundo despedacado','HF.5':'so comeco alternativo','HF.23035':'so comeco aleatorio','valyria.999':'antes de 7886, fora dos cenarios (nao mexer)','critical.0':'homenagens; desligado em multiplayer','feast_for_crows.999':'aviso de spoiler, so em 8299.6.1'}}
C['S']['valyrian_steel.998']='espadas de quem tem o traco: dono unico pode ser fixo, por data'
C['S']['HF.20372']='modificador de coroacao sorteado para reis vivos'
C['S']['HFP.24025']='ancioes criados com sorteio, lei conforme DLC e doutrina'
C['N']['dragon.0']='entrega o chicote ao amigo do dragao, e amizade ainda nao vale no dia 0'
C['N']['wildling.1']='vale tambem para governantes gerados pelo jogo'
C['N']['pirate.1']='vale tambem para governantes gerados pelo jogo'
C['N']['pirate.199']='vale tambem para governantes gerados pelo jogo'
C['N']['nightswatch.21']='so roda se a Patrulha estiver sem comandante, com escolhido sorteado'
C['N']['dothraki.900']='regra de escravidao e cortesas geradas pelo jogo'
C['N']['maintenance.41']='roda tambem ao carregar jogo salvo'
C['N']['maintenance.53']='roda tambem ao carregar jogo salvo'
def main():
    R=list(csv.DictReader(open('auditoria/primeiro_dia.csv',encoding='utf-8-sig'),delimiter=';')); I={r['evento']:r for r in R}
    K={i:(c,m) for c,d in C.items() for i,m in d.items()}
    T={}
    for i,r in I.items():
        L=open('mod/AGOT Enhancement/'+r['arquivo'],encoding='latin-1').read().split('\n') if r['arquivo'] not in T else T[r['arquivo']]; T[r['arquivo']]=L
    def tx(i):
        L=T[I[i]['arquivo']]; j=int(I[i]['linha'])-1; b=[]
        while not L[j].startswith('}'): b.append(re.sub('#.*','',L[j])); j+=1
        return '\n'.join(b)
    ch=lambda i:set(re.findall(r'_event\s*=\s*\{\s*id\s*=\s*([\w.]+)',tx(i)))&set(I)
    D={i for i in I if I[i]['origem_on_startup']==i}|{'roberts_rebellion.1','roberts_rebellion.2','roberts_rebellion.160','roberts_rebellion.161'}
    for i in list(D): D|=ch(i)
    print('sem classe',sorted(D-set(K)),'classe sem evento',sorted(set(K)-D))
    n=collections.Counter()
    with open('auditoria/classes_inicio.csv','w',newline='',encoding='utf-8-sig') as h:
        w=csv.writer(h,delimiter=';'); w.writerow(['evento','classe','motivo','primeiro_dia','roda_na_virada_do_dia_1','tem_sorteio','laco'])
        for r in R:
            i=r['evento']
            if i in D and i in K:
                v='sim' if r['dia']=='1' or i in('combat_trait.8',) else ''
                w.writerow([i,*K[i],r['dia'],v,'sim' if int(r['sorteios']) else '',r['laco_da_primeira_chamada']]); n[K[i][0]]+=1; n[K[i][0]+' virada']+=v=='sim'
    print(dict(n),'total',len(D),'restantes da cadeia (jogo normal ou consequencia)',len(I)-len(D))
main()

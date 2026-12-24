"""Quatro consertos de events/wikid.txt (missao da espada e viagens). Uso: wikid_consertos.py <1..4> | confere <ref>"""
import sys,re,os,glob,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from itens1a5 import le,grava,fim,linha,M,R
W='events/wikid.txt'; D='events/duel_engine_output_events.txt'; O='events/on_action_events.txt'; L='localisation/00_wikid_loc.csv'
G='someone_doing_valyrian_sword'; C='AGOTE_valyrian_sword_quester'
def troca(s,a,b,n=1):
    a=a.replace('\n','\r\n'); b=b.replace('\n','\r\n'); assert s.count(a)==n,(s.count(a),a); return s.replace(a,b)
def um():
    s=le(W)
    s=troca(s,'\t\tNOT = { has_global_flag = %s }\n'%G,'\t\tOR = {\n\t\t\tNOT = { has_global_flag = %s }\n\t\t\thad_global_flag = { flag = %s days = 1500 } #no quest lasts this long: the quester was lost\n\t\t}\n'%(G,G))
    s=troca(s,'\t\tset_global_flag = %s\n'%G,'\t\tclr_global_flag = %s #restart the date\n\t\tset_global_flag = %s\n\t\tset_character_flag = %s\n'%(G,G,C))
    i=s.index('\tid = wikid.51\r\n'); j=s.index('\tid = wikid.52\r\n'); b=s[i:j]
    b=troca(b,'\t\tclr_global_flag = %s\n'%G,'\t\tif = {\n\t\t\tlimit = { has_character_flag = %s }\n\t\t\tclr_character_flag = %s\n\t\t\tclr_global_flag = %s\n\t\t}\n'%(C,C,G))
    b=troca(b,'\timmediate = {\n','\tfail_trigger_effect = { #no longer on the quest: let someone else try\n\t\tif = {\n\t\t\tlimit = { has_character_flag = %s }\n\t\t\tclr_character_flag = %s\n\t\t\tclr_global_flag = %s\n\t\t}\n\t}\n\n\timmediate = {\n'%(C,C,G))
    grava(W,s[:i]+b+s[j:])
    # o duelo soltava a vaga com a missao ainda em andamento
    d=le(D); d,n=re.subn(r'\t+clr_global_flag = %s[ \t]*\r\n'%G,'',d); assert n==2; grava(D,d)
    o=le(O); i=o.index('\tid = 45340\r\n'); k=o.index('\timmediate = {\r\n',i)+len('\timmediate = {\r\n')
    grava(O,o[:k]+'\t\t#Valyrian sword quester dies: let someone else try\r\n\t\tif = {\r\n\t\t\tlimit = { has_character_flag = %s }\r\n\t\t\tclr_global_flag = %s\r\n\t\t}\r\n'%(C,G)+o[k:])
def dois(): grava(W,troca(le(W),'set_character_flag = wikid_intimidation_used','set_character_flag = wikid_intimidate_used'))
def tres():
    s=le(L)
    s=troca(s,'Your ship fired its cannons at the pirate ship, the pirate ship fired its cannons at you, then you fired your cannons at the pirate ship and it fired its cannons back at you.','Your ship loosed its ballistae at the pirate ship, the pirate ship loosed its ballistae at you, then you loosed your ballistae at the pirate ship and it loosed its ballistae back at you.')
    grava(L,troca(s,'gran ca\xf1on colocada','gran balista colocada'))
TX='EVTOPTEwikid.295 EVTOPTGwikid.295 TOOLTIPwikid.296D EVTDESCwikid.297 EVTOPTAwikid.297'.split()+['EVTDESC%swikid.309'%c for c in 'BCDEFG']+['TOOLTIPwikid_manual_tour']+['TOOLTIPwikid_%s_%s'%(a,b) for a in('manual_tour','jade_sea') for b in 'sml']
def quatro():
    s=le(W)
    a=s.index('\t# option = { # Manual tour'); e=s.index('\toption = { # Tour the nine wonders',a); assert all(x.strip().startswith('#') for x in s[a:e].split('\n') if x.strip()); s=s[:a]+s[e:]
    # blocos 'if' que so valem para as duas viagens que nao existem mais
    n=0; p=0
    while 1:
        m=re.compile(r'^\t+if = \{[^\r\n]*\r\n\t+limit = \{ has_character_flag = (manual_tour|touring_jade_sea) \}',re.M).search(s,p)
        if not m: break
        s=s[:m.start()]+s[linha(s,fim(s,m.start())):]; p=m.start(); n+=1
    print('blocos',n)
    # retratos das paradas: a visita real usa os mesmos
    s,q=re.subn(r'OR = \{\r\n\t+has_character_flag = manual_tour[ \t]*\r\n\t+has_character_flag = touring_royal_progress\r\n\t+\}','has_character_flag = touring_royal_progress',s); print('OR',q)
    s,c=re.subn(r'\t+clr_character_flag = manual_tour\r\n','',s); print('clr',c); assert 'manual' not in re.sub('#[^\n]*','',s)
    s=troca(s,'#Manual Tour','#Royal progress'); grava(W,s)
    l=le(L)
    for t in TX:
        l,n=re.subn(r'(?m)^%s;[^\n]*\n'%re.escape(t),'',l); assert n==1,(t,n)
    grava(L,l)
def confere(ref):
    tudo={p[len(M):].replace(os.sep,'/'):open(p,'rb').read().decode('latin-1') for x in('events','decisions','common','localisation') for p in glob.glob(M+x+'/**/*.*',recursive=True) if p.endswith(('.txt','.csv'))}
    for p in(W,D,O,L):
        n=tudo[p]; v=subprocess.run(['git','show',ref+':mod/AGOT Enhancement/'+p],cwd=R,capture_output=True).stdout.decode('latin-1')
        sc=re.sub('#[^\n]*','',n)
        print(p,'linhas',v.count('\n'),'->',n.count('\n'),'| LF solto',len(re.findall(r'(?<!\r)\n',n)),'| chaves',sc.count('{')-sc.count('}') if p!=L else '-')
        if p==W:
            I=lambda t:re.findall(r'(?m)^\tid = (\S+)',t); print('  mesmos eventos',I(v)==I(n))
            f=lambda t:sorted(re.findall(r'(?:wealth|prestige|piety|chance|add_artifact|add_trait|death_reason) = \S+|(?m:^\t+\d+ = \{(?! save_event_target_as))',t)); print('  mesmos custos, chances, premios e mortes',f(v)==f(n))
            z=lambda t:t[t.index('\tid = wikid.80\r'):t.index('\tid = wikid.250\r')]; print('  trecho de Valiria (80 a 125) igual',z(v)==z(n))
    T='\n'.join(re.sub('#[^\n]*','',x) if p.endswith('.txt') else x for p,x in tudo.items())
    print('citacoes a textos tirados',[t for t in TX if re.search(re.escape(t)+r'\b(?!\.)',T)])
    print('manual_tour',len(re.findall('manual_tour|manual_destination',T)),'| intimidation',T.count('wikid_intimidation_used'),'| intimidate',T.count('wikid_intimidate_used'))
    print('vaga: pega',T.count('set_character_flag = '+C),'solta',T.count('clr_global_flag = '+G),'| marcas de viagem gravadas',sorted(set(re.findall(r'set_character_flag = (touring_\w+)',T))))
    print('canhao',re.findall(r'(?im)^[^;\n]*wikid[^;\n]*;.*(?:cannon|ca\xf1on|canon)',T))
if __name__=='__main__': confere(sys.argv[2]) if sys.argv[1]=='confere' else (um,dois,tres,quatro)[int(sys.argv[1])-1]()

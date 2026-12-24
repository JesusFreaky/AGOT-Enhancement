"""Conta num save quem a IA pode por no Circulo do Represeiro, por povo. So leitura. Uso: python -B ferramentas/mede_circulo.py save.ck2
Estimativa: repete os gatilhos de 26_ae_circulo.txt e o member_score sem o peso exato do motor."""
import sys,re,collections,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mede_ia import *
f=lambda b,k:(re.search(r'\t%s="?([^"\s]+)'%k,b) or [0,''])[1]
d,t,C=le(sys.argv[1]);Y=int(d[:4])
dyn={m[1]:(f(m[2],'culture'),f(m[2],'religion')) for m in re.finditer(r'(?ms)^\t\t(\d+)=\n\t\t\{(.*?)^\t\t\}',bloco(t,'dynasties'))}
own=collections.defaultdict(list)
for m in re.finditer(r'(?ms)^\t\t(\w_[\w-]+)=\n\t\t\{(.*?)^\t\t\}',bloco(t,'title')):
    if f(m[2],'holder'): own[f(m[2],'holder')].append(m[1])
HC={}
for p in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mod/AGOT Enhancement/history/characters/*.txt')):
    for m in re.finditer(r'(?ms)^(\d+)\s*=\s*\{(.*?)^\}',re.sub('#.*','',open(p,encoding='cp1252').read())):
        c=re.search(r'culture\s*=\s*"?(\w+)',m[2]);r=re.search(r'religion\s*=\s*"?(\w+)',m[2]);HC[m[1]]=(c and c[1] or '',r and r[1] or '')
WC={'wildling','thenn','frozen_shore','hornfoot','cannibal_clan','nightrunner','giant'};NC={'northman','crannogman','hill_clansman','skagosi'}
AN={'wolf','crow','eagle','shadowcat','boar','snowbear','brownbear','direwolf','dog','sea_lion','whale','greensight'}
OG={'old_gods','old_gods_reformed','beyond_wall_old_gods','beyond_wall_old_gods_reformed','thenn_rel','mountain_old_gods'}
tot=collections.Counter();ok=collections.Counter();L=[]
for i,b in C.items():
    if '\td_d=' in b or Y-int(f(b,'b_d').split('.')[0])<16: continue
    D=dyn.get(f(b,'dnt'),('',''));h=HC.get(i,('',''))
    cu=f(b,'cul') or D[0] or h[0];fe=f(b,'rel') or D[1] or h[1]
    if fe not in OG: continue
    T={TR[int(x)-1][0] for x in (re.search(r'\ttr=\{([^}]*)\}',b) or [0,''])[1].split()}
    g='povo livre' if cu in WC else 'cranogmanos' if cu=='crannogman' else 'Norte' if cu in NC else 'outros'
    tot[g]+=1
    n=max((x[0] for x in own[i]),key='bcdke'.index) if own[i] else ''
    if T&{'kingsguard','nightswatch','maester','archmaester','cynical','incapable'} or n in('k','e') or (n=='d' and cu not in WC) or i=='2126' or 'imprisoned' in b: continue
    le_=attr(b)[4];gi=bool(T&AN);th=f(b,'gov')=='theocracy_government'
    if gi or 'mystic' in T or cu in WC and ('zealous' in T or th or le_>=6) or cu in NC and (th or le_>=10 or 'zealous' in T and le_>=7):
        ok[g]+=1;s=10*(4 if gi else 1)*(1.5 if cu in WC else 1)*(2 if 'mystic' in T else 1)*(1.5 if 'zealous' in T else 1)*(1.5 if le_>=10 else 1)+3*le_
        L.append((s,g,f(b,'bn'),n,sorted(T&(AN|{'mystic','zealous'})),le_))
L.sort(reverse=True)
print(d,'adultos dos Deuses Antigos',tot.most_common());print('candidatos',ok.most_common(),'com o dom',collections.Counter(x[1] for x in L if set(x[4])&AN))
print('15 primeiros',collections.Counter(x[1] for x in L[:15]))
for x in L[:15]: print(' ',x)

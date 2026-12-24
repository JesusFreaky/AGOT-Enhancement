"""Pesos de obra da IA: renda primeiro; quartel, estaleiro e reforco de muralha so depois da renda.
Roda uma vez so (para se ja aplicado). O jogador continua vendo tudo: a trava so vale para ai = yes."""
import re,os
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mod','AGOT Enhancement','common','buildings')
PESO=[(r'ca_town_\d$',lambda i:162-2*i),(r'tp_town_\d$',lambda i:162-2*i),(r'ct_marketplace_\d$',lambda i:164-2*i),(r'ct_port_\d$',lambda i:158-2*i),
(r'(ca|ct|tp)_wall_\d$',lambda i:112-2*i),(r'(ca|ct|tp)_wall_q_\d$',lambda i:42-2*i),(r'(ca|tp)_shipyard_\d$',lambda i:47-2*i),(r'tp_monastery_\d$',lambda i:97-i)]
TRAVA={'ca_barracks_1':'ca_town_1','ca_militia_barracks_1':'ca_town_1','ca_stable_1':'ca_town_1','ca_shipyard_1':'ca_town_2','ca_wall_q_1':'ca_town_3',
'ct_barracks_1':'ct_marketplace_2','ct_wall_q_1':'ct_marketplace_3','tp_barracks_1':'tp_town_1','tp_elite_barracks_1':'tp_town_1','tp_shipyard_1':'tp_town_2','tp_wall_q_1':'tp_town_3'}
for a in('castles.txt','cities.txt','temples.txt'):
    p=os.path.join(M,a);t=open(p,encoding='cp1252',newline='').read();assert 'AGOTE: a IA' not in t;n=0;feitas=[]
    def f(m):
        global n
        nome,b=m[1],m[0]
        for r,F in PESO:
            if re.match(r,nome):
                b,k=re.subn(r'(?m)^(\t\tai_creation_factor\s*=\s*)\d+',lambda q:q[1]+str(F(int(nome[-1]))),b);assert k==1,nome;n+=1
        if nome in TRAVA:
            g='\t\t\tOR = { FROM = { ai = no } FROMFROM = { has_building = %s } FROMFROM = { has_building = %s } } # AGOTE: a IA faz a renda antes\r\n'%(nome,TRAVA[nome])
            q=re.search(r'(?m)^\t\tpotential\s*=\s*\{[ \t]*\r\n',b)
            b=b[:q.end()]+g+b[q.end():] if q else re.sub(r'(?m)^(\t\tdesc = [^\r]*\r\n)',lambda z:z[1]+'\t\tpotential = {\r\n'+g+'\t\t}\r\n',b,count=1)
            assert g in b,nome;feitas.append(nome)
        return b
    t=re.sub(r'(?ms)^\t(\w+)\s*=\s*\{(.*?)^\t\}',f,t)
    open(p,'w',encoding='cp1252',newline='').write(t);print(a,n,feitas)

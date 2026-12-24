"""Eventos em que a IA paga sem olhar o ouro, ou escolhe no cara ou coroa entre um fim ruim e um bom.
python -B escolhas_ia.py        lista
python -B escolhas_ia.py w      poe o peso de ouro nas opcoes pagas (pode rodar de novo: pula o que ja olha ouro)"""
import re,os,glob,sys,collections
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','mod','AGOT Enhancement')
FORA=re.compile(r'^(wikid|valyria|high_valyrian|ae_|alayne|clash_of_kings_purple|clash_of_kings_red|council_dawn|crows_eye|dornish_plan|for_the_watch|long_night|north_remembers|queens_trial|second_dance|stoneheart|young_griff)') # Valiria e cadeias do que houve se
def limpa(s): return re.sub(r'#[^\r\n]*',lambda m:' '*len(m[0]),s)
def fim(s,i):
    n=1
    while n: n+={'{':1,'}':-1}.get(s[i],0);i+=1
    return i
def filhos(c,a,b):
    """(chave,ini,fim_do_valor,bloco?) dos filhos diretos"""
    r=[];i=a
    P=re.compile(r'\s*("[^"]*"|[^\s={}<>]+)\s*(?:[<>]?=\s*(\{|"[^"]*"|[^\s{}]+))?')
    while i<b:
        m=P.match(c,i)
        if not m or m.end()>b: break
        if m[2]=='{': e=fim(c,m.end());r.append((m[1],m.start(1),e,m.end()));i=e
        else: r.append((m[1],m.start(1),m.end(),None));i=m.end()
    return r
def pulsos():
    on=limpa(open(M+'/common/on_actions/00_on_actions.txt',encoding='cp1252').read());d=collections.defaultdict(set)
    for m in re.finditer(r'(?m)^(on_\w+)\s*=\s*\{',on):
        for x in re.findall(r'(?:=\s*|\n\s*)([A-Za-z_+]*\.?\d+(?:\.\d+)?)\b',on[m.end():fim(on,m.end())]): d[x].add(m[1])
    return d
def eventos():
    for f in sorted(glob.glob(M+'/events/*.txt')):
        if FORA.match(os.path.basename(f)): continue
        s=open(f,encoding='cp1252',newline='').read();c=limpa(s)
        L=[]
        for m in re.finditer(r'(?m)^(\w*event)\s*=\s*\{',c):
            e=fim(c,m.end());F=filhos(c,m.end(),e-1);d={k:c[i:j] for k,i,j,_ in F}
            ops=[(i,j,b,filhos(c,b,j-1)) for k,i,j,b in F if k=='option' and b]
            L.append((m[1],d,ops))
        yield f,s,c,L
def custo(c,o):
    for k,i,j,b in o[3]:
        t=c[i:j]
        q=re.fullmatch(r'wealth\s*=\s*-([\d.]+)',t)
        if q: return ('w',float(q[1]))
        q=re.fullmatch(r'scaled_wealth\s*=\s*-([\d.]+)',t)
        if q: return ('s',float(q[1]),None,None)
        q=re.fullmatch(r'scaled_wealth\s*=\s*\{\s*value\s*=\s*-([\d.]+)(?:\s*min\s*=\s*-([\d.]+))?(?:\s*max\s*=\s*-([\d.]+))?\s*\}',t)
        if q: return ('s',float(q[1]),q[2] and float(q[2]),q[3] and float(q[3]))
        q=re.fullmatch(r'transfer_scaled_wealth\s*=\s*\{\s*from\s*=\s*ROOT\s+to\s*=\s*\w+\s+value\s*=\s*([\d.]+)(?:\s*min\s*=\s*([\d.]+))?(?:\s*max\s*=\s*([\d.]+))?\s*\}',t)
        if q: return ('s',float(q[1]),q[2] and float(q[2]),q[3] and float(q[3]))
def gat(k,x):
    n=lambda v:'%g'%round(v,3)
    if k[0]=='w': return 'wealth = '+n(k[1]*x)
    if k[2] is None and k[3] is None: return 'scaled_wealth = '+n(k[1]*x)
    return 'scaled_wealth = { value = %s%s%s }'%(n(k[1]*x),' min = '+n(k[2]*x) if k[2] else '',' max = '+n(k[3]*x) if k[3] else '')
def main():
    W='w' in sys.argv[1:];P=pulsos();tot=0;evs=0;por=collections.Counter()
    for f,s,c,L in eventos():
        ins=[]
        for tipo,d,ops in L:
            if tipo=='province_event' or len(ops)<2 or re.fullmatch(r'ai\s*=\s*no',d.get('ai','')) or 'hide_window' in d: continue
            if re.search(r'=\s*(73555|RIP\.11053)$',d.get('id','')): continue # opcoes sem peso proprio de proposito
            cs=[custo(c,o) for o in ops]
            if not any(cs) or all(cs): continue
            alvo=[];tem=[any(k=='ai_chance' for k,*_ in o[3]) for o in ops]
            for q,o in enumerate(ops):
                if not cs[q]: continue
                ac=next((c[i:j] for k,i,j,_ in o[3] if k=='ai_chance'),'')
                if re.search(r'wealth|loan|income',ac): continue
                if re.search(r'(^|\s)ai\s*=\s*no',''.join(c[i:j] for k,i,j,_ in o[3] if k=='trigger')): continue
                alvo.append(q)
            if not alvo: continue
            evs+=1
            for q,o in enumerate(ops):
                i,j,b,F=o
                li=s.rfind('\n',0,i)+1;tab=re.match(r'[ \t]*',s[li:])[0]
                if tab!=s[li:i]: tab='\t'
                mod=lambda g,fa:'%s\t\tmodifier = { factor = %s NOT = { %s } }\r\n'%(tab,fa,g)
                if q in alvo:
                    k=cs[q];txt=mod(gat(k,1),'0')+mod(gat(k,3),'0.25')
                    if not tem[q]: txt+=tab+'\t\tmodifier = { factor = 0.5 trait = greedy }\r\n'
                    tot+=1;por[os.path.basename(f)]+=1
                    if tem[q]:
                        x=next(y for y in F if y[0]=='ai_chance');p=x[2]-1
                        ins.append((p,'\r\n'+txt+tab+'\t'))
                    else: ins.append((b_fim(s,j),tab+'\tai_chance = { # AGOTE: a IA olha o ouro\r\n'+tab+'\t\tfactor = 100\r\n'+txt+tab+'\t}\r\n',))
                elif not any(tem): ins.append((b_fim(s,j),tab+'\tai_chance = { factor = 100 }\r\n'))
        if W and ins:
            for p,t in sorted(ins,reverse=True):
                s=s[:p]+t+s[p:]
            open(f,'w',encoding='cp1252',newline='').write(s)
    print('eventos',evs,'opcoes',tot,por.most_common(20))
def b_fim(s,j):
    """comeco da linha do } que fecha a opcao; se ele divide a linha, o proprio }"""
    li=s.rfind('\n',0,j-1)+1
    return li if s[li:j-1].strip()=='' else j-1
if __name__=='__main__': main()

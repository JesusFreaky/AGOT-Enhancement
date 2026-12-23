"""Classifica os avisos do Validator e grava auditoria/validator/triagem.csv (so os que a auditoria nao tinha)."""
import re, csv, os, glob, collections
import triagem as T, ck2lib as L
R=L.REPO
def eventos():
    ev=set()
    for f in glob.glob(os.path.join(R,'mod','AGOT Enhancement','events','*.txt')):
        t=re.sub(r'#[^\n]*','',open(f,encoding='cp1252',errors='replace').read())
        for b in re.findall(r'(?ms)^\w*event\s*=\s*\{(.*?)^\}',t):
            m=re.search(r'(?m)^(?:\t| {1,4})?\s?id\s*=\s*([\w.\-]+)',b) or re.match(r'\s*id\s*=\s*([\w.\-]+)',b)
            if m: ev.add(m[1].lower())
    return ev
INEX={'Artifact':'artefato inexistente','WonderUpgrade':'melhoria de maravilha inexistente','CasusBelli':'CB inexistente','Plot':'trama inexistente','Objective':'ambicao inexistente','Trait':'traco inexistente','Nickname':'apelido inexistente','OpinionModifier':'modificador de opiniao inexistente','Building':'construcao inexistente'}
def classe(x,ev):
    m=x['msg']; q=re.search(r'"([^"]+)" is not a valid (\w+)',m)
    if q:
        v,t=q[1],q[2]
        if t.endswith('EventId'): return ('aviso','evento chamado com o tipo errado') if v.lower() in ev else ('erro','evento inexistente')
        if re.match(r'(ROOT|FROM|PREV|THIS|event_target:)',v): return ('provavel','escopo invalido')
        if t in INEX: return ('erro',INEX[t])
        if v.endswith('_trade_route'): return ('erro','rota de comercio inexistente')
        if t in('LocalizationKey','Key'): return ('aviso','texto ausente')
        return ('provavel','valor nao aceito')
    if m.startswith('Duplicate IDs in file names'): return ('erro','provincia com dois arquivos de history')
    if m.startswith('Duplicate ID'): return ('aviso','texto com chave repetida') if 'localisation' in m else ('erro','ID duplicado')
    if m.startswith('Bad syntax'): return ('provavel','sintaxe')
    if re.match(r'Invalid node|Incorrect Literal',m): return ('provavel','comando ou condicao fora do lugar')
    if re.match(r'No direct match|Invalid use of|There were no setters|This event target|This scope',m): return ('provavel','escopo invalido')
    if m.startswith('Localization error'): return ('aviso','comando invalido em texto')
    if 'was not found in localization' in m: return ('aviso','texto ausente')
    if 'never called' in m: return ('aviso','evento nunca chamado')
    if x['arq'].startswith('history/') : return ('aviso','history: datas, casamento, morte, gemeos')
    return ('aviso','estilo ou redundancia')
if __name__=='__main__':
    ev=eventos(); a=T.main(); vis=set(); out=[]; tot=collections.Counter(); novo=collections.Counter()
    for x in a:
        if x['orig'] not in('AGOT','herdado do jogo'): continue
        g,t=classe(x,ev); tot[x['orig'],g]+=1
        k=(x['arq'],x['lin'],x['msg'])
        if x['ja'] or k in vis: continue
        vis.add(k); novo[x['orig'],g,t]+=1; out.append((g,t,x['orig'],x['arq'],x['lin'],x['ctx'],x['msg']))
    o={'erro':0,'provavel':1,'aviso':2}; out.sort(key=lambda r:(o[r[0]],r[1],r[3],r[4]))
    with open(os.path.join(R,'auditoria','validator','triagem.csv'),'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';'); w.writerow('gravidade tipo origem arquivo linha contexto mensagem'.split()); w.writerows(out)
    print(len(a),collections.Counter(x['orig'] for x in a)); print('total',dict(tot)); print('novos',len(out))
    for k,n in sorted(novo.items(),key=lambda z:(o[z[0][1]],-z[1])): print(n,k)
    for r in out:
        if r[0]=='erro': print(r[1],'|',r[2],'|',r[3],r[4],'|',r[6][:80])

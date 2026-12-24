"""Modificadores, opinioes, alvos e tracos que o codigo consulta e nada aplica. Uso: nunca_aplicado.py [filtro de arquivo]"""
import re,glob,sys,collections as c
M='mod/AGOT Enhancement/'; T={}
for d in('events','decisions','common','history'):
    for f in glob.glob(M+d+'/**/*.txt',recursive=True):
        if re.search(r'landed_titles|dynasties|cultures',f): continue
        T[f.replace('\\','/')[len(M):]]=re.sub(r'#[^\n]*','',open(f,encoding='cp1252',errors='replace').read())
A='\n'.join(T.values()); F=re.compile(sys.argv[1] if len(sys.argv)>1 else '.')
ap_mod=set(re.findall(r'\bname\s*=\s*"?([\w.\-]+)',A))|set(re.findall(r'\b(?:add_\w*modifier|modifier)\s*=\s*"?([\w.\-]+)',A))
ap_op=set(re.findall(r'\b(?:reverse_)?opinion\s*=\s*\{[^{}]*?modifier\s*=\s*"?([\w.\-]+)',A))|set(re.findall(r'\badd_opinion\w*\s*=\s*\{[^{}]*?modifier\s*=\s*"?([\w.\-]+)',A))
alvo=set(re.findall(r'persistent_event_target\s*=\s*\{[^{}]*?name\s*=\s*"?([\w.\-]+)',A))|set(re.findall(r'save_(?:global_|persistent_)?event_target_as\s*=\s*"?([\w.\-]+)',A))
fora=c.defaultdict(list)
for f,t in T.items():
    if not F.search(f): continue
    for rx,ok,n in((r'has_(?:character|province|holding|dynasty|title|society)?_?modifier\s*=\s*"?([\w.\-]+)',ap_mod,'modificador'),(r'(?:has_|reverse_has_)opinion_modifier\s*=\s*\{[^{}]*?modifier\s*=\s*"?([\w.\-]+)',ap_op,'opiniao'),(r'event_target:([\w.\-]+)',alvo,'alvo')):
        for m in re.finditer(rx,t):
            if m.group(1) not in ok and m.group(1) not in('yes','no'): fora[n,m.group(1)].append('%s:%d'%(f,t[:m.start()].count('\n')+1))
for (n,k),v in sorted(fora.items()): print(n,k,len(v),v[:4])

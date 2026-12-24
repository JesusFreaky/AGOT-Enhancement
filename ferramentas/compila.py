"""Compila uma fonte de ferramentas/fontes para os arquivos do mod, tirando os textos para a localizacao.
Uso: python -B ferramentas/compila.py nome (le fontes/nome.txt; pode rodar de novo)
Na fonte: '@file caminho' comeca um arquivo; '@loc CHAVE;texto' cria texto solto;
<<texto>> depois de desc =, name = ou text = vira chave do evento atual."""
import re,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');M=os.path.join(R,'mod','AGOT Enhancement')
def compila(txt,csv):
    files={};loc={};cur=None;ev=None;n={}
    def put(k,t):
        assert ';' not in t,(k,'ponto e virgula');assert k not in loc or loc[k]==t,('chave repetida',k);t.encode('cp1252');loc[k]=t
    for l in txt.split('\n'):
        if l.startswith('@file '): cur=l[6:].strip();files[cur]=[];ev=None;continue
        if l.startswith('@loc '): k,t=l[5:].split(';',1);put(k.strip(),t.strip());continue
        if cur is None: continue
        m=re.match(r'\s*id = (\w+\.\d+)\s*$',l)
        if m: ev=m[1];n={}
        def r(m):
            t=m[2];p={'desc':'EVTDESC','name':'EVTOPT','text':'TOOLTIP'}
            c=m[1]
            if c=='text' and l.lstrip('\t').startswith('text') : c='desc'
            i=n.get(c,0);n[c]=i+1;k=p[c]+(chr(65+i) if c!='desc' or i or 'text' in l else '')+ev;put(k,t);return m[1]+' = '+k
        files[cur].append(re.sub(r'(desc|name|text) = <<(.*?)>>',r,l))
    for f,ls in files.items():
        s='\n'.join(ls).strip('\n')+'\n';assert '<<' not in s,f
        q=re.sub(r'#.*','',s);assert q.count('{')==q.count('}'),(f,q.count('{'),q.count('}'))
        open(os.path.join(M,f),'w',encoding='cp1252',newline='').write(s.replace('\n','\r\n'))
    o='#CODE;ENGLISH;FRENCH;GERMAN;;SPANISH;;;;;;;;;x\n'+''.join('%s;%s;%s;%s;;%s;;;;;;;;;x\n'%(k,t,t,t,t) for k,t in loc.items())
    open(os.path.join(M,'localisation',csv),'w',encoding='cp1252',newline='').write(o.replace('\n','\r\n'))
    return len(files),len(loc)
if __name__=='__main__':
    for a in sys.argv[1:]: print(a,*compila(open(os.path.join(R,'ferramentas/fontes',a+'.txt'),encoding='utf8').read(),'00_ae_%s.csv'%a))

# Mostra eventos ou blocos do mod: ev.py id [id...] ou ev.py -b nome [nome...] (so leitura)
import sys,re,glob
M='mod/AGOT Enhancement/'
a=sys.argv[1:];mx=9000
if a[0]=='-b':
    fs=glob.glob(M+'common/**/*.txt',recursive=True)+glob.glob(M+'decisions/*.txt')
    for f in fs:
        t=open(f,encoding='cp1252').read()
        for n in a[1:]:
            for m in re.finditer(r'(?m)^(\t*)%s\s*=\s*\{'%re.escape(n),t):
                e=re.search(r'(?m)^%s\}'%m[1],t[m.end():]);print('==',f[len(M):],'\n'+t[m.start():m.end()+(e.end() if e else 500)][:mx])
else:
    for f in glob.glob(M+'events/*.txt'):
        t=open(f,encoding='cp1252').read()
        for n in a:
            for m in re.finditer(r'(?m)^\t* *id = %s\s*(#.*)?$'%re.escape(n),t):
                s=t.rfind('\n',0,t.rfind('_event',0,m.start()))+1;e=re.search(r'(?m)^\}',t[m.end():]);print('==',f[len(M):],'\n'+t[s:m.end()+e.end()][:mx])

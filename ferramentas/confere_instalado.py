"""Compara uma pasta instalada com um commit, por hash de cada arquivo. Uso: confere_instalado.py COMMIT PASTA_DO_MOD ARQUIVO_.MOD"""
import os,sys,hashlib,subprocess
from concurrent.futures import ThreadPoolExecutor
import ck2lib as L
rev,pasta,desc=sys.argv[1:4]; pre='mod/AGOT Enhancement/'
G={}
for x in subprocess.run(['git','ls-tree','-r','-z',rev,'--','mod'],capture_output=True,cwd=L.REPO).stdout.decode('utf8').split('\0'):
    if x: a,b=x.split('\t',1); G[b]=a.split()[2]
def h(p): d=open(p,'rb').read(); return hashlib.sha1(b'blob %d\0'%len(d)+d).hexdigest()
F={pre+os.path.relpath(os.path.join(r,f),pasta).replace('\\','/'):os.path.join(r,f) for r,_,fs in os.walk(pasta) for f in fs}; F['mod/AGOT Enhancement.mod']=desc
with ThreadPoolExecutor(4) as ex: H=dict(zip(F,ex.map(h,F.values())))
f=[k for k in G if k not in H]; s=[k for k in H if k not in G]; d=[k for k in G if k in H and G[k]!=H[k]]
print('commit',rev,len(G),'pasta',len(H),'faltam',len(f),f[:5],'sobram',len(s),s[:8],'diferentes',len(d),d[:5],'MB',round(sum(os.path.getsize(p) for p in F.values())/1e6,1))

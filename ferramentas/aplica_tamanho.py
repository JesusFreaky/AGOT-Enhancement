"""Copia para o mod o que o compacta.exe gerou e passou. Uso: aplica_tamanho.py <pasta novo>"""
import os,sys,shutil,collections
import ck2lib as L, escolhe_dds as Q
N=sys.argv[1]; c=collections.Counter(); g=collections.Counter(); li=[]
for l in open(os.path.join(N,'_resultado_tga.txt'),encoding='utf-8'):
    x=l.strip().split('|')
    if x[1]=='ok' and os.path.exists(os.path.join(L.MOD,x[0])): li.append((x[0],'RLE sem perda',int(x[2]),int(x[3]),'',''))
for x in Q.ler(os.path.join(N,'_resultado_dds.txt')):
    w,h=map(int,x['dim'].split('x'))
    if Q.passa(x) and (w%4==0 and h%4==0 or w==450): li.append((x['arq'],x['fmt'],x['antes'],x['depois'],x['psnr'],x['p99']))
for a,f,b,d,_,_ in li:
    p=os.path.join(L.MOD,a)
    if not os.path.exists(p): continue
    assert os.path.getsize(p)==b,a; shutil.copyfile(os.path.join(N,a),p); c[f]+=1; g[f]+=b-d
print(c,{k:round(v/1e6,1) for k,v in g.items()})
open(os.path.join(L.REPO,'auditoria','tamanho','compactados.csv'),'w',encoding='utf-8-sig',newline='').write('arquivo;formato;antes;depois;psnr;erro_p99\r\n'+''.join(';'.join(map(str,x))+'\r\n' for x in li))

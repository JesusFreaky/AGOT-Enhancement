"""Aplica o criterio de qualidade ao resultado do compacta.exe. Uso: escolhe_dds.py <_resultado_dds.txt>"""
import sys
def ler(p):
    for l in open(p,encoding='utf-8'):
        x=l.strip().split('|')
        if x[1]=='ok': yield dict(arq=x[0],antes=int(x[2]),depois=int(x[3]),fmt=x[4],dim=x[5],psnr=float(x[7]),p99=float(x[8]),bloco=float(x[9]),alfa=float(x[10]),alfamax=int(x[11]),liso=float(x[12]))
def passa(x): return x['psnr']>=38 and x['p99']<=12 and x['bloco']<=16 and x['alfamax']<=20 and x['alfa']>=45 and x['liso']<=2.5
if __name__=='__main__':
    import collections
    c=collections.defaultdict(lambda:[0,0,0,0])
    for x in ler(sys.argv[1]):
        k=c['/'.join(x['arq'].split('/')[1:2])]; i=0 if passa(x) else 2; k[i]+=1; k[i+1]+=x['antes']-x['depois']
    for k,v in c.items(): print(k,'passam',v[0],'poupam %.1f MB'%(v[1]/1e6),'| ficam',v[2],'%.1f MB'%(v[3]/1e6))

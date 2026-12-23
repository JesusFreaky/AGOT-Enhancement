"""Medidas para PROXIMOS.md: zip por grupo, dds por pasta/formato/mips, tga com alfa inutil ou poucas cores."""
import os,struct,collections,zlib,sys
from concurrent.futures import ProcessPoolExecutor
import ck2lib as L
B=1e6
def grupo(k):
    a=k.split('/'); return '/'.join(a[:2]) if a[0]=='gfx' or k.startswith('map/terrain/') else a[0]
def um(k):
    d=open(os.path.join(L.MOD,k),'rb').read(); z=len(zlib.compress(d,6)); e=k.lower().rsplit('.',1)[-1]; x=None
    if e=='dds':
        h,w=struct.unpack('<II',d[12:20]); mip=struct.unpack('<I',d[28:32])[0]; fc=d[84:88]
        f=fc.decode('latin-1') if fc.strip(b'\0') else 'cru%d'%struct.unpack('<I',d[88:92])[0]
        base={'DXT1':((w+3)//4)*((h+3)//4)*8,'DXT3':((w+3)//4)*((h+3)//4)*16,'DXT5':((w+3)//4)*((h+3)//4)*16}.get(f,w*h*(int(f[3:])//8 if f[:3]=='cru' else 1))
        x=('dds',f,w,h,mip,max(0,len(d)-128-base))
    if e=='tga':
        il,_,t=d[0],d[1],d[2]; w,h=struct.unpack('<HH',d[12:16]); bp=d[16]//8; o=18+il
        if t in(2,10):
            n=w*h; px=bytearray()
            if t==2: px=d[o:o+n*bp]
            else:
                while len(px)<n*bp:
                    c=d[o]; o+=1; q=(c&127)+1
                    if c&128: px+=d[o:o+bp]*q; o+=bp
                    else: px+=d[o:o+bp*q]; o+=bp*q
            S=[bytes(px[i:i+bp]) for i in range(0,n*bp,bp)]; op=bp==4 and all(s[3]==255 for s in S)
            cor=len(set(S)); pal=None
            def rle(S,bp):  # tamanho RLE otimo simples por linha
                T=0
                for y in range(h):
                    r=S[y*w:(y+1)*w]; i=0; lit=0
                    while i<w:
                        j=i
                        while j<w and r[j]==r[i] and j-i<128: j+=1
                        if j-i>=(3 if bp==1 else 2): T+=1+bp; lit=0; i=j
                        else:
                            if lit==0 or lit==128: T+=1; lit=0
                            T+=bp; lit+=1; i+=1
                return T+18
            m=len(d)
            if op: m=min(m,rle([s[:3] for s in S],3))
            else: m=min(m,rle(S,bp))
            if cor<=256 and (bp==3 or op):
                idx={c:i for i,c in enumerate(set(S))}; m=min(m,cor*3+min(n+18,rle([idx[s] for s in S],1)))
            x=('tga',t,w,h,bp,op,cor,m)
    return k,len(d),z,x
if __name__=='__main__':
    F=[os.path.relpath(os.path.join(r,f),L.MOD).replace('\\','/') for r,_,fs in os.walk(L.MOD) for f in fs]
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(um,F,chunksize=40))
    a=collections.Counter(); b=collections.Counter()
    for k,s,z,x in R: a[grupo(k)]+=s; b[grupo(k)]+=z
    print('total',round(sum(a.values())/B,1),'zip',round(sum(b.values())/B,1))
    for k,v in a.most_common(24): print(' %-28s %7.1f  zip %6.1f'%(k,v/B,b[k]/B))
    c=collections.defaultdict(lambda:[0,0,0])
    for k,s,z,x in R:
        if x and x[0]=='dds': q=c[(grupo(k),x[1],'mips' if x[4]>1 else 'sem')]; q[0]+=1; q[1]+=s; q[2]+=x[5]
    print('--- dds: pasta formato mips n MB extra_mips')
    for k,v in sorted(c.items(),key=lambda t:-t[1][1])[:26]: print('  ',*k,v[0],round(v[1]/B,1),round(v[2]/B,1))
    g=collections.defaultdict(lambda:[0,0,0])
    for k,s,z,x in R:
        if x and x[0]=='tga': q=g[(grupo(k),)]; q[0]+=1; q[1]+=s; q[2]+=s-min(s,x[7])
    print('--- tga: ganho sem perda (paleta, sem alfa, RLE)'); [print('  ',k[0],v[0],round(v[1]/B,1),'ganho',round(v[2]/B,1)) for k,v in g.items()]
    d=collections.Counter()
    for k,s,z,x in R:
        if x and x[0]=='dds' and k.startswith('gfx/characters'): d[(x[2],x[3],x[1])]+=s
    print('--- retratos por medida'); [print('  ',k,round(v/B,1)) for k,v in d.most_common(14)]
    for k,s,z,x in R:
        if k.startswith('map/terrain/') and x: print('  ',k,x,round(s/B,1),'zip',round(z/B,1))

"""Compactacao sem perda. Uso: semperda.py cru|modelos|tga|telas  aplica;  semperda.py confere REV  compara o disco com REV ponto a ponto.
Nao toca em gfx/characters, map nem music."""
import os,sys,struct,subprocess
from concurrent.futures import ProcessPoolExecutor
import ck2lib as L
def u32(d,o): return struct.unpack_from('<I',d,o)[0]
def tga(d):
    il,cm,t=d[0],d[1],d[2]; w,h=struct.unpack('<HH',d[12:16]); bp=d[16]//8; o=18+il; n=w*h; pal=None
    if cm:
        a,q,b=struct.unpack('<HHB',d[3:8]); assert b in(24,32) and a==0; b//=8; pal=[d[o+i*b:o+i*b+b] for i in range(q)]; o+=q*b
    if t in(1,2,3): px=d[o:o+n*bp]
    else:
        px=bytearray()
        while len(px)<n*bp:
            c=d[o]; o+=1; q=(c&127)+1
            if c&128: px+=d[o:o+bp]*q; o+=bp
            else: px+=d[o:o+bp*q]; o+=bp*q
    assert len(px)==n*bp
    S=[pal[i] for i in px] if pal else [bytes(px[i:i+bp]) for i in range(0,n*bp,bp)]
    return w,h,d[17]&0x30,S
def rgba_tga(d):
    w,h,q,S=tga(d); return w,h,q,b''.join(s if len(s)==4 else s+b'\xff' for s in S)
def rle(S,w,h):
    o=bytearray()
    for y in range(h):
        r=S[y*w:(y+1)*w]; i=0; lit=[]
        def fl():
            if lit: o.append(len(lit)-1); o.extend(b''.join(lit)); lit.clear()
        while i<w:
            j=i+1
            while j<w and r[j]==r[i] and j-i<128: j+=1
            if j-i>1: fl(); o.append(127+j-i); o.extend(r[i]); i=j
            else:
                lit.append(r[i]); i+=1
                if len(lit)==128: fl()
        fl()
    return bytes(o)
def novo_tga(k,d):
    if d[2] not in(2,10) or d[16] not in(24,32): return None
    w,h,q,S=tga(d); op=len(S[0])==4 and all(s[3]==255 for s in S)
    if op: S=[s[:3] for s in S]
    bp=len(S[0]); hd=lambda t,cm,n,b,ds:struct.pack('<BBBHHBHHHHBB',0,cm,t,0,n,24 if cm else 0,0,0,w,h,b,ds)
    c=[hd(10,0,0,bp*8,q|(8 if bp==4 else 0))+rle(S,w,h)]
    if bp==4: c=[hd(10,0,0,32,d[17])+c[0][18:]]
    C=sorted(set(S))
    if bp==3 and len(C)<=256 and k.startswith('gfx/flags/'):
        ix={x:i for i,x in enumerate(C)}; c.append(hd(1,1,len(C),8,q)+b''.join(C)+bytes(ix[s] for s in S))
    return min(c,key=len)
def rgba_dds(d,topo=True):
    h,w=struct.unpack('<II',d[12:20]); f=d[84:88]; b=d[128:]
    if not f.strip(b'\0'):
        n=u32(d,88)//8; assert (u32(d,92),u32(d,96),u32(d,100))==(0xff0000,0xff00,0xff); b=b[:w*h*n]; assert len(b)==w*h*n
        if n==4: return w,h,bytes(b)
        o=bytearray(b'\xff')*(w*h*4); o[0::4]=b[0::3]; o[1::4]=b[1::3]; o[2::4]=b[2::3]; return w,h,bytes(o)
    q=8 if f==b'DXT1' else 16; nb=((w+3)//4)*((h+3)//4); assert len(b)>=nb*q; R=[]
    def c565(c): r,g,l=c>>11,(c>>5)&63,c&31; return (r<<3|r>>2,g<<2|g>>4,l<<3|l>>2)
    for i in range(nb):
        x=b[i*q:i*q+q]
        if q==16: assert f==b'DXT5'; al=tuple(alfa5(x)); x=x[8:]
        else: al=(255,)*16
        a,c,m=struct.unpack('<HHI',x); A,C=c565(a),c565(c)
        if q==16 or a>c: P=(A,C,tuple((2*u+v)//3 for u,v in zip(A,C)),tuple((u+2*v)//3 for u,v in zip(A,C)))
        else: P=(A,C,tuple((u+v)//2 for u,v in zip(A,C)),None)
        for z in range(16):
            p=P[(m>>2*z)&3]; R.append((0,0,0,0) if p is None else p+(al[z],))
    return w,h,R
def alfa5(x):
    a,b=x[0],x[1]; m=int.from_bytes(x[2:8],'little'); T=[a,b]+([((7-i)*a+i*b)//7 for i in range(1,7)] if a>b else [((5-i)*a+i*b)//5 for i in range(1,5)]+[0,255])
    return [T[(m>>3*z)&7] for z in range(16)]
def novo_cru(k,d):
    if d[84:88].strip(b'\0') or u32(d,88)!=32 or u32(d,28)>1 or (u32(d,92),u32(d,96),u32(d,100))!=(0xff0000,0xff00,0xff): return None
    h,w=struct.unpack('<II',d[12:20]); b=d[128:]
    if len(b)!=w*h*4 or set(b[3::4])!={255}: return None
    o=bytearray(w*h*3); o[0::3]=b[0::4]; o[1::3]=b[1::4]; o[2::3]=b[2::4]
    H=bytearray(d[:128]); struct.pack_into('<I',H,20,w*h*3 if u32(d,8)&0x80000 else w*3); struct.pack_into('<II',H,88-8,0x40,0); struct.pack_into('<I',H,88,24); struct.pack_into('<I',H,104,0); return bytes(H+o)
def novo_modelo(k,d):
    if d[84:88]!=b'DXT5' or u32(d,28)>1: return None
    h,w=struct.unpack('<II',d[12:20]); b=d[128:]; n=((w+3)//4)*((h+3)//4)
    if len(b)!=n*16: return None
    o=bytearray()
    for i in range(n):
        x=b[i*16:i*16+16]
        if min(alfa5(x))<255: return None
        a,c,m=struct.unpack('<HHI',x[8:])
        if a<c: a,c,m=c,a,m^0x55555555
        elif a==c: m=0
        o+=struct.pack('<HHI',a,c,m)
    H=bytearray(d[:128]); struct.pack_into('<I',H,20,n*8); struct.pack_into('<I',H,80,4); H[84:88]=b'DXT1'; return bytes(H+o)
def novo_tela(k,d):
    if d[84:88] not in(b'DXT1',b'DXT5') or u32(d,28)<=1: return None
    h,w=struct.unpack('<II',d[12:20]); n=((w+3)//4)*((h+3)//4)*(8 if d[84:88]==b'DXT1' else 16); H=bytearray(d[:128])
    struct.pack_into('<I',H,8,u32(d,8)&~0x20000); struct.pack_into('<I',H,28,0); struct.pack_into('<I',H,108,u32(d,108)&~0x400008); return bytes(H)+d[128:128+n]
MODO={'cru':(('gfx/interface/','gfx/event_pictures/','gfx/loadingscreens/'),'.dds',novo_cru),'modelos':(('gfx/models/',),'.dds',novo_modelo),
 'tga':(('gfx/flags/','gfx/coats_of_arms/','gfx/interface/','gfx/traits/','gfx/event_pictures/'),'.tga',novo_tga),'telas':(('gfx/loadingscreens/',),'.dds',novo_tela)}
def ver(k,d): return rgba_tga(d) if k.lower().endswith('.tga') else rgba_dds(d)
def faz(a):
    m,k=a; p=os.path.join(L.MOD,k); d=open(p,'rb').read(); n=MODO[m][2](k,d)
    if n is None or len(n)>=len(d): return 0,0
    if ver(k,d)!=ver(k,n): return 'DIFERENTE '+k,0
    open(p,'wb').write(n); return len(d)-len(n),1
def conf(a):
    rev,k=a; r='mod/'+os.path.basename(L.MOD)+'/'+k; v=subprocess.run(['git','show',rev+':'+r],capture_output=True,cwd=L.REPO); assert v.returncode==0,k
    n=open(os.path.join(L.MOD,k),'rb').read(); return k,ver(k,v.stdout)==ver(k,n),len(v.stdout)-len(n)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='confere':
        pre='mod/'+os.path.basename(L.MOD)+'/'; F=[x[len(pre):] for x in subprocess.run(['git','-c','core.quotepath=off','diff','--name-only','-z',sys.argv[2],'--','mod'],capture_output=True,cwd=L.REPO).stdout.decode().split('\0') if x]
        with ProcessPoolExecutor(4) as ex: R=list(ex.map(conf,[(sys.argv[2],k) for k in F],chunksize=8))
        print('mudaram',len(R),'identicas ponto a ponto',sum(x[1] for x in R),'diferentes',[x[0] for x in R if not x[1]][:9],'MB',round(sum(x[2] for x in R)/1e6,2)); print('fora do combinado',[k for k in F if k.startswith(('gfx/characters','map/','music/')) or not k.startswith('gfx/')])
    else:
        ps,e,_=MODO[m]; F=[os.path.relpath(os.path.join(r,f),L.MOD).replace('\\','/') for r,_,fs in os.walk(os.path.join(L.MOD,'gfx')) for f in fs if f.lower().endswith(e)]; F=[k for k in F if k.startswith(ps)]
        with ProcessPoolExecutor(4) as ex: R=list(ex.map(faz,[(m,k) for k in F],chunksize=8))
        print(m,'olhadas',len(F),'mudaram',sum(x[1] for x in R),'MB',round(sum(x[0] for x in R if not isinstance(x[0],str))/1e6,2),'recusadas',[x[0] for x in R if isinstance(x[0],str)])

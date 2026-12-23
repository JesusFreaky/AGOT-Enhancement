"""Ganhos possiveis: copias identicas, DXT5/DXT3 opacos (viram DXT1 sem perda), musica, medidas das imagens."""
import os,struct,collections,hashlib,re
import ck2lib as L
B=1e6; F=[]
for r,_,fs in os.walk(L.MOD):
    for f in fs:
        p=os.path.join(r,f); F.append((os.path.relpath(p,L.MOD).replace('\\','/'),p))
D=collections.defaultdict(list); da={}
for k,p in F:
    d=open(p,'rb').read(); da[k]=(len(d)); D[hashlib.md5(d).digest()].append(k)
    if k.endswith('.ogg'):
        i=d.find(b'\x01vorbis'); ch=d[i+11]; sr,mx,nom=struct.unpack('<Iii',d[i+12:i+24]); j=d.rfind(b'OggS'); g=struct.unpack('<q',d[j+6:j+14])[0]; du=g/sr
        da[k]=(len(d),round(du),round(len(d)*8/du/1000),ch,sr)
c=collections.Counter(); n=collections.Counter()
for v in D.values():
    if len(v)>1:
        sz=da[v[0]][0] if isinstance(da[v[0]],tuple) else da[v[0]]
        for k in v[1:]: q='/'.join(k.split('/')[:2]); c[q]+=sz; n[q]+=1
print('copias identicas MB',{k:(round(v/B,1),n[k]) for k,v in c.most_common(12)},round(sum(c.values())/B,1))
ig={k for v in D.values() for k in v[1:]}
O=collections.Counter(); on=collections.Counter(); Q=collections.Counter(); med=collections.defaultdict(collections.Counter)
for k,p in F:
    if not k.lower().endswith('.dds'): continue
    d=open(p,'rb').read(); fc=d[84:88]; h,w=struct.unpack('<II',d[12:20]); q='/'.join(k.split('/')[:2])
    if 'event_pictures' in k or 'loadingscreens' in k: med[q][(w,h,fc.strip(b'\0').decode())]+=1
    if fc in(b'DXT5',b'DXT3'):
        b=d[128:]; op=True
        if fc==b'DXT5':
            for i in range(0,len(b)-15,16):
                a0,a1=b[i],b[i+1]
                if a0==255 and a1==255: continue
                bits=int.from_bytes(b[i+2:i+8],'little')
                # valor 255 so por a0 (idx0), a1(idx1) ou idx7 quando a0<=a1
                ok=True
                for z in range(16):
                    x=(bits>>(3*z))&7
                    v=a0 if x==0 else a1 if x==1 else (255 if x==7 and a0<=a1 else (0 if x==6 and a0<=a1 else (((8-x)*a0+(x-1)*a1)//7 if a0>a1 else ((6-x)*a0+(x-1)*a1)//5)))
                    if v<250: ok=False; break
                if not ok: op=False; break
        else:
            op=all(b[i:i+8]==b'\xff'*8 for i in range(0,len(b)-15,16))
        Q[q]+=len(d)
        if op: O[q]+=len(b)//2; on[q]+=1
print('DXT5/3 opacos: economia MB',{k:(round(v/B,1),on[k]) for k,v in O.most_common()})
print('medidas',{k:v.most_common(8) for k,v in med.items()})
m=[v for k,v in da.items() if isinstance(v,tuple)]; print('musica: min',round(sum(x[1] for x in m)/60),'kbps',sorted(x[2] for x in m),'canais',{x[3] for x in m},{x[4] for x in m}); 
for al in(192,160,128,112,96): print(al,'kbps ->',round(sum(min(x[0],x[1]*al*125) for x in m)/B,1),'MB')
# medidas das folhas de escudo
for k,p in F:
    if 'coats_of_arms' in k and k.endswith('.tga'):
        d=open(p,'rb').read(18); w,h=struct.unpack('<HH',d[12:16]); print(k.split('/')[-1],d[2],w,h,d[16],round(da[k]/B,1),end=' | ')
print(); fl=collections.Counter()
for k,p in F:
    if k.startswith('gfx/flags') and k.endswith('.tga'):
        d=open(p,'rb').read(18); fl[(d[2],*struct.unpack('<HH',d[12:16]),d[16])]+=1
print('bandeiras',fl.most_common(8))

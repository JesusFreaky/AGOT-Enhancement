"""cru32 opaco -> cru24 sem perda; quanto pesam as miniaturas (mips) descontando copias; formatos usados no jogo base."""
import os,struct,collections,hashlib
import ck2lib as L
B=1e6; g=collections.Counter(); n=collections.Counter(); vis=set(); mm=collections.Counter(); cp=collections.Counter()
def dds(r0,todos):
    for r,_,fs in os.walk(r0):
        for f in fs:
            if f.lower().endswith('.dds'):
                p=os.path.join(r,f)
                with open(p,'rb') as h: d=h.read() if todos else h.read(128)
                if len(d)>=128: yield os.path.relpath(p,r0).replace('\\','/'),d
for k,d in dds(L.MOD,True):
    q='/'.join(k.split('/')[:2]); h,w=struct.unpack('<II',d[12:20]); mip=struct.unpack('<I',d[28:32])[0]; fc=d[84:88]
    if not fc.strip(b'\0') and struct.unpack('<I',d[88:92])[0]==32 and set(d[131::4])<= {255}: g[q]+=len(d)//4; n[q]+=1
    m=hashlib.md5(d).digest(); novo=m not in vis; vis.add(m)
    if not novo: cp[q]+=len(d)
    if fc[:3]==b'DXT' and mip>1 and novo: mm[q]+=max(0,len(d)-128-((w+3)//4)*((h+3)//4)*(8 if fc==b'DXT1' else 16))
print('cru32 opaco->cru24 MB',{k:(round(v/B,1),n[k]) for k,v in g.items()},round(sum(g.values())/B,1))
print('mips sem contar copias',{k:round(v/B,1) for k,v in mm.items()}); print('copias dds',{k:round(v/B,1) for k,v in cp.items()})
base=os.path.join(L.OFICINA,'Ck2 - Arquivos Originais'); c=collections.Counter()
for k,d in dds(os.path.join(base,'gfx'),False):
    if 'loadingscreens' in k or 'characters' in k or 'event_pictures' in k: c[(k.split('/')[0],d[84:88].strip(b'\0').decode('latin-1') or 'cru%d'%struct.unpack('<I',d[88:92])[0],'mips' if struct.unpack('<I',d[28:32])[0]>1 else 'sem')]+=1
print('base dds',c.most_common(14)); t=collections.Counter()
for r,_,fs in os.walk(os.path.join(base,'gfx')):
    for f in fs:
        if f.lower().endswith('.tga'):
            with open(os.path.join(r,f),'rb') as h: d=h.read(18)
            t[(d[2],d[16])]+=1
print('base tga tipo,bits',t.most_common(8))

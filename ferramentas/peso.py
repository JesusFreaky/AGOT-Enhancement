"""De onde vem o peso: por pasta e formato, musica, copias do jogo base, imagens."""
import os,re,struct,collections,hashlib,zlib
import ck2lib as L
B=1e6; F=[]
for r,_,fs in os.walk(L.MOD):
    for f in fs:
        p=os.path.join(r,f); F.append((os.path.relpath(p,L.MOD).replace('\\','/'),os.path.getsize(p)))
tot=sum(s for _,s in F); print('total MB',round(tot/B,1),len(F))
pf=collections.Counter(); n=collections.Counter()
for p,s in F:
    a=p.split('/'); k='/'.join(a[:2]) if a[0] in('gfx','map') and len(a)>2 else a[0]; e=os.path.splitext(p)[1].lower(); pf[(k,e)]+=s; n[(k,e)]+=1
for k,v in pf.most_common(45): print(round(v/B,1),n[k],*k)
print('--- maiores'); 
for p,s in sorted(F,key=lambda x:-x[1])[:28]: print(round(s/B,1),p)
# musica: taxa
BR=[0,32,40,48,56,64,80,96,112,128,160,192,224,256,320]
ta=collections.Counter(); 
for p,s in F:
    if p.lower().endswith('.mp3'):
        d=open(os.path.join(L.MOD,p),'rb').read(400000); i=0
        if d[:3]==b'ID3': i=10+((d[6]&127)<<21|(d[7]&127)<<14|(d[8]&127)<<7|d[9]&127)
        br=[]
        if i>len(d)-4: d=open(os.path.join(L.MOD,p),'rb').read()
        while i<len(d)-4 and len(br)<400:
            if d[i]==255 and d[i+1]&0xE0==0xE0:
                ver=(d[i+1]>>3)&3; b=d[i+2]>>4; sr=(d[i+2]>>2)&3
                if ver==3 and 0<b<15 and sr<3:
                    k=BR[b]; br.append(k); i+=int(144000*k/[44100,48000,32000][sr])+((d[i+2]>>1)&1); continue
            i+=1
        m=sum(br)/len(br) if br else 0; ta[int(round(m/16)*16)]+=s
print('--- mp3 por taxa media (kbps): MB',{k:round(v/B,1) for k,v in sorted(ta.items())})
print('--- ogg/wav',[ (p,round(s/B,2)) for p,s in F if p.lower().endswith(('.ogg','.wav'))][:6])
# copias do jogo base
base=os.path.join(L.OFICINA,'Ck2 - Arquivos Originais'); ig=[];
for p,s in F:
    q=os.path.join(base,p)
    if os.path.isfile(q) and os.path.getsize(q)==s and open(q,'rb').read()==open(os.path.join(L.MOD,p),'rb').read(): ig.append((p,s))
desc=''.join(open(os.path.join(L.OFICINA,'Repositorio AGOT Enhancement','mod',f),encoding='latin-1').read() for f in os.listdir(os.path.dirname(L.MOD)) if f.endswith('.mod')); rp=re.findall(r'replace_path\s*=\s*"([^"]+)"',desc)
print('--- identicos ao jogo base',len(ig),round(sum(s for _,s in ig)/B,2),'MB; pastas base disponiveis',os.listdir(base)); print(' replace_path',rp)
c=collections.Counter(); c2=collections.Counter()
for p,s in ig: c[(p.split('/')[0],'substituida' if any(p.rsplit('/',1)[0]==x for x in rp) else 'livre')]+=s; c2[(p.split('/')[0],'substituida' if any(p.rsplit('/',1)[0]==x for x in rp) else 'livre')]+=1
for k,v in c.most_common(): print('  ',k,round(v/B,2),c2[k])
# dds sem compressao que ficaram, tga
cat=collections.Counter(); cn=collections.Counter(); g=[]
for p,s in F:
    if p.lower().endswith('.dds'):
        h=open(os.path.join(L.MOD,p),'rb').read(128); hh,ww=struct.unpack('<II',h[12:20]); fc=h[84:88]; mip=struct.unpack('<I',h[28:32])[0]
        k=fc.decode('latin-1') if fc.strip(b'\0') else 'cru%d'%struct.unpack('<I',h[88:92])[0]
        cat[k]+=s; cn[k]+=1
        if k.startswith('cru') and s>1.2e6: g.append((round(s/B,1),ww,hh,mip,k,p))
print('--- dds',{k:(cn[k],round(v/B,1)) for k,v in cat.items()})
for x in sorted(g,reverse=True)[:45]: print('  ',*x)
print(' crus >1,2MB:',len(g),round(sum(x[0] for x in g),1))

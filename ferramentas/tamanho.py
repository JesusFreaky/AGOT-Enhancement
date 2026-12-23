"""Mede o mod e acha arquivos de imagem, som e modelo sem uso. So le; grava auditoria/tamanho/."""
import os,re,sys,json,hashlib,zipfile,collections,glob,time
import ck2lib as L
O=os.path.join(L.OFICINA,'Ck2 - Arquivos Originais'); G=r'C:\Jogos\Steam\steamapps\common\Crusader Kings II'; S=os.path.join(L.REPO,'auditoria','tamanho'); os.makedirs(S,exist_ok=True)
TX=('.txt','.gfx','.gui','.csv','.lua','.asset','.sfx','.fxh','.fx','.info','.map','.settings')
def anda(R):
    for d,_,fs in os.walk(R):
        for f in fs: yield os.path.relpath(os.path.join(d,f),R).replace('\\','/')
def main():
    t0=time.time(); M=list(anda(L.MOD)); B={x.lower():x for x in anda(O)}; tok=set(); blob=[]
    for R,l in((L.MOD,M),(O,B.values())):
        for r in l:
            e=os.path.splitext(r)[1].lower()
            if e in TX or e in('.xac','.mesh','.xsm'):
                s=open(os.path.join(R,r),'rb').read().decode('latin-1').lower(); tok.update(re.findall(r'\w+',s))
                if e in('.gfx','.gui','.asset','.sfx','.lua') or r.startswith(('interface/','music/')) or e in('.xac','.mesh'): blob.append(s)
    dlc={}
    for z in glob.glob(G+r'\dlc\*.zip'):
        for n in zipfile.ZipFile(z).namelist(): dlc.setdefault(n.lower(),z)
        with zipfile.ZipFile(z) as q:
            for n in q.namelist():
                if n.lower().endswith(TX): s=q.read(n).decode('latin-1').lower(); tok.update(re.findall(r'\w+',s)); blob.append(s)
    exe=open(G+r'\CK2game.exe','rb').read().decode('latin-1').lower(); blob='\n'.join(blob); print('lido',round(time.time()-t0),len(tok))
    mds=lambda p:hashlib.md5(open(p,'rb').read()).hexdigest()
    sem=[]; igual=[]; dup=collections.defaultdict(list); tam={r:os.path.getsize(os.path.join(L.MOD,r)) for r in M}
    porT=collections.defaultdict(list)
    for r in M: porT[tam[r]].append(r)
    for t,l in porT.items():
        if len(l)>1:
            for r in l: dup[mds(os.path.join(L.MOD,r))].append(r)
    dup=[l for l in dup.values() if len(l)>1]
    for r in M:
        k=r.lower(); b=B.get(k)
        if b and os.path.getsize(os.path.join(O,b))==tam[r] and mds(os.path.join(O,b))==mds(os.path.join(L.MOD,r)): igual.append((r,k in dlc))
        if not k.startswith(('gfx/','music/','sound/')) or k.endswith(TX): continue
        st=os.path.splitext(os.path.basename(k))[0]
        if k in B or k in dlc: continue
        usa=(st in tok) if re.fullmatch(r'\w+',st) else st in blob
        if not usa and os.path.basename(k) in blob: usa=True
        base=re.sub(r'[_ ]?\d+$','',st)
        if not usa: sem.append((r,tam[r],'motor' if st in exe or (base!=st and base in exe and len(base)>3) else ''))
    json.dump(dict(sem_uso=sem,igual_ao_jogo=igual,repetidos=dup,tamanho=tam),open(os.path.join(S,'medida.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('sem uso',len(sem),sum(x[1] for x in sem)/1e6); c=collections.Counter(); n=collections.Counter()
    for r,t,m in sem: k=os.path.dirname(r)+' '+m; c[k]+=t; n[k]+=1
    for k,v in c.most_common(40): print('  %.2f %d %s'%(v/1e6,n[k],k),[x[0].split('/')[-1] for x in sem if os.path.dirname(x[0])+' '+x[2]==k][:7])
    print('iguais ao jogo, mesmo caminho',len(igual),sum(tam[r] for r,_ in igual)/1e6,'tambem em DLC',sum(d for _,d in igual)); c=collections.Counter()
    for r,_ in igual: c['/'.join(r.split('/')[:2])]+=tam[r]
    print([(k,round(v/1e6,2)) for k,v in c.most_common(15)])
    print('repetidos dentro do mod',len(dup),sum(tam[l[0]]*(len(l)-1) for l in dup)/1e6); 
    for l in sorted(dup,key=lambda l:-tam[l[0]]*(len(l)-1))[:15]: print('  %.2f'%(tam[l[0]]*(len(l)-1)/1e6),len(l),l[:4])
    print(round(time.time()-t0))
if __name__=='__main__': main()

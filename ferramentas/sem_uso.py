"""Lista final do que pode sair. Bandeiras: regra propria (titulo definido, history, mercenarios, roteiro). Uso: sem_uso.py [--apaga]"""
import os,re,sys,json,collections
import ck2lib as L
S=os.path.join(L.REPO,'auditoria','tamanho'); d=json.load(open(os.path.join(S,'medida.json'),encoding='utf-8')); tam=d['tamanho']
tok=set(); hist=set()
for r in tam:
    k=r.lower()
    if k.startswith('history/titles/'): hist.add(os.path.basename(k)[:-4])
    if k.endswith(('.txt','.gfx','.gui','.lua')) and not k.startswith('localisation/') and os.path.exists(os.path.join(L.MOD,r)):
        tok.update(re.findall(r'\w+',re.sub(r'#[^\n]*','',open(os.path.join(L.MOD,r),encoding='latin-1').read().lower())))
sai=[]; fica=[]
for r in tam:
    k=r.lower()
    if not k.startswith('gfx/flags/'): continue
    st=os.path.splitext(os.path.basename(k))[0]; pre,_,resto=st.partition('_')
    if st in tok or st in hist: continue
    if pre in 'ekdcb' and len(pre)==1 and resto in tok or '/' in k[10:] or not re.fullmatch(r'[ekdcb]_\w+',st): fica.append(r)
    else: sai.append(r)
outros=[x[0] for x in d['sem_uso'] if not x[0].lower().startswith('gfx/flags/') and not x[2] and not re.search(r'government_icon_|hints_|frontend_title',x[0])]  # nomes que o motor pode montar: ficam
print('bandeiras saem',len(sai),sum(tam[r] for r in sai)/1e6,[os.path.basename(x)[:-4] for x in sai]); print('bandeiras na duvida, ficam',len(fica),[os.path.basename(x)[:-4] for x in fica][:60]); print('outros',len(outros),sum(tam[r] for r in outros)/1e6)
if '--apaga' in sys.argv:
    for r in sai+outros: os.remove(os.path.join(L.MOD,r))
    open(os.path.join(S,'retirados.csv'),'w',encoding='utf-8-sig',newline='').write('arquivo;bytes\r\n'+''.join('%s;%d\r\n'%(r,tam[r]) for r in sorted(sai+outros)))

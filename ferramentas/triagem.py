"""Triagem do resultado do Validator: origem (jogo, herdado, AGOT) e gravidade, sem repetir a auditoria."""
import re, csv, collections, os, sys
import ck2lib as L
A=os.path.join(L.REPO,'auditoria'); BASE=os.path.join(L.OFICINA,'Ferramentas','Resultados Validator','2026-12-19 jogo base.txt')
LOC=re.compile(r'(<mod>\\)?([\w][^\[\]()\n:<>"]*?\.(?:txt|csv|gfx|gui|map|lua|bmp))(?: \[([^\]\n]*)\])?(?: \(Line (\d+)|\s*\((\d+), \d+\))?')
def ler(p):
    t=open(p,encoding='utf-8-sig',errors='replace').read().replace('\r','')
    return [x.strip() for x in re.split(r'\n\s*\n',t) if x.strip()][1:]
def parte(b):
    m=LOC.search(re.sub(r'(?m)^At ','',b)); ls=b.split('\n'); msg=' '.join(ls[1:]) if b.startswith('At ') and len(ls)>1 else b
    return dict(mod='<mod>' in b.split('\n')[0] or (not b.startswith('At ') and '<mod>' in b),arq=m[2].replace('\\','/') if m else '',lin=int(m[4] or m[5] or 0) if m else 0,ctx=m[3] or '' if m else '',msg=re.sub(r'\s+',' ',msg)[:400])
def chave(x): return (x['arq'].lower(),re.sub(r' \* called from.*','',re.sub(r'\(Line \d+, column \d+\)|\(\d+, \d+\)|<mod>\\','',x['msg']))[:200])
def main():
    a=[parte(b) for b in ler(os.path.join(A,'validator','agot.txt'))]; j=[parte(b) for b in ler(BASE)]
    cj=collections.Counter(map(chave,j)); cm=collections.Counter(re.sub(r'\d+','',x['msg'])[:200] for x in j); sub=L.substituidas()
    ja=set()
    for f in('erros.csv','avisos.csv'):
        for r in csv.reader(open(os.path.join(A,f),encoding='utf-8-sig'),delimiter=';'):
            for i,c in enumerate(r):
                if re.search(r'\.(txt|gfx|gui|csv)$',c) and i+1<len(r) and r[i+1].isdigit(): ja.add((c.lower(),int(r[i+1])))
    for x in a:
        k=chave(x)
        x['orig']=('jogo original' if cj[k] else 'arquivo do jogo, quebra so com o AGOT') if not x['mod'] and x['arq'] else ('herdado do jogo' if cj[k] else 'AGOT')
        x['rep']=os.path.dirname(x['arq']).lower() in sub and not x['mod']; x['ja']=(x['arq'].lower(),x['lin']) in ja
    return a
if __name__=='__main__':
    a=main(); print(collections.Counter(x['orig'] for x in a)); print('em pasta substituida',sum(x['rep'] for x in a)); print('ja na auditoria',collections.Counter(x['orig'] for x in a if x['ja']))
    nor=lambda m: re.sub(r'"[^"]*"|\b[\w.]*[\d_][\w.]*\b|\d+','X',m)[:80]
    for o in('AGOT','arquivo do jogo, quebra so com o AGOT'):
        print('#####',o); g=collections.defaultdict(list)
        for x in a:
            if x['orig']==o and not x['ja']: g[nor(x['msg'])].append(x)
        for k,v in sorted(g.items(),key=lambda z:-len(z[1]))[:75]: print(len(v),'|',k,'|',' || '.join('%s:%s %s'%(y['arq'].split('/')[-1],y['lin'],re.findall(r'"([^"]{1,40})"',y['msg'])[:1]) for y in v[::max(1,len(v)//2)][:3]))

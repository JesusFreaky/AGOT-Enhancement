"""Blocos que ficaram vazios, sorteios sem saida, eventos sem opcao e else solto, comparando uma versao do git com a atual."""
import subprocess, sys, os, collections
import edita as X, ck2lib as L
def acha(t):
    r=collections.Counter()
    for n in X.arv(t).anda():
        if not n.b(): continue
        k=n.k or ''
        ks=[x.k for x in n.v]
        if not n.v and k in('OR','AND','NOT','NOR','limit','trigger','immediate','if','else','else_if','random_list','modifier','hidden_tooltip','custom_tooltip','new_character','potential','allow','option'): r['vazio '+k,n.l]+=1
        if k in('if','else_if') and ks==['limit']: r['if so com limit',n.l]+=1
        if k=='random_list' and len(n.v)==0: r['sorteio vazio',n.l]+=1
        if k.endswith('_event') and n.p.k is None and 'option' not in ks and 'hide_window' not in ks: r['evento sem opcao',n.l]+=1
        for i,x in enumerate(n.v):
            if x.k in('else','else_if') and (i==0 or n.v[i-1].k not in('if','else_if')): r['else solto',x.l]+=1
    return r
def main(ref):
    fs=subprocess.run(['git','-c','core.quotepath=false','diff','--name-only','--diff-filter=M',ref,'--','mod'],cwd=L.REPO,capture_output=True,text=True,encoding='utf-8').stdout.split('\n')
    for f in fs:
        if not f.endswith('.txt'): continue
        a=subprocess.run(['git','show',ref+':'+f],cwd=L.REPO,capture_output=True).stdout.decode('latin-1'); b=X.le(os.path.join(L.REPO,f))
        ca=collections.Counter(k[0] for k in acha(a)); rb=acha(b); cb=collections.Counter(k[0] for k in rb)
        for k in cb:
            if cb[k]>ca[k]: print(f.split('/')[-1],k,ca[k],'->',cb[k],[l for kk,l in rb if kk==k][-6:])
        if (a.count('\r\n')==a.count('\n'))!=(b.count('\r\n')==b.count('\n')): print('FIM DE LINHA',f,a.count('\r\n'),a.count('\n'),b.count('\r\n'),b.count('\n'))
main(sys.argv[1])

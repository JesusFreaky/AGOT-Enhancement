"""Custo dos tres eventos do item 2 antes e depois, com os atributos de um save lido (pickle de save.py).
Uso: ordem_testes.py <pickle> <ref antiga>. O que o save nao mostra conta como 'passa' (pior caso). Para no primeiro teste que falha."""
import sys,pickle,subprocess,os
import ck2lib as L, alcance as A
from itens1a5 import TRI,M,R
g=lambda n,k:next((v for a,v in n if a==k),None)
def main():
    r=pickle.load(open(sys.argv[1],'rb')); C=dict(g(r,'character')); ano=int(g(r,'date').split('.')[0]); m,_=A.carrega()
    P=[x for x in C.values() if not g(x,'d_d') and ano-int(g(x,'b_d').split('.')[0])>=16]
    for soma in(0,4):
        def f(x,c,d=0):
            """(valor, custo); None = nao se sabe"""
            k=x.k; v=x.v
            if k in('AND','hidden_tooltip','custom_tooltip','hidden_trigger','NAND'):
                t,b=todos(x,c,d); return (None if t is None else not t if k=='NAND' else t),b
            if k in('OR','NOT','NOR'):
                s=False; b=0
                for y in x.v:
                    if y.k=='text': continue
                    q,w=f(y,c,d); b+=w
                    if q: s=True; break
                    if q is None: s=None
                return (s if k=='OR' else None if s is None else not s),b
            if k in m.st and not x.b(): q,w=todos(m.sc[k][1],c,d+1); return q,w+1
            if k=='liege' and any(z.k=='any_claim' for z,_ in x.anda()): return (None if g(c,'claim') else False),(12 if g(c,'claim') else 4)
            if x.b(): return None,1+sum(f(y,None,d)[1] for y in x.v)*(6 if k.startswith('any_') else 1)
            if c is None: return None,1
            if k in('diplomacy','martial','stewardship','intrigue','learning'): return at(c)[k]>=int(v),1
            if k=='trait' and v in('master_warrior','dragon_rider'): return False,1   # raros
            if k=='is_ruler': return (g(c,'dmn') is not None)==(v=='yes'),1
            if k=='is_married': return (g(c,'spouse') is not None)==(v=='yes'),1
            if k=='is_female': return (g(c,'fem')=='yes')==(v=='yes'),1
            if k=='age': return ano-int(g(c,'b_d').split('.')[0])>=int(v),1
            if k=='has_character_flag': return any(a==v for a,_ in (g(c,'flags') or [])),1
            return None,1
        def todos(n,c,d=0):
            s=True; b=0
            for y in n.v:
                if y.k=='text': continue
                q,w=f(y,c,d); b+=w
                if q is False: return False,b
                if q is None: s=None
            return s,b
        def at(c): a=[int(z) for _,z in g(c,'att')]; return dict(zip(('diplomacy','martial','stewardship','intrigue','learning'),(z+soma for z in a)))
        for arq,i in TRI:
            o=[]
            for t in (subprocess.run(['git','show',sys.argv[2]+':mod/AGOT Enhancement/events/'+arq],cwd=R,capture_output=True).stdout.decode('cp1252','replace').replace('\r\n','\n'),L.ler(M+'events/'+arq)):
                e=next(n for n in L.analisa(t)[0].v if n.b() and n.g('id') and n.g('id').v==i); Q=[c for c in P if not(i=='nightswatch.1' and g(c,'fem')=='yes')]; z=[todos(e.g('trigger'),c) for c in Q]; o.append((sum(b for _,b in z)/len(Q),sum(q is not False for q,_ in z)))
            print('atributos do save +%d'%soma,i,'testes por pessoa %.1f -> %.1f'%(o[0][0],o[1][0]),'(%+.0f%%)'%(100*o[1][0]/o[0][0]-100),'podem passar',o[0][1],o[1][1],'de',len(Q))
if __name__=='__main__': main()

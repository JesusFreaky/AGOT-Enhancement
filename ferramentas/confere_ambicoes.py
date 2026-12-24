"""Procura condicao de ambicao, plano ou faccao que fica vazia no jogo.
O CK2 joga fora a condicao que nao conhece. Se ela era a unica do bloco, o jogo divide
o progresso por zero e fecha (queda de 24/12/2026, teste-24, ambicao Learn to Command).
Uso: python ferramentas/confere_ambicoes.py ["mod/AGOT Enhancement"]"""
import glob, os, re, sys
MOD = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', 'mod', 'AGOT Enhancement')
# nomes que o jogo recusou como condicao no error.log ("Unknown trigger-type")
RECUSADAS = {'leadership_traits', 'is_single_player_observer_mode'}
# custom_tooltip so com texto fica de fora: o jogo base e o AGOT usam assim nos planos
CAIXAS = {'and', 'or', 'not', 'nor', 'nand', 'hidden_tooltip'}

def ler(p):
    t = re.sub(r'#[^\n]*', '', open(p, encoding='cp1252').read())
    t = re.findall(r'"[^"]*"|[{}]|<=|>=|==|=|<|>|[^\s{}=<>]+', t)
    def bloco(i):
        L = []
        while i < len(t) and t[i] != '}':
            if i + 1 < len(t) and t[i + 1] in ('=', '==', '<', '>', '<=', '>='):
                if t[i + 2] == '{':
                    v, j = bloco(i + 3); L.append((t[i], v)); i = j + 1
                else:
                    L.append((t[i], t[i + 2])); i += 3
            else:
                i += 1
        return L, i
    return bloco(0)[0]

arq = lambda s: sorted(glob.glob(os.path.join(MOD, 'common', s, '*.txt')))
GAT = {k: v for p in arq('scripted_triggers') for k, v in ler(p)}
erros = []

def olha(v, onde, visto):
    """devolve True se sobra alguma condicao neste bloco"""
    vivos = 0
    for k, x in v:
        if k == 'text':
            continue
        if k in RECUSADAS or ((k.endswith('_trigger') and k not in GAT) and not isinstance(x, list)):
            erros.append('%s: condicao que o jogo nao conhece: %s' % (onde, k)); continue
        if isinstance(x, list):
            if not olha(x, onde + ' > ' + k, visto) and k.lower() in CAIXAS:
                erros.append('%s: bloco vazio: %s' % (onde, k))
        elif k in GAT and k not in visto:
            olha(GAT[k], onde + ' > ' + k, visto | {k})
        vivos += 1
    return vivos > 0

n = 0
for p in arq('objectives'):
    for nome, v in ler(p):
        for k, x in v if isinstance(v, list) else []:
            if k in ('success', 'abort', 'potential') and isinstance(x, list):
                n += 1; olha(x, '%s %s %s' % (os.path.basename(p), nome, k), frozenset())
for e in erros: print('ERRO', e)
print('%d blocos conferidos, %d erros' % (n, len(erros)))
sys.exit(bool(erros))

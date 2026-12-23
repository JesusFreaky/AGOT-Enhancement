"""Gera BASELINE_MANIFEST.json (tamanho e SHA-256) e compara a copia com a origem, byte a byte.
Uso: python manifesto.py <origem> <copia> <saida.json>   gera e confere
     python manifesto.py --conferir <copia> <manifesto>  so confere a arvore com o manifesto"""
import hashlib, json, os, sys
from concurrent.futures import ThreadPoolExecutor as T
def lista(r):
    return sorted(os.path.relpath(os.path.join(d, f), r).replace(os.sep, '/') for d, _, fs in os.walk(r) for f in fs)
def vazias(r):
    return sorted(os.path.relpath(d, r).replace(os.sep, '/') for d, s, f in os.walk(r) if not s and not f)
def h(p):
    with open(p, 'rb') as f: b = f.read()
    return len(b), hashlib.sha256(b).hexdigest()
def tudo(r):
    fs = lista(r)
    with T(16) as t: return dict(zip(fs, t.map(lambda f: h(os.path.join(r, f)), fs)))
def compara(a, b):
    so_a, so_b = sorted(a.keys()-b.keys()), sorted(b.keys()-a.keys())
    dif = sorted(k for k in a.keys() & b.keys() if a[k] != b[k])
    print('arquivos', len(a), len(b), '| so na 1a', len(so_a), '| so na 2a', len(so_b), '| diferentes', len(dif))
    for n, l in (('so1', so_a), ('so2', so_b), ('dif', dif)):
        for x in l[:20]: print(n, x)
    return not (so_a or so_b or dif)
if __name__ == '__main__':
    if sys.argv[1] == '--conferir':
        m = json.load(open(sys.argv[3], encoding='utf-8'))
        ok = compara({x['caminho']: (x['tamanho'], x['sha256']) for x in m['arquivos']}, tudo(sys.argv[2]))
    else:
        a, b = tudo(sys.argv[1]), tudo(sys.argv[2]); ok = compara(a, b)
        json.dump({'mod': 'A Game of Thrones', 'versao': '2.2', 'raiz': 'mod/AGOT Enhancement', 'total_arquivos': len(b),
          'total_bytes': sum(v[0] for v in b.values()), 'pastas_vazias': vazias(sys.argv[2]),
          'arquivos': [{'caminho': k, 'tamanho': v[0], 'sha256': v[1]} for k, v in b.items()]},
          open(sys.argv[3], 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print('OK' if ok else 'DIFERENCAS'); sys.exit(not ok)

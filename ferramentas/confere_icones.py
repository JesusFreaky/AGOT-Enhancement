"""Confere os icones do que criamos: registro, arquivo, tamanho, quadros, e nada emprestado fora da lista combinada."""
import os, re, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import imagem
M = 'mod/AGOT Enhancement/'; O = '../Ck2 - Arquivos Originais/'; erros = []; S = {}; todos = {}
le = lambda p: re.sub(r'#.*', '', open(p, encoding='cp1252').read())
for p in glob.glob(M + 'interface/*.gfx'):
    for b in re.findall(r'spriteType\s*=\s*\{(.*?)\}', le(p), re.S):
        n = re.search(r'name\s*=\s*"([^"]+)"', b); f = re.search(r'texturefile\s*=\s*"([^"]+)"', b, re.I); q = re.search(r'noOfFrames\s*=\s*(\d+)', b, re.I)
        if n and f:
            todos.setdefault(n[1], []).append(os.path.basename(p))
            if os.path.basename(p).startswith('AE_'): S[n[1]] = (f[1].replace('\\\\', '/').replace('\\', '/'), int(q[1]) if q else 1)
TAM = [(r'GFX_(wc|ko|af)_', (28, 28), 1), (r'GFX_obj_ae_', (28, 28), 1), (r'GFX_trait_ae_', (24, 24), 1), (r'GFX_icon_small_', (100, 50), 2), (r'GFX_bloodline_ae_', (96, 93), 1),
       (r'GFX_society_main_', (531, 615), 1), (r'GFX_society_exp', (372, 615), 1), (r'GFX_event_window_', (569, 467), 1)]
emp = []
for n, (f, q) in S.items():
    if len(todos[n]) > 1: erros.append(('nome repetido', n, todos[n]))
    r = next((r for r in (M, O) if os.path.exists(r + f)), None)
    if not r: erros.append(('sem arquivo', n, f)); continue
    w, h, d = imagem.le(r + f)
    for e, t, k in TAM:
        if re.match(e, n):
            if (w, h) != t or q != k: erros.append(('tamanho ou quadros', n, w, h, q))
            if t[0] <= 100 and '/ae_' not in f and '_ae_' not in f and not re.search(r'decision_icon_(wc|ko|af)_', f): erros.append(('emprestado', n, f))
    if '_ae_' not in f and '/ae_' not in f and not re.search(r'decision_icon_(wc|ko|af)_', f): emp.append((n, f, r == M))
def usa(padrao, arqs): return {x for a in glob.glob(M + arqs) for x in re.findall(padrao, le(a), re.M)}
U = {'GFX_' + x for x in usa(r'^\s+((?:wc|ko|af)_\w+)\s*=\s*\{', 'decisions/*.txt')} | {'GFX_' + x for x in usa(r'^(obj_ae_\w+)\s*=\s*\{', 'common/objectives/*.txt')}
U |= {'GFX_trait_' + x for x in usa(r'^(ae_\w+)\s*=\s*\{', 'common/traits/*.txt')} | usa(r'picture\s*=\s*(\w+)', 'common/bloodlines/04_ae_bloodlines.txt')
for n in sorted(U - set(S)): erros.append(('sem registro', n))
for n in sorted(k for k in S if re.match(r'GFX_(wc|ko|af|obj_ae|trait_ae|bloodline_ae)_', k) and k not in U): erros.append(('registrado sem uso', n))
print(len(S), 'registros;', len(U), 'usos;', 'erros', len(erros)); [print(' ', *e) for e in erros]; print('arte do jogo mantida:'); [print(' ', *e) for e in emp]

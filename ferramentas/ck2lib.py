"""Leitor de scripts do CK2 e indice de arquivos (mod por cima do jogo, respeitando replace_path)."""
import os, re, pickle, tempfile, hashlib
from concurrent.futures import ProcessPoolExecutor
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OFICINA = os.path.dirname(REPO)
MOD = os.path.join(REPO, 'mod', 'AGOT Enhancement')
JOGO = os.path.join(OFICINA, 'Ck2 - Arquivos Originais')
INSTALADO = r'C:\Jogos\Steam\steamapps\common\Crusader Kings II'
TOK = re.compile(r'#[^\n]*|"[^"\n]*"|"[^"\n]*(?=\n|$)|[{}]|[<>=!]=|[=<>]|[^\s{}=<>#"]+|\n')
class N:
    """No: k chave (None se item solto), o operador, v texto ou lista de N, l linha, q entre aspas"""
    __slots__ = ('k', 'o', 'v', 'l', 'q')
    def __init__(s, k, o, v, l, q=False): s.k, s.o, s.v, s.l, s.q = k, o, v, l, q
    def __getstate__(s): return (s.k, s.o, s.v, s.l, s.q)
    def __setstate__(s, t): s.k, s.o, s.v, s.l, s.q = t
    def b(s): return isinstance(s.v, list)
    def g(s, k):
        for x in s.v if s.b() else ():
            if x.k == k: return x
    def todos(s, *ks): return [x for x in (s.v if s.b() else ()) if x.k in ks]
    def anda(s):
        """todos os descendentes, com a cadeia de pais"""
        p = [(x, (s,)) for x in reversed(s.v)] if s.b() else []
        while p:
            n, c = p.pop(); yield n, c
            if n.b(): p.extend((x, c+(n,)) for x in reversed(n.v))
OPS = {'=', '==', '<', '>', '<=', '>=', '!='}
def ler(p):
    with open(p, 'rb') as f: b = f.read()
    try: return (b[3:].decode('utf-8') if b[:3] == b'\xef\xbb\xbf' else b.decode('cp1252', 'replace')).replace('\r\n', '\n').replace('\r', '\n')
    except UnicodeDecodeError: return b.decode('cp1252', 'replace')
def analisa(texto):
    raiz = N(None, None, [], 0); pilha = [raiz]; errs = []; l = 1; pend = None; op = None
    for m in TOK.finditer(texto):
        t = m.group()
        if t == '\n': l += 1; continue
        if t[0] == '#': continue
        if t == '{':
            if pend and op: n = N(pend[0], op, [], pend[1])
            else:
                if pend: pilha[-1].v.append(N(None, None, *pend))
                n = N(None, None, [], l)
            pilha[-1].v.append(n); pilha.append(n); pend = op = None
        elif t == '}':
            if pend:
                if op: errs.append((pend[1], 'chave sem valor: %s' % pend[0]))
                pilha[-1].v.append(N(None, None, *pend))
            pend = op = None
            if len(pilha) == 1: errs.append((l, 'chave } sobrando'))
            else: pilha.pop()
        elif t in OPS:
            if not pend: errs.append((l, 'operador %s sem chave' % t))
            else:
                if op: errs.append((l, 'operador repetido'))
                op = t
        else:
            q = t[0] == '"'
            if q:
                if len(t) < 2 or t[-1] != '"': errs.append((l, 'aspas sem fechar'))
                t = t.strip('"')
            if pend and op: pilha[-1].v.append(N(pend[0], op, t, pend[1], q)); pend = op = None
            else:
                if pend: pilha[-1].v.append(N(None, None, *pend))
                pend = (t, l, q)
    if pend: pilha[-1].v.append(N(None, None, *pend))
    if len(pilha) > 1: errs.append((pilha[-1].l, 'faltam %d chave(s) } ate o fim do arquivo; bloco aberto: %s' % (len(pilha)-1, pilha[1].k)))
    return raiz, errs
def _um(a):
    return a[0], analisa(ler(a[1]))
def substituidas():
    return {n.v.replace('\\', '/').strip('/').lower() for n in analisa(ler(os.path.join(REPO, 'mod', 'AGOT Enhancement.mod')))[0].v if n.k == 'replace_path'}
def arquivos(raiz, pre=''):
    r = {}
    for d, _, fs in os.walk(os.path.join(raiz, pre)):
        for f in fs:
            p = os.path.join(d, f); r[os.path.relpath(p, raiz).replace(os.sep, '/')] = p
    return r
def efetivos():
    """{caminho em minusculas: (caminho, arquivo no disco, 'mod'|'jogo')}"""
    sub = substituidas(); r = {}
    for k, p in arquivos(JOGO).items():
        if os.path.dirname(k).lower() not in sub: r[k.lower()] = (k, p, 'jogo')
    for k, p in arquivos(MOD).items():
        if not k.startswith('Trad'): r[k.lower()] = (k, p, 'mod')
    return r
def carrega(mapa, nome):
    """analisa {rel: disco} em paralelo, com cache temporario"""
    s = hashlib.md5(repr(sorted((k, p, os.path.getmtime(p), os.path.getsize(p)) for k, p in mapa.items())).encode() + open(__file__, 'rb').read()).hexdigest()
    c = os.path.join(tempfile.gettempdir(), 'agot_%s_%s.pkl' % (nome, s))
    if os.path.exists(c): return pickle.load(open(c, 'rb'))
    with ProcessPoolExecutor(10) as e: r = dict(e.map(_um, mapa.items(), chunksize=20))
    pickle.dump(r, open(c, 'wb'), -1); return r
SCRIPT = ('common/', 'events/', 'decisions/', 'history/', 'interface/', 'map/', 'localisation/customizable')
def scripts(lado):
    """lado 'efetivo' (mod + jogo) ou 'jogo'"""
    ef = efetivos() if lado == 'efetivo' else {k.lower(): (k, p, 'jogo') for k, p in arquivos(JOGO).items()}
    m = {k: p for k, p, _ in ef.values() if k.lower().endswith(('.txt', '.gfx', '.gui')) and k.lower().startswith(SCRIPT)}
    return ef, carrega(m, lado)

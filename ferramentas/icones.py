"""Icones no molde do AGOT: decisoes, ambicoes, tracos de escudo e marcas do Ruler Designer.
  python -B ferramentas/icones.py folha | grava
Fundos vazios saem de icones do AGOT; as figuras (fontes/icones_figuras.txt) sao nossas."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import imagem
RAIZ = os.path.dirname(AQUI); G = os.path.join(RAIZ, 'mod', 'AGOT Enhancement', 'gfx')
PAL = dict(zip('W w v S s t u G g h R r q B b c d K k j E e f L l m P p Y y # x z Z'.split(),
  'e9e4d6 cbc3b0 988f7a dfe4e8 a4adb5 6b747e 444c54 ecca58 c2922b 7a5718 c23a2c 8f1f18 5a110d bd8b55 8a5a30 5a3a1e 331d0e dcb488 b0805a 7a5236 7fae5c 4d7d35 2b4a1e 86b0d8 4a76a8 274870 a487c4 6a4a8c ffd968 e88a24 0a0806 1c1712 4a4540 7d766c'.split()))
lum = lambda c: (c[0] * 3 + c[1] * 6 + c[2]) / 10
def abre(p):
    w, h, d = imagem.le(os.path.join(G, p + '.dds'))
    return w, {(x, y): tuple(d[(y * w + x) * 4:(y * w + x) * 4 + 4]) for y in range(h) for x in range(w)}

# molde -> (lado, icone base, pontos confiaveis, interior, centro)
MOLDE = {
 'tile': ('interface/decision_icon_crabspincer', lambda x, y: 2 <= x <= 25 and 4 <= y <= 23, lambda x, y: x <= 6 or x >= 23 or y <= 5 and not 11 <= x <= 16, (13.5, 13.5)),
 'disco': ('ambitions/obj_obtain_dragon_egg', lambda x, y: (x - 14) ** 2 + (y - 14) ** 2 <= 158, lambda x, y: x <= 5 or x >= 22 or y <= 3 or y >= 25, (14, 14)),
 'escudo': ('traits/kingsguard', lambda x, y: True, lambda x, y: True, (11.5, 10.5))}
COR = {
 'tile': {'verde': 'interface/decision_icon_crabspincer', 'azul': 'interface/decision_icon_ice', 'roxo': 'interface/decision_icon_dawn',
          'areia': ('d8c293', 'b99a5f', '7d6238'), 'oliva': ('c3bb62', 'a69c45', '6f672b'), 'ouro': ('c9a94e', '9a8038', '5f4c1e'),
          'cinza': ('b0b0b0', '7a7a7a', '3c3c3c'), 'preto': ('4a4a4a', '262626', '141414'), 'vermelho': ('b86f66', '86403a', '43201c')},
 'disco': {'verde': 'ambitions/obj_obtain_dragon_egg', 'azul': ('8fa9a9', '4f6b6b', '2b3b3c'), 'roxo': 'ambitions/obj_make_eight', 'marrom': 'ambitions/obj_become_independent',
           'oliva': 'ambitions/obj_win_the_war', 'cinza': 'ambitions/obj_obtain_valyrian_steel', 'vermelho': ('a87f78', '74554f', '3a2b28')},
 'escudo': {'azul': 'traits/squire', 'vermelho': 'traits/duelist', 'oliva': 'traits/maester'}}
CERTO = {'traits/squire': lambda c: c[2] > c[0] + 25, 'traits/duelist': lambda c: c[0] > 1.9 * c[1], 'traits/maester': lambda c: c[0] > c[2] * 1.35 and c[1] > c[2] * 1.2 and c[0] < 190}

def base(molde):
    p, dentro, ok, _ = MOLDE[molde]; w, d = abre(p); o = dict(d)
    if molde == 'escudo': return w, o
    # vao da figura original: preenchido pela media dos vizinhos, a partir da borda limpa, com graozinho leve
    v = [k for k in o if dentro(*k) and not ok(*k)]; f = {k: o[k][:3] for k in o if dentro(*k) and ok(*k)}
    m = tuple(sum(c[i] for c in f.values()) / len(f) for i in range(3))
    for k in v: f[k] = m
    for _ in range(400):
        for (x, y) in v:
            z = [f[q] for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q in f]
            f[x, y] = tuple(sum(c[i] for c in z) / len(z) for i in range(3))
    for (x, y) in v:
        r = (x * 7 + y * 13) % 5 - 2; o[x, y] = tuple(max(0, min(255, int(c) + r)) for c in f[x, y]) + (255,)
    # apaga o resto da haste que passa da moldura
    if molde == 'tile':
        for (x, y) in o:
            if y in (3, 24) and 1 <= x <= 26: o[x, y] = (15, 15, 15, 255)
            elif y < 3 or y > 24: o[x, y] = (0, 0, 0, 0)
    return w, o

def fundo(molde, cor):
    w, b = base(molde); c = COR[molde][cor]; _, dentro, ok, _ = MOLDE[molde]
    if c == MOLDE[molde][0]: return w, b
    if molde != 'escudo':
        if isinstance(c, tuple): v = [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for h in c]
        else:   # tres tons (claro, medio, escuro) do proprio icone do AGOT
            s = abre(c)[1]; P = sorted((s[k] for k in s if dentro(*k) and ok(*k) and s[k][3] == 255 and lum(s[k]) > 24), key=lum); n = len(P)
            v = [tuple(sorted(q[i] for q in P[int(n * a):int(n * a) + 9])[4] for i in range(3)) for a in (.93, .5, .04)]
        L = sorted(lum(q) for (x, y), q in b.items() if dentro(x, y)); lo, hi = L[len(L) // 50], L[-len(L) // 50]
        def f(q):
            t = max(0, min(1, (hi - lum(q)) / (hi - lo))) * 2; i = min(1, int(t)); t -= i
            return tuple(int(v[i][j] * (1 - t) + v[i + 1][j] * t) for j in range(3)) + (q[3],)
    else:
        p = 'traits/duelist'
        if c == p and not os.path.exists(os.path.join(G, p + '.dds')):
            w2, h, d = imagem.le(os.path.join(RAIZ, '..', 'Ck2 - Arquivos Originais', 'gfx', 'traits', 'duelist.dds'))
            s = {(x, y): tuple(d[(y * w + x) * 4:(y * w + x) * 4 + 4]) for y in range(h) for x in range(w)}
        else: s = abre(c)[1]
        ce = CERTO.get(c, lambda q: True)
        P = [k for k in b if dentro(*k) and ok(*k) and b[k][3] == 255 == s[k][3] and ce(s[k]) and lum(b[k]) > 24]
        A = sorted(lum(b[k]) for k in P); B = sorted((s[k] for k in P), key=lum)
        import bisect
        def f(q):
            if lum(q) <= 24: return q
            i = min(len(B) - 1, bisect.bisect(A, lum(q))); j = B[max(0, i - 4):i + 5]
            return tuple(sum(z[n] for z in j) // len(j) for n in range(3)) + (q[3],)
    return w, {k: (f(q) if dentro(*k) and q[3] else q) for k, q in b.items()}

def monta(molde, cor, linhas):
    w, o = fundo(molde, cor); cx, cy = MOLDE[molde][3]; dentro = MOLDE[molde][1]
    L = max(map(len, linhas)); x0 = round(cx - (L - 1) / 2); y0 = round(cy - (len(linhas) - 1) / 2)
    m = {(x0 + i, y0 + j): c for j, l in enumerate(linhas) for i, c in enumerate(l) if c != '.'}
    if molde == 'escudo':
        for (x, y) in list(m):
            for v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if v not in m: m[v] = '#'
    r = {}
    for (x, y), q in o.items():
        if (x, y) in m:
            c = PAL[m[x, y]]; r[x, y] = tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
        elif q[3] and dentro(x, y):
            f = 1.0 if molde != 'disco' else .74 + .26 * max(0, min(1, (((x - 14) ** 2 + (y - 14) ** 2) ** .5 - 7) / 4.5))
            sm = f
            for i in range(-3, 4):
                for j in range(-3, 4):
                    if (x + i, y + j) in m:
                        k = i * i + j * j; f = min(f, sm * {1: .38, 2: .5, 4: .66, 5: .74, 8: .86, 9: .9}.get(k, 1) if molde != 'escudo' else {1: .55, 2: .62, 4: .78, 5: .86}.get(k, 1))
            r[x, y] = tuple(int(v * f) for v in q[:3]) + (q[3],)
        else: r[x, y] = q
    return w, bytearray(b for y in range(w) for x in range(w) for b in r[x, y])

NUM = {'+': '..... ..... ..W.. ..W.. WWWWW ..w.. ..w..', '1': '.W. WW. .W. .W. .w. .w. www', '2': '.WW. W..W ...W ..W. .W.. w... wwww', '3': 'WWW. ...W ...W .WW. ...w ...w www.', '5': 'WWWW W... WWW. ...W ...w w..w .ww.', '0': '.WW. W..W W..W W..W w..w w..w .ww.'}
def figuras():
    f = {}; n = None
    for l in open(os.path.join(AQUI, 'fontes', 'icones_figuras.txt'), encoding='utf8').read().split('\n'):
        if l.startswith('@'): _, n, a, b = l.split(); f[n] = (a, b, [])
        elif n and l.strip() and set(l) <= set(PAL) | {'.'}: f[n][2].append(l)
        elif l.strip() and n: raise SystemExit('linha ruim em %s: %r' % (n, l))
    for a in (1, 2, 3, 5, 10, 20, 30):
        t = [NUM[c].split() for c in '+%d' % a]
        f['ae_rd_age_%d' % a] = ('escudo', 'oliva', ['.'.join(c[i] for c in t) if a < 10 else (t[0][i] + '.' + t[1][i] + '.' + t[2][i]) for i in range(7)])
    return f
FAMILIA = {
 'decisoes': (['crabspincer', 'dawn', 'faith_seven', 'go_on_quest', 'ice', 'iron_throne', 'crown', 'renounce_piracy'], 'interface/decision_icon_', lambda n: n[:3] in ('wc_', 'ko_', 'af_')),
 'ambicoes': (['obj_become_a_knight', 'obj_become_a_famous_tourney_knight', 'obj_become_independent', 'obj_win_the_war', 'obj_make_eight', 'obj_minor_title', 'obj_obtain_dragon_egg', 'obj_obtain_valyrian_steel', 'obj_befriend_liege', 'obj_become_kingsguard', 'obj_get_lifestyle', 'obj_expand_demesne'], 'ambitions/', lambda n: n[:4] == 'obj_'),
 'escudos': (['knight', 'squire', 'maester', 'greensight', 'kingsguard', 'nightswatch'], 'traits/', lambda n: n[:3] == 'ae_')}
def destino(n):
    return os.path.join(G, *(('interface', 'decision_icon_%s.dds' % n) if n[:3] in ('wc_', 'ko_', 'af_') else ('ambitions', n + '.dds') if n[:4] == 'obj_' else ('traits', n + '.dds')))

def folha(nome, grupos, z=4, col=8, fundo=(0x2b, 0x27, 0x22)):
    """grupos: listas de (w, h, dados); cada grupo comeca linha nova, com um traco entre eles"""
    cw = max(i[0] for g in grupos for i in g) * z + 14; ch = max(i[1] for g in grupos for i in g) * (z + 1) + 16
    nl = [(len(g) + col - 1) // col for g in grupos]; W = cw * col + 14; H = sum(nl) * ch + 14 * len(grupos)
    t = bytearray(bytes(fundo + (255,)) * (W * H)); Y = 8
    def poe(w, h, d, X, Y, z):
        for y in range(h * z):
            for x in range(w * z):
                k = ((y // z) * w + x // z) * 4; a = d[k + 3]; i = ((Y + y) * W + X + x) * 4
                t[i:i + 3] = bytes((d[k + j] * a + t[i + j] * (255 - a)) // 255 for j in range(3))
    for n, g in enumerate(grupos):
        for i, (w, h, d) in enumerate(g):
            X, y = 10 + i % col * cw, Y + i // col * ch
            poe(w, h, d, X, y, z); poe(w, h, d, X + w * z // 2 - w // 2, y + h * z + 4, 1)
        Y += nl[n] * ch
        if n < len(grupos) - 1:
            for x in range(8, W - 8): t[((Y + 2) * W + x) * 4:((Y + 2) * W + x) * 4 + 3] = b'\x8a\x7a\x5a'
        Y += 12
    imagem.png(os.path.join(RAIZ, 'auditoria', 'icones', nome), W, H, t)

if __name__ == '__main__':
    F = figuras(); pr = {n: monta(*v) for n, v in F.items()}
    if sys.argv[1] == 'grava':
        for n, (w, d) in pr.items(): imagem.grava_dds(destino(n), w, w, d)
        print(len(pr))
    else:
        for f, (ref, pre, sel) in FAMILIA.items():
            a = [imagem.le(os.path.join(G, pre + r + '.dds')) for r in ref]
            folha('folha-%s.png' % f, [a, [(w, w, d) for n, (w, d) in pr.items() if sel(n)]])

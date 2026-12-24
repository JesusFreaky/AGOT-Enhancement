"""Linhagens (96x93), simbolos das sociedades (100x50, dois quadros) e parede da cavalaria (531x615).
  python -B ferramentas/icones_grandes.py folha | grava
Pano e pedra saem da arte do AGOT; as figuras sao nossas."""
import os, sys, struct, math, random
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import imagem; from icones import folha, G
I = os.path.join(G, 'interface')
def clamp(v): return max(0, min(255, int(v)))
# --- desenho: formas em coordenadas 0..100, cobertura por 4x4 amostras
def no_poli(P, x, y):
    d = False; j = len(P) - 1
    for i in range(len(P)):
        (a, b), (c, e) = P[i], P[j]
        if (b > y) != (e > y) and x < (c - a) * (y - b) / (e - b) + a: d = not d
        j = i
    return d
def no_traco(s, x, y):
    a, b, ra, c, e, rb = s; dx, dy = c - a, e - b; t = max(0, min(1, ((x - a) * dx + (y - b) * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(x - a - t * dx, y - b - t * dy) <= ra + (rb - ra) * t
def dentro(f, x, y):
    k = f[0]
    if k == 'p': return no_poli(f[1], x, y)
    if k == 't': return no_traco(f[1:], x, y)
    if k == 'e': # elipse cx cy rx ry angulo
        _, a, b, rx, ry, g = f; c, s = math.cos(g), math.sin(g); u, v = x - a, y - b
        return ((u * c + v * s) / rx) ** 2 + ((-u * s + v * c) / ry) ** 2 <= 1
    if k == 'a': return f[4] <= math.hypot(x - f[1], y - f[2]) <= f[3]
def cobre(fs, w, h, X, Y, L):
    """L: lado em pontos que vale 100 unidades; X,Y: canto"""
    o = {}
    for y in range(h):
        for x in range(w):
            n = 0
            for i in range(16):
                px = (x + (i % 4 + .5) / 4 - X) * 100 / L; py = (y + (i // 4 + .5) / 4 - Y) * 100 / L; r = False
                for f in fs:
                    if f[0] == '-':
                        if r and dentro(f[1], px, py): r = False
                    elif not r and dentro(f, px, py): r = True
                n += r
            o[x, y] = n / 16
    return o

def ramos(x, y, ang, comp, r, n, S, F, semente):
    if n == 0: F.append((x, y)); return
    x2, y2 = x + math.cos(ang) * comp, y + math.sin(ang) * comp; S.append(('t', x, y, r, x2, y2, r * .62))
    if n <= 2: F.append((x2, y2))
    if n <= 3: F.append(((x + x2) / 2, (y + y2) / 2))
    for i, d in enumerate((-.62, .5) if n % 2 else (-.45, .66)): ramos(x2, y2, ang + d + ((semente * (i + 3) + n * 5) % 7 - 3) * .05, comp * .78, r * .62, n - 1, S, F, semente * 2 + i)
def folha5(x, y, r, a): return [('e', x + math.cos(b) * r * .55, y + math.sin(b) * r * .55, r * .62, r * .26, b) for b in (a + k * 1.2566 for k in range(5))]
def represeiro():
    T = [('p', [(43, 66), (45, 52), (43, 42), (57, 42), (55, 52), (57, 66), (61, 78), (74, 88), (60, 85), (55, 92), (50, 84), (44, 93), (40, 85), (26, 88), (39, 78)])]
    F = []
    for a, s in ((-2.75, 3), (-2.1, 5), (-1.55, 4), (-1.0, 2), (-.4, 6)): ramos(50, 47, a, 15, 4, 4, T, F, s)
    rosto = [('e', 46.5, 58, 1.7, 2.6, .5), ('e', 53.5, 58, 1.7, 2.6, -.5), ('e', 50, 67, 2.6, 1.5, 0)]
    folhas = []
    for i, (x, y) in enumerate(F):
        folhas += folha5(x, y, 4.2 + i % 3 * .8, i * 2.4)
    return T, rosto, folhas
def pata():
    P = [('p', [(50, 48), (59, 51), (67, 60), (73, 70), (72, 79), (64, 82), (56, 78), (50, 77), (44, 78), (36, 82), (28, 79), (27, 70), (33, 60), (41, 51)])]
    D = [(21, 49, 7.5, 11, -.45), (39, 33, 8, 12.5, -.14), (61, 33, 8, 12.5, .14), (79, 49, 7.5, 11, .45)]
    P += [('e',) + d for d in D]; U = []
    for x, y, rx, ry, g in D:
        c, s = math.sin(g), -math.cos(g); bx, by = x + c * (ry + 2), y + s * (ry + 2)
        U.append(('p', [(bx - 3.6 * math.cos(g), by - 3.6 * math.sin(g)), (bx + 3.6 * math.cos(g), by + 3.6 * math.sin(g)), (bx + c * 15 + 2, by + s * 15)]))
    return P, U
def veios(): return [('t', 36, 66, .5, 43, 76, 1), ('t', 64, 66, .5, 57, 76, 1), ('t', 50, 70, 1, 50, 77, .5), ('t', 31, 72, .5, 36, 80, 1), ('t', 69, 72, .5, 64, 80, 1)]
def brilhos(): return [('t', 38, 58, .6, 48, 52.5, 1.1), ('t', 30, 68, .5, 35, 61, 1), ('t', 34, 28, .5, 36, 24, 1.2), ('t', 56, 28, .5, 58, 24, 1.2), ('t', 16, 47, .5, 17, 42, 1.2), ('t', 76, 45, .5, 79, 41, 1.2)]
def espada_no_aro():
    return [('a', 50, 50, 37, 30), ('-', ('t', 50, 10, 9.5, 50, 90, 9.5)), ('p', [(50, 99), (44.5, 90), (44.5, 25), (55.5, 25), (55.5, 90)]),
            ('t', 30, 22, 4, 70, 22, 4), ('e', 29, 22, 5, 5, 0), ('e', 71, 22, 5, 5, 0), ('t', 50, 8, 3.6, 50, 22, 3.6), ('e', 50, 4.5, 5.5, 4.5, 0)]

# --- pano: mediana dos panos brancos do AGOT; a trama e a mesma, a figura muda de lugar
def pano():
    P = [imagem.le(os.path.join(I, 'bloodlines', 'bloodline_%s.tga' % n)) for n in ('stark', 'reyne', 'greenhand', 'justman')]; w, h = P[0][:2]; o = {}
    def limpo(d, x, y):   # longe 2 pontos de qualquer tinta
        return all(max(q) - min(q) < 9 and q[1] > 158 for i in (-2, 0, 2) for j in (-2, 0, 2) if 0 <= x + i < w and 0 <= y + j < h for q in [d[((y + j) * w + x + i) * 4:((y + j) * w + x + i) * 4 + 3]])
    C = [{(x, y): d[(y * w + x) * 4 + 1] for y in range(h) for x in range(w) if limpo(d, x, y)} for _, _, d in P]
    def media(c, x, y):
        z = [c[q] for i in range(-4, 5) for j in range(-4, 5) for q in [(x + i, y + j)] if q in c]; return sum(z) / len(z)
    S = C[0]; L = {k: media(S, *k) for k in S}; V = [(x, y) for y in range(h) for x in range(w) if (x, y) not in S]; m = sum(L.values()) / len(L)
    for k in V: L[k] = m
    for _ in range(500):      # luz do pano sob a figura: media dos vizinhos a partir da borda
        for (x, y) in V:
            z = [L[q] for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q in L]; L[x, y] = sum(z) / len(z)
    R = random.Random(7); T = {k: S[k] / L[k] for k in S}
    for (x, y) in V:          # trama: a de outro pano no mesmo ponto; sem ela, a do proprio pano, a uma distancia fixa
        c = next((c for c in C[1:] if (x, y) in c), None)
        T[x, y] = c[x, y] / media(c, x, y) if c else next((S[q] / L[q] for q in ((x, y + 44), (x, y - 44), (x + 60, y), (x - 60, y), (x + 40, y + 40), (x - 40, y - 40), (x + 40, y - 40), (x - 40, y + 40)) if q in S), 1)
    o = {k: L[k] * T[k] for k in L}
    return w, h, o
def linhagem(cor, camadas):
    w, h, p = pano(); o = {}
    for k, v in p.items(): o[k] = [c * v / 215 for c in cor]
    for fs, c, borda in camadas:
        m = cobre(fs, w, h, 10, 8, 76)
        for (x, y), a in m.items():
            if not a: continue
            viz = min(m.get((x + i, y + j), 0) for i in (-1, 0, 1) for j in (-1, 0, 1)); luz = m.get((x + 2, y + 2), 0) - m.get((x - 2, y - 2), 0)
            t = p[x, y] / 215 * (1 + .16 * luz); q = [v * t for v in c]
            if borda and viz < .5: q = [v * .28 for v in q]
            o[x, y] = [o[x, y][i] * (1 - a) + q[i] * a for i in range(3)]
    return w, h, bytearray(b for y in range(h) for x in range(w) for b in [clamp(v) for v in o[x, y]] + [255])
def linhagens():
    P, U = pata(); T, R, F = represeiro()
    return {'ae_warg_line': linhagem((205, 205, 205), [(U, (60, 56, 52), True), (P, (74, 62, 54), True), (veios(), (44, 36, 31), False), (brilhos(), (112, 97, 85), False)]),
            'ae_greenseer_line': linhagem((38, 66, 44), [(F, (150, 30, 26), True), (T, (214, 210, 200), True), ([f for i, f in enumerate(F) if i // 5 % 3 == 0], (172, 42, 34), False), (R, (120, 16, 14), False)])}

# --- simbolo: relevo cor de osso, luz do alto a esquerda, halo preto; o quadro 2 e o 1 com 20% de alfa
def simbolo(fs, corte=()):
    m = cobre(list(fs) + [('-', c) for c in corte], 50, 50, 3, 3, 44); g = lambda x, y: m.get((x, y), 0); q = {}; R = random.Random(3)
    for (x, y), a in m.items():
        luz = (g(x + 1, y + 1) + g(x + 1, y) + g(x, y + 1) - g(x - 1, y - 1) - g(x - 1, y) - g(x, y - 1)) / 3
        r = R.uniform(-15, 13); v = 206 + luz * 62 + r
        halo = max((max(0, 1 - math.hypot(i, j) / 5) ** 1.2 * g(x + i, y + j) for i in range(-4, 5) for j in range(-4, 5)), default=0)
        A = a + (1 - a) * min(1, halo * 1.15); q[x, y] = [clamp(v * c * a / A) if A else 0 for c in (1.03, .98, .9)] + [clamp(A * 255)]
    return 100, 50, bytearray(b for y in range(50) for x in range(100) for b in (q[x, y] if x < 50 else q[x - 50, y][:3] + [q[x - 50, y][3] // 5]))
def simbolos():
    T, R, F = represeiro(); T2 = [T[0]] + [t for t in T[1:] if t[3] > 1.6]
    copa = [q for i, (x, y) in enumerate(represeiro_pontas()) for q in folha5(x, y, 10, i * 1.7)]
    return {'ae_weirwood_circle': simbolo(T2 + copa, [(k, a, b, c * 1.25, d * 1.25, e) for k, a, b, c, d, e in R] + [('t', a, b, 1.5, c, d, .9) for _, a, b, r, c, d, r2 in T[1:] if r > 1.6]), 'ae_unbroken_oath': simbolo(espada_no_aro(), [('t', 50, 32, 1.3, 50, 78, .8)])}
def represeiro_pontas():
    F = []; S = []
    for a, s in ((-2.75, 3), (-2.1, 5), (-1.55, 4), (-1.0, 2), (-.4, 6)): ramos(50, 47, a, 19, 4, 2, S, F, s)
    return F

def parede():
    """a parede cinza dos bancos com o lugar da moeda refeito pelos mesmos tijolos da parede dos Alquimistas"""
    w, h, a = imagem.le(os.path.join(I, 'societies', 'society_bg_iron_bank.dds')); _, _, v = imagem.le(os.path.join(I, 'societies', 'society_bg_alchemists_guild.dds')); o = bytearray(a)
    lum = lambda d, k: (d[k] * 3 + d[k + 1] * 6 + d[k + 2]) / 10
    faixa = lambda y0, y1: [sum(a[(y * w + x) * 4 + i] for y in range(y0, y1) for x in range(200, 330)) / (130 * (y1 - y0)) for i in range(3)]
    A, B = faixa(24, 38), faixa(284, 300); M = [max(q) * 1.25 for q in zip(A, B)]      # luz da parede acima e abaixo da moeda; o meio e mais claro
    soma = [[0] * (w + 1) for _ in range(h + 1)]
    for y in range(h):
        for x in range(w): soma[y + 1][x + 1] = soma[y][x + 1] + soma[y + 1][x] - soma[y][x] + lum(v, (y * w + x) * 4)
    def media(x, y, r=26): return (soma[y + r][x + r] - soma[y - r][x + r] - soma[y + r][x - r] + soma[y - r][x - r]) / (4 * r * r)
    for y in range(30, 292):
        for x in range(150, 380):
            r = math.hypot((x - 264.5) / 100, (y - 160) / 118); f = max(0, min(1, (1.1 - r) / .1))
            if f:
                k = (y * w + x) * 4; t = lum(v, k) / media(x, y); u = (y - 30) / 262; q = 4 * u * (1 - u)
                for i in range(3): o[k + i] = clamp(a[k + i] * (1 - f) + (( A[i] * (1 - u) + B[i] * u) * (1 - q) + M[i] * q) * t * f)
    return w, h, o
def tga24(p, w, h, d):
    b = struct.pack('<BBBHHBHHHHBB', 0, 0, 2, 0, 0, 0, 0, 0, w, h, 24, 0)
    open(p, 'wb').write(b + bytes(c for y in reversed(range(h)) for x in range(w) for c in (d[(y * w + x) * 4 + 2], d[(y * w + x) * 4 + 1], d[(y * w + x) * 4])))

if __name__ == '__main__':
    B, S, W = linhagens(), simbolos(), parede()
    if sys.argv[1] == 'grava':
        for n, i in B.items(): tga24(os.path.join(I, 'bloodlines', 'bloodline_%s.tga' % n), *i)
        for n, i in S.items(): imagem.grava_dds(os.path.join(I, 'societies', 'symbol_small_%s.dds' % n), *i)
        imagem.grava_dds(os.path.join(I, 'societies', 'society_bg_ae_unbroken_oath.dds'), *W)
    else:
        L = lambda p, *n: [imagem.le(os.path.join(I, p % k)) for k in n]
        folha('folha-linhagens.png', [L('bloodlines/bloodline_%s.tga', 'stark', 'greenhand', 'targaryen', 'lannister'), list(B.values())], 2, 4)
        folha('folha-sociedades.png', [L('societies/symbol_small_%s.dds', 'alchemists_guild', 'iron_bank'), list(S.values())], 4, 2)
        imagem.png(os.path.join(os.path.dirname(AQUI), 'auditoria', 'icones', 'parede-cavalaria.png'), *W)

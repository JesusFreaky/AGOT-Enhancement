"""Le DDS (32 bits, DXT1/3/5) e TGA; grava PNG e DDS de 32 bits. So biblioteca padrao."""
import struct, zlib

def le(p):
    b = open(p, 'rb').read()
    return dds(b) if b[:4] == b'DDS ' else tga(b)

def dds(b):
    h, w = struct.unpack_from('<II', b, 12)
    fl, cc, bits, r, g, bl, a = struct.unpack_from('<I4sIIIII', b, 80)
    d = b[128:]
    out = bytearray(w * h * 4)
    if fl & 4:
        k = 8 if cc == b'DXT1' else 16
        o = 0
        for by in range(0, h, 4):
            for bx in range(0, w, 4):
                q = d[o:o + k]; o += k
                al = [255] * 16
                if cc == b'DXT5':
                    a0, a1 = q[0], q[1]; m = int.from_bytes(q[2:8], 'little')
                    t = [a0, a1] + ([((7 - i) * a0 + i * a1) // 7 for i in range(1, 7)] if a0 > a1 else [((5 - i) * a0 + i * a1) // 5 for i in range(1, 5)] + [0, 255])
                    al = [t[m >> 3 * i & 7] for i in range(16)]
                elif cc == b'DXT3':
                    m = int.from_bytes(q[:8], 'little'); al = [(m >> 4 * i & 15) * 17 for i in range(16)]
                c0, c1, m = struct.unpack('<HHI', q[-8:])
                f = lambda c: ((c >> 11) * 255 // 31, (c >> 5 & 63) * 255 // 63, (c & 31) * 255 // 31)
                x, y = f(c0), f(c1)
                if c0 > c1 or cc != b'DXT1':
                    t = [x, y, tuple((2 * i + j) // 3 for i, j in zip(x, y)), tuple((i + 2 * j) // 3 for i, j in zip(x, y))]; tr = 0
                else:
                    t = [x, y, tuple((i + j) // 2 for i, j in zip(x, y)), (0, 0, 0)]; tr = 1
                for i in range(16):
                    X, Y = bx + i % 4, by + i // 4
                    if X < w and Y < h:
                        n = m >> 2 * i & 3
                        out[(Y * w + X) * 4:(Y * w + X) * 4 + 4] = bytes(t[n]) + bytes([0 if tr and n == 3 else al[i]])
        return w, h, out
    n = bits // 8
    sh = lambda m: (m & -m).bit_length() - 1 if m else 0
    for i in range(w * h):
        v = int.from_bytes(d[i * n:i * n + n], 'little')
        for j, m in enumerate((r, g, bl, a)):
            out[i * 4 + j] = ((v & m) >> sh(m)) * 255 // (m >> sh(m)) if m else 255
    return w, h, out

def tga(b):
    w, h, bits, desc = struct.unpack_from('<HHBB', b, 12)
    n = bits // 8; o = 18 + b[0]; px = bytearray()
    if b[2] == 10:
        while len(px) < w * h * n:
            c = b[o]; o += 1; k = (c & 127) + 1
            if c & 128: px += b[o:o + n] * k; o += n
            else: px += b[o:o + n * k]; o += n * k
    else: px = b[o:o + w * h * n]
    out = bytearray(w * h * 4)
    for y in range(h):
        Y = y if desc & 32 else h - 1 - y
        for x in range(w):
            q = px[(y * w + x) * n:(y * w + x) * n + n]
            out[(Y * w + x) * 4:(Y * w + x) * 4 + 4] = bytes((q[2], q[1], q[0], q[3] if n == 4 else 255))
    return w, h, out

def png(p, w, h, d):
    c = lambda t, x: struct.pack('>I', len(x)) + t + x + struct.pack('>I', zlib.crc32(t + x))
    raw = b''.join(b'\0' + bytes(d[y * w * 4:(y + 1) * w * 4]) for y in range(h))
    open(p, 'wb').write(b'\x89PNG\r\n\x1a\n' + c(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0)) + c(b'IDAT', zlib.compress(raw, 9)) + c(b'IEND', b''))

def le_png(p):
    b = open(p, 'rb').read(); o = 8; z = b''
    while o < len(b):
        n = struct.unpack_from('>I', b, o)[0]; t = b[o + 4:o + 8]; x = b[o + 8:o + 8 + n]; o += 12 + n
        if t == b'IHDR': w, h, _, ct = struct.unpack('>IIBB', x[:10])
        if t == b'IDAT': z += x
    k = {6: 4, 2: 3}[ct]; r = zlib.decompress(z); s = w * k; prev = bytearray(s); out = bytearray()
    for y in range(h):
        f = r[y * (s + 1)]; l = bytearray(r[y * (s + 1) + 1:(y + 1) * (s + 1)])
        for i in range(s):
            a = l[i - k] if i >= k else 0; u = prev[i]; c = prev[i - k] if i >= k else 0
            if f == 1: v = a
            elif f == 2: v = u
            elif f == 3: v = (a + u) // 2
            elif f == 4:
                q = a + u - c; pa, pb, pc = abs(q - a), abs(q - u), abs(q - c)
                v = a if pa <= pb and pa <= pc else u if pb <= pc else c
            else: v = 0
            l[i] = l[i] + v & 255
        prev = l
        for x in range(w): out += l[x * k:x * k + 3] + (l[x * k + 3:x * k + 4] if k == 4 else b'\xff')
    return w, h, out

def grava_dds(p, w, h, d):
    hd = struct.pack('<4sIIIIIII44x', b'DDS ', 124, 0x100F, h, w, w * 4, 0, 0) + struct.pack('<II4sIIIII', 32, 0x41, b'\0' * 4, 32, 0xFF0000, 0xFF00, 0xFF, 0xFF000000) + struct.pack('<IIIII', 0x1000, 0, 0, 0, 0)
    assert len(hd) == 128, len(hd)
    b = bytearray(d)
    b[0::4], b[2::4] = d[2::4], d[0::4]
    open(p, 'wb').write(hd + b)

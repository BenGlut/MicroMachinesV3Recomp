#!/usr/bin/env python3
"""mmv3_hdpack.py - make an HD texture pack for Micro Machines V3 (PS1, PAL) from your own disc. Python 3, standard library only.

  mmv3_hdpack.py <disc.cue | disc.bin | MMV3 dir> --out <pack dir> [--ai <Real-ESRGAN dir>] [--jobs N]

Every texture is made 4 times larger. The pack goes into the game's texture pack folder (mods/texture-packs/SLES-00016).
Keep it on your machine: it is made from the game's artwork. This tool contains no game data.

Stage 1 (always): Scale2x with a colour tolerance. It rounds the outlines and only moves existing colours.
Stage 2 (--ai):   stage 1 at x2, then the x2 model of Real-ESRGAN on that clean picture. Starting from the clean picture keeps
                  small letters and faint patterns that the model destroys when it is given the raw pixels.
                  <Real-ESRGAN dir> is the unzipped realesrgan-ncnn-vulkan download (it holds a "models" folder).

Files read by psxrecomp: Hashes.ini + mmv3-texture-replacements/TTTTTTTT-*.png, T = CRC-32 of the image data the game uploads.
  T-index.png   red = palette index: one picture follows every palette (paint jobs, fades, highlights). Stage 1 only.
  T-PPPPPPPP.png  colours, for one palette (P = CRC-32 of the palette, 00000000 for a 16 bit picture). It wins over T-index.
"""
import sys, os, re, struct, zlib, argparse, multiprocessing, subprocess, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mmv3_gfx as g, mmv3_iso as iso
PAD = 8          # border repeated around a picture for the AI stage, cut off afterwards
MODEL = 'realesr-animevideov3'

def scale2x(px, w, h, near):
    """px: row-major values; near(a, b) true when two values look the same"""
    out = [0] * (w * h * 4); W = w * 2
    for y in range(h):
        r = y * w; up = r - w if y else r; dn = r + w if y < h - 1 else r; o = y * 2 * W
        for x in range(w):
            e = px[r + x]; b = px[up + x]; k = px[dn + x]; d = px[r + x - 1] if x else e; f = px[r + x + 1] if x < w - 1 else e
            e0 = e1 = e2 = e3 = e
            if b != k and d != f and not near(b, k) and not near(d, f):
                if near(d, b): e0 = d
                if near(b, f): e1 = f
                if near(d, k): e2 = d
                if near(k, f): e3 = f
            i = o + x * 2; out[i] = e0; out[i + 1] = e1; out[i + W] = e2; out[i + W + 1] = e3
    return out

def nearness(colour, tol=3.0):
    """colour(value) -> 15 bit colour; 0 is transparent and only equal to itself"""
    memo = {}
    def lab(v): r, gg, b = v & 31, v >> 5 & 31, v >> 10 & 31; return 0.299 * r + 0.587 * gg + 0.114 * b, r - gg, b - gg
    def near(a, b):
        if a == b: return True
        k = (a, b) if a < b else (b, a); m = memo.get(k)
        if m is None:
            p, q = colour(a), colour(b)
            if (p == 0) != (q == 0): m = False
            else: p, q = lab(p), lab(q); m = abs(p[0] - q[0]) * 2 + (abs(p[1] - q[1]) + abs(p[2] - q[2])) / 2 <= tol
            memo[k] = m
        return m
    return near

def read_png(path):
    """8 bit RGB / RGBA, not interlaced -> (w, h, channels, bytes)"""
    d = open(path, 'rb').read(); p = 8; z = b''
    while p < len(d):
        n = struct.unpack_from('>I', d, p)[0]; t = d[p + 4:p + 8]
        if t == b'IHDR': w, h, bits, kind, _, _, lace = struct.unpack_from('>IIBBBBB', d, p + 8)
        elif t == b'IDAT': z += d[p + 8:p + 8 + n]
        p += 12 + n
    if bits != 8 or kind not in (2, 6) or lace: raise ValueError('unexpected PNG format: ' + path)
    c = 3 if kind == 2 else 4; s = w * c; raw = zlib.decompress(z); out = bytearray(); prev = bytearray(s)
    for y in range(h):
        f = raw[y * (s + 1)]; r = bytearray(raw[y * (s + 1) + 1:(y + 1) * (s + 1)])
        if f == 1:
            for i in range(c, s): r[i] = (r[i] + r[i - c]) & 255
        elif f == 2: r = bytearray([(a + b) & 255 for a, b in zip(r, prev)])
        elif f == 3:
            for i in range(s): r[i] = (r[i] + ((r[i - c] if i >= c else 0) + prev[i]) // 2) & 255
        elif f == 4:
            for i in range(s):
                a = r[i - c] if i >= c else 0; b = prev[i]; q = prev[i - c] if i >= c else 0
                pa = abs(b - q); pb = abs(a - q); pc = abs(a + b - 2 * q)
                r[i] = (r[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else q)) & 255
        out += r; prev = r
    return w, h, c, bytes(out)

def unpack(job): return g.pixels(dict(mode=job['mode'], clut=None, img=job['img']))

def make_plain(a):
    """stage 1 alone, x4: palette indices, or colours for a 16 bit picture"""
    job, out = a; w, h, px = unpack(job); pal = job['pals'][0] if job['pals'] else None
    near = nearness((lambda v: v) if pal is None else (lambda v: pal[v]))
    px = scale2x(scale2x(px, w, h, near), w * 2, h * 2, near)
    # opaque index pixels everywhere: the live palette decides what is transparent (colour 0x0000)
    tab = {v: (g.c16(v) if pal is None else bytes((v, 0, 0, 255))) for v in set(px)}
    g.png(os.path.join(out, '%08x-%s.png' % (job['crc'], '00000000' if pal is None else 'index')), w * 4, h * 4, b''.join([tab[v] for v in px]))

def pal_crc(p): return zlib.crc32(struct.pack('<%dH' % len(p), *p)) if p else 0

def fill(col, w, h):
    """give transparent texels the colour of the nearest opaque one, so that the model does not draw a dark outline"""
    have = [c != 0 for c in col]; todo = [i for i, a in enumerate(have) if not a]
    for _ in range(2 * PAD):
        new = []; rest = []
        for i in todo:
            x, y = i % w, i // w
            for j, ok in ((i - 1, x > 0), (i + 1, x < w - 1), (i - w, y > 0), (i + w, y < h - 1)):
                if ok and have[j]: new.append((i, col[j])); break
            else: rest.append(i)
        for i, c in new: col[i] = c; have[i] = True
        todo = rest
        if not new: break
    return col

def ai_before(a):
    """stage 1 at x2 on the padded colour picture"""
    job, pal, src = a; w, h, px = unpack(job); col = px if pal is None else [pal[v] for v in px]
    if len(set(col)) < 2: return 0
    col = fill(list(col), w, h); W, H = w + 2 * PAD, h + 2 * PAD
    xs = [min(max(x, 0), w - 1) for x in range(-PAD, w + PAD)]
    big = [col[min(max(y, 0), h - 1) * w + x] for y in range(-PAD, h + PAD) for x in xs]
    big = scale2x(big, W, H, nearness(lambda v: v)); tab = {v: g.c16(v)[:3] + b'\xff' for v in set(big)}
    g.png(os.path.join(src, '%08x-%08x.png' % (job['crc'], pal_crc(pal))), W * 2, H * 2, b''.join([tab[v] for v in big])); return 1

def ai_after(a):
    """cut the border off and put a sharp transparency back"""
    job, pal, dst, out = a; name = '%08x-%08x.png' % (job['crc'], pal_crc(pal)); p = os.path.join(dst, name)
    if not os.path.exists(p): return 0
    w, h, px = unpack(job); W, H, c, b = read_png(p); s = (w + 2 * PAD) * 4
    if (W, H) != (s, (h + 2 * PAD) * 4): raise ValueError('unexpected size: ' + name)
    rgba = bytearray(b'\xff' * (w * h * 64)); o = PAD * 4
    for y in range(h * 4):
        r = b[((y + o) * W + o) * c:((y + o) * W + o + w * 4) * c]; q = y * w * 16
        for k in range(3): rgba[q + k:q + w * 16:4] = r[k::c]
    solid = [(v if pal is None else pal[v]) != 0 for v in px]
    if not all(solid):
        eq = lambda m, n: m == n
        for i, v in enumerate(scale2x(scale2x(solid, w, h, eq), w * 2, h * 2, eq)):
            if not v: rgba[i * 4:i * 4 + 4] = b'\0\0\0\0'
    g.png(os.path.join(out, name), w * 4, h * 4, bytes(rgba)); return 1

def read_disc(path, tmp):
    """copy the .DAT files of the disc image into tmp and return its MMV3 folder"""
    if path.lower().endswith('.cue'):
        m = re.search(r'FILE\s+"([^"]+)"', open(path, encoding='utf-8', errors='replace').read())
        if not m: sys.exit('no FILE line in ' + path)
        path = os.path.join(os.path.dirname(os.path.abspath(path)), m.group(1))
    with open(path, 'rb') as f:
        root = iso.data(f, 16)
        if root[1:6] != b'CD001': sys.exit(path + ' is not a raw (2352 bytes per sector) disc image')
        root = root[156:190]; files = []
        iso.parse_dir(f, struct.unpack('<I', root[2:6])[0], struct.unpack('<I', root[10:14])[0], '', files)
        found = None
        for name, lba, size in files:
            parts = name.split('/')
            if not name.endswith('.DAT') or 'MMV3' not in parts or '..' in parts: continue
            p = os.path.join(tmp, *parts); os.makedirs(os.path.dirname(p), exist_ok=True); n = (size + 2047) // 2048
            raw = iso.rd(f, lba, n); open(p, 'wb').write(b''.join(raw[i * 2352 + 24:i * 2352 + 2072] for i in range(n))[:size])
            found = os.path.join(tmp, *parts[:parts.index('MMV3') + 1])
    if not found: sys.exit('no MMV3 folder on this disc: is it Micro Machines V3 (Europe)?')
    return found

def collect(mmv3):
    jobs = {}
    for fam, f, ei, i, lab, tb in g.iter_sources(mmv3):
        t = g.parse_tim(tb)
        if not t or not t['img'] or t['mode'] > 2: continue
        n = {0: 16, 1: 256, 2: 0}[t['mode']]; crc = zlib.crc32(t['img']['data'])
        pals = [p for p in g.palettes(t) if len(p) == n] if n else []
        if n and not pals: continue
        im = t['img']; j = jobs.setdefault((crc, t['mode']), dict(crc=crc, mode=t['mode'], img=dict(w=im['w'], h=im['h'], data=im['data']), pals=[]))
        for p in pals:
            if p not in j['pals']: j['pals'].append(p)
    return sorted(jobs.values(), key=lambda j: -len(j['img']['data']))

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('source'); p.add_argument('--out', required=True); p.add_argument('--ai')
    p.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 2) // 2)); a = p.parse_args()
    out = os.path.join(a.out, 'mmv3-texture-replacements'); t0 = time.time()
    if os.path.isdir(out) and os.listdir(out): sys.exit(out + ' is not empty: choose another folder, or move the old pack away')
    exe = None
    if a.ai:
        exe = next((os.path.join(os.path.abspath(a.ai), n) for n in ('realesrgan-ncnn-vulkan', 'realesrgan-ncnn-vulkan.exe') if os.path.isfile(os.path.join(a.ai, n))), None)
        if not exe or not os.path.isfile(os.path.join(a.ai, 'models', MODEL + '-x2.bin')): sys.exit('no realesrgan-ncnn-vulkan with models/%s-x2.bin in %s' % (MODEL, a.ai))
    os.makedirs(out, exist_ok=True); say = lambda *m: print('%4d s ' % (time.time() - t0), *m, flush=True)
    with tempfile.TemporaryDirectory(prefix='mmv3-hd-', dir=a.out) as tmp, multiprocessing.Pool(a.jobs) as pool:
        mmv3 = a.source if os.path.isdir(a.source) else read_disc(a.source, os.path.join(tmp, 'disc'))
        jobs = collect(mmv3); say(len(jobs), 'textures found')
        if not jobs: sys.exit('no texture found in ' + mmv3)
        for _ in pool.imap_unordered(make_plain, [(j, out) for j in jobs], 8): pass
        say('stage 1 done')
        if exe:
            src, dst = os.path.join(tmp, 'src'), os.path.join(tmp, 'dst'); os.makedirs(src); os.makedirs(dst)
            pairs = [(j, q) for j in jobs for q in (j['pals'] or [None])]
            n = sum(pool.imap_unordered(ai_before, [(j, q, src) for j, q in pairs], 8)); say(n, 'pictures ready for the AI stage')
            r = subprocess.run([exe, '-i', os.path.abspath(src), '-o', os.path.abspath(dst), '-n', MODEL, '-s', '2', '-f', 'png'], cwd=os.path.dirname(exe), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            if r.returncode or len(os.listdir(dst)) != n: sys.exit('Real-ESRGAN failed (%d of %d pictures):\n%s' % (len(os.listdir(dst)), n, r.stderr.decode(errors='replace')[-600:]))
            say('AI stage done'); sum(pool.imap_unordered(ai_after, [(j, q, dst, out) for j, q in pairs], 8))
    with open(os.path.join(a.out, 'Hashes.ini'), 'w') as f: f.write('; Micro Machines V3 HD textures, made by mmv3_hdpack.py from your own disc\n')
    say(len(os.listdir(out)), 'images,', sum(e.stat().st_size for e in os.scandir(out)) >> 20, 'MB, in', a.out)
if __name__ == '__main__': main()

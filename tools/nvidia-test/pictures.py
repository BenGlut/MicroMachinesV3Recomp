#!/usr/bin/env python3
"""pictures.py <folder>: ten made-up pictures for the graphics card test. Nothing comes from a game. Same bytes at every run."""
import math, os, random, struct, sys, zlib

def png(path, w, h, px):
    raw = b''.join(b'\0' + px[y * w * 4:(y + 1) * w * 4] for y in range(h))
    part = lambda k, b: struct.pack('>I', len(b)) + k + b + struct.pack('>I', zlib.crc32(k + b))
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n' + part(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0)) + part(b'IDAT', zlib.compress(raw, 9)) + part(b'IEND', b''))

def draw(w, h, f):
    b = bytearray()
    for y in range(h):
        for x in range(w):
            c = f(x, y); b += bytes(max(0, min(255, int(v))) for v in (c if len(c) == 4 else c + (255,)))
    return bytes(b)

def rings(x, y):
    r = ((x - 144) ** 2 + (y - 144) ** 2) // 1600
    return (230, 60, 40) if r % 3 == 1 else (40 + x // 3, 170 - y // 4, 90) if r % 3 else (30, 60, 100 + y // 3)
def cloth(x, y): return ((60, 110, 200), (90, 140, 220), (40, 80, 170))[(x // 8 % 2) + (y // 8 % 2)]
def wood(x, y): v = 20 * math.sin(y / 5 + 3 * math.sin(x / 40)); return (150 + v, 95 + v, 30 + v / 2)
def road(x, y): d = abs(x - 128 - 40 * math.sin(y / 40)); return (240, 240, 230) if 58 < d < 64 else (90, 90, 95) if d < 60 else (70, 140, 50)
def text(x, y): return (250, 230, 60) if (x // 4 * 7 + y // 4 * 13 + (x // 24) * (y // 24)) % 11 < 4 and x % 24 < 18 and y % 24 < 18 else (20, 20, 60)
def cone(x, y): r = math.hypot(x - 64, y - 64); return (250 - r, 120, 30, 255) if r < 50 else (0, 0, 0, 0)
_r = random.Random(5); GRAIN = [_r.randrange(-24, 25) for _ in range(65536)]
def grain(x, y): v = GRAIN[(y // 2 % 256) * 256 + x // 2 % 256]; return (110 + v, 130 + v, 80 + v)
def slope(x, y): return (x / 2, y / 2, 255 - (x + y) / 4)
def grid(x, y): return (230, 230, 230) if x % 32 < 2 or y % 32 < 2 else (30, 110, 60)
def small(x, y): return (200, 40, 40) if (x + y) % 16 < 8 else (240, 240, 240)

# small to large: a card that fails gets the small ones first
PICTURES = [('01-small', 32, 32, small), ('02-see-through', 128, 128, cone), ('03-letters', 144, 80, text), ('04-cloth', 144, 144, cloth), ('05-long', 272, 48, wood),
            ('06-road', 272, 272, road), ('07-rings', 288, 288, rings), ('08-grain', 272, 272, grain), ('09-slope', 512, 512, slope), ('10-grid', 768, 512, grid)]
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for name, w, h, f in PICTURES: png(os.path.join(sys.argv[1], name + '.png'), w, h, draw(w, h, f))

#!/usr/bin/env python3
"""selftest_dml.py: dualpass_dml.py without Windows, without a graphics card, without its packages. Some seconds. Contains no game data.
Where numpy is there, the arithmetic is tested too, on a small made-up model; else those tests are reported as skipped.
DUALPASS_MODELS = the folder of the real model files: their map to ONNX is checked too (they are read, not run)."""
import contextlib, hashlib, io, math, multiprocessing, os, pathlib, platform, re, struct, subprocess, sys, tempfile, types, zipfile, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dualpass as d, dualpass_dml as dml
import selftest_dualpass as base
try: import numpy as np
except ImportError: np = None

@contextlib.contextmanager
def changed(where, **new):
    old = {k: getattr(where, k) for k in new}
    for k, v in new.items(): setattr(where, k, v)
    try: yield
    finally:
        for k, v in old.items(): setattr(where, k, v)
def fails(kind, f, *a):
    try: f(*a)
    except kind as e: return str(e)
    raise AssertionError('no fault was raised')

# ---- a reader of ONNX files, written apart from the writer
def fields(b):
    p = 0
    def varint():
        nonlocal p
        v = s = 0
        while True:
            c = b[p]; p += 1; v |= (c & 127) << s; s += 7
            if c < 128: return v
    while p < len(b):
        k = varint(); kind = k & 7; assert kind in (0, 2), kind
        if kind == 0: yield k >> 3, varint()
        else: n = varint(); assert p + n <= len(b); yield k >> 3, b[p:p + n]; p += n
def many(b):
    out = {}
    for k, v in fields(b): out.setdefault(k, []).append(v)
    return out
def read_onnx(b):
    """-> (nodes: (kind, inputs, output, attributes), tensors: {name: (shape, bytes)}, shape of the input, of the output)"""
    m = many(b); g = many(m[7][0]); nodes = []; assert m[1] == [8] and set(m) == {1, 7, 8} and many(m[8][0]) == {1: [b''], 2: [13]}
    for n in map(many, g[1]):
        more = {}
        for a in map(many, n.get(5, [])): kind = a[20][0]; more[a[1][0].decode()] = a[3][0] if kind == 2 else a[4][0].decode() if kind == 3 else a[8]; assert kind in (2, 3, 7)
        nodes.append((n[4][0].decode(), [i.decode() for i in n[1]], n[2][0].decode(), more)); assert n[3] == n[2]
    tensors = {}
    for t in map(many, g[5]): assert t[2] == [1]; tensors[t[8][0].decode()] = tuple(t[1]), t[9][0]
    def shape(v): v = many(v); t = many(many(v[2][0])[1][0]); assert t[1] == [1]; return v[1][0].decode(), [many(q)[1][0] for q in many(t[2][0])[1]]
    return nodes, tensors, shape(g[11][0]), shape(g[12][0])

def made_up(shape):
    """an ncnn .bin of small weights, the same at every run"""
    out = bytearray(); seed = 7
    def some(n, size):
        nonlocal seed
        v = []
        for _ in range(n): seed = (seed * 1103515245 + 12345) & 0x7fffffff; v.append(((seed >> 12) % 257 - 128) / 128 * size)
        return v
    for i, (n, c) in enumerate(shape):
        out += b'\x47\x6b\x30\x01' + struct.pack('<%de' % (n * c * 9), *some(n * c * 9, .25)) + struct.pack('<%df' % n, *some(n, .125))
        if i < len(shape) - 1: out += struct.pack('<%df' % n, *some(n, .5))
    return bytes(out)
SMALL = [(8, 3), (8, 8), (48, 8)]

def test_graph():
    data = made_up(dml.SHAPE); m = dml.layers(data, dml.SHAPE); assert len(m) == 18 and m[17].slope is None and all(q.slope for q in m[:17])
    assert struct.unpack('<9f', m[0].kernel[:36]) == struct.unpack('<9e', data[4:22]), 'a half float keeps its value'
    assert 'short' in fails(ValueError, dml.layers, data[:-1], dml.SHAPE) and 'long' in fails(ValueError, dml.layers, data + b'\0', dml.SHAPE) and 'half' in fails(ValueError, dml.layers, b'\1' + data[1:], dml.SHAPE)
    b = dml.graph(m, 384, 308); nodes, tensors, i, o = read_onnx(b); assert i == ('rgb', [1, 3, 384, 308]) and o == ('result', [1, 3, 768, 616])
    assert [n[0] for n in nodes] == ['Conv', 'PRelu'] * 17 + ['Conv', 'DepthToSpace', 'Resize', 'Add', 'Conv']
    seen = {'rgb', ''}
    for kind, into, out, more in nodes: assert all(n in seen or n in tensors for n in into) and out not in seen; seen.add(out)
    assert 'result' in seen and nodes[-1][1] == ['sum', 'cubic'] and nodes[-1][3] == {'group': 3, 'kernel_shape': [4, 4], 'pads': [1] * 4, 'strides': [2, 2]} and nodes[0][3] == {'pads': [1] * 4, 'kernel_shape': [3, 3]}
    assert nodes[-4][3] == {'blocksize': 4, 'mode': 'CRD'} and nodes[-3][3] == {'mode': 'nearest', 'coordinate_transformation_mode': 'asymmetric', 'nearest_mode': 'floor'}
    for k, q in enumerate(m): assert tensors['W%d' % k] == ((q.out, q.into, 3, 3), q.kernel) and tensors['B%d' % k] == ((q.out,), q.bias) and (tensors.get('S%d' % k) == ((q.out, 1, 1), q.slope) if q.slope else 'S%d' % k not in tensors)
    size = lambda s: math.prod(s) * 4; assert all(len(v) == size(s) for s, v in tensors.values()) and abs(sum(struct.unpack('<48f', tensors['cubic'][1])) - 3) < 1e-6 and struct.unpack('<4f', tensors['scale'][1]) == (1, 1, 4, 4)
    assert hashlib.sha256(b).hexdigest() == MADE_UP, 'the graph changed: ' + hashlib.sha256(b).hexdigest()
def test_model():
    folder = os.environ.get('DUALPASS_MODELS')
    if not folder: return 'DUALPASS_MODELS is not set'
    m = dml.model(folder); b = dml.graph(m, 384, 384); w = hashlib.sha256(b''.join(q.kernel + q.bias + (q.slope or b'') for q in m)).hexdigest()
    assert (w, hashlib.sha256(b).hexdigest()) == (WEIGHTS, GRAPH), (w, hashlib.sha256(b).hexdigest()); assert len(read_onnx(b)[0]) == 39
    with tempfile.TemporaryDirectory() as t:
        for e in ('.bin', '.param'): open(os.path.join(t, d.MODEL + '-x2' + e), 'wb').write(b'other')
        assert 'unexpected model file' in fails(ValueError, dml.model, t)
# SHA-256 of the graph of the made-up model at 384 x 308; of the weights of the real one as floats, in order; of its graph at 384 x 384
MADE_UP = '815f3168cafd61296d8456b430fd674ca9578ed05519d66a4434f9f3d559ca75'
WEIGHTS = 'fd7f3f3c3ffbd883936b0248326c37a0f8fff15a0af979270bbb29edf3528ce0'
GRAPH = 'ef7f2b56ca3b4c4f65d868d3409f96565124b23149cb00a70ab082ac1f7b177a'

def test_windows():
    for n in list(range(1, 1500)) + [2048, 4095]:
        at = 0; w = dml.windows(n)
        for s, e, a, b, u, v in w:
            assert a == at and b > a and b - a == v - u, 'every pixel once, in order'; at = b
            assert 0 <= s and e <= n + 2 * dml.PAD and e - s <= dml.LIMIT and 0 <= u and v <= 2 * (e - s) and u == a - 2 * (s - dml.PAD), 'the same pixel in the tile and in the picture'
            assert u >= 2 * (dml.PAD if a == 0 else dml.HALO) and 2 * (e - s) - v >= 2 * (dml.PAD if b == 2 * n else dml.HALO), 'enough around it'
        assert at == 2 * n and len({e - s for s, e, *_ in w}) == 1, 'tiles of one size'
    assert len(dml.windows(d.PAGE)) == 3

def test_png(tmp):
    f = os.path.join(tmp, 'a.png'); w, h = 23, 11; px = bytes((x * 7 + y * 3 + k * 50) * (k + 1) % 256 for y in range(h) for x in range(w) for k in range(4)); d.png(f, w, h, px); assert d.read_png(f) == (w, h, 4, px)
    rgb = [bytes(v for k, v in enumerate(px[y * w * 4:(y + 1) * w * 4]) if k % 4 < 3) for y in range(h)]; raw = b''; s = w * 3      # the five filters, as other programs write them
    for y, r in enumerate(rgb):
        up = rgb[y - 1] if y else bytes(s); left = lambda i: r[i - 3] if i > 2 else 0; corner = lambda i: up[i - 3] if i > 2 else 0
        def paeth(i): q = left(i) + up[i] - corner(i); return min((left(i), up[i], corner(i)), key=lambda v: abs(q - v))
        kind = y % 5; raw += bytes((kind,)) + bytes((r[i] - (0, left(i), up[i], (left(i) + up[i]) // 2, paeth(i))[kind]) & 255 for i in range(s))
    ck = lambda t, b: struct.pack('>I', len(b)) + t + b + struct.pack('>I', zlib.crc32(t + b))
    open(f, 'wb').write(b'\x89PNG\r\n\x1a\n' + ck(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + ck(b'IDAT', zlib.compress(raw)) + ck(b'IEND', b'')); assert d.read_png(f) == (w, h, 3, b''.join(rgb))

C = dml.Card; INTEL, WARP = C(0, 0x8086, 0x4680, 'Intel(R) UHD Graphics 770', 11), C(3, 0x1414, 0x8c, 'Microsoft Basic Render Driver', 14)
ONE, TWO = C(1, 0x10de, 0x2b85, 'NVIDIA GeForce RTX 5090', 12), C(2, 0x10de, 0x1c03, 'NVIDIA GeForce GTX 1060', 13)
def test_choice(tmp):
    def none(): raise OSError('no DXGI')
    def way(cards, want=False, there=True):
        with changed(dml, adapters=cards if callable(cards) else lambda: cards, ready=lambda c: there, install=lambda c, s: asked.append(c)): return dml.find(tmp, want, None)
    asked = []; assert way([INTEL, WARP]) is way([]) is way(none) is way([WARP], True, False) is None and not asked, 'no NVIDIA card: the Vulkan way'
    w = way([INTEL, ONE, WARP]); assert w.card == ONE and w.title == 'NVIDIA GeForce RTX 5090 (DirectML)'
    w = way([INTEL, ONE, TWO, WARP]); assert w.card == ONE and 'the first of 2 NVIDIA cards' in w.title
    assert way([ONE], False, False) is None and not asked, 'nothing is downloaded unless the player asks'; assert way([ONE], True, False).card == ONE and asked == [tmp]
    assert dml.software([INTEL, WARP]) == WARP and dml.software([INTEL, ONE]) is None
    with changed(platform, system=lambda: 'Windows'): assert d.directml() is dml
    for name in ('Darwin', 'Linux'):
        with changed(platform, system=lambda: name): assert d.directml() is None

def test_install(tmp):
    """with made-up wheels, by curl from this disc: no network"""
    for t, pins in dml.PINS.items():
        assert [p[0] for p in pins] == ['numpy', 'onnxruntime-directml']
        for _, url, size, digest in pins: assert re.fullmatch(r'https://files\.pythonhosted\.org/packages/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{60}/\w+-[\d.]+-%s-%s-win_amd64\.whl' % (t, t), url) and re.fullmatch('[0-9a-f]{64}', digest) and size > 1e7
    if platform.system() != 'Windows': assert dml.tag() is None and 'Python 3.12' in fails(d.NoAI, dml.install, tmp, None)
    say = d.Report(False); say.last = 1e18; cache = os.path.join(tmp, 'a cache'); say_nothing = contextlib.redirect_stdout(io.StringIO())
    def wheel(name, files):
        f = pathlib.Path(tmp, name + '-1-cp313-cp313-win_amd64.whl')
        with zipfile.ZipFile(f, 'w') as z:
            for n, v in files.items(): z.writestr(n, v)
        b = f.read_bytes(); return name, f.as_uri(), len(b), hashlib.sha256(b).hexdigest()
    good = wheel('one', {'one/__init__.py': 'v = 1', 'one-1.data/scripts/run.exe': 'x', 'one-1.data/platlib/one/more.py': 'v = 2'}), wheel('two', {'two/a.dll': 'x', 'two-1.dist-info/METADATA': ''})
    with say_nothing, changed(dml, tag=lambda: 'cp313', PINS={'cp313': good}, runtime=lambda: True):
        assert not dml.ready(cache); home = dml.install(cache, say); assert dml.ready(cache) and home == dml.folder(cache) and os.listdir(cache) == [os.path.basename(home)]
        have = sorted(os.path.relpath(os.path.join(r, f), home).replace(os.sep, '/') for r, _, fs in os.walk(home) for f in fs); assert have == ['one/__init__.py', 'one/more.py', 'packages.txt', 'two-1.dist-info/METADATA', 'two/a.dll'], have
        with changed(dml, PINS={'cp313': (good[0], good[1][:3] + ('0' * 64,))}):
            assert not dml.ready(cache), 'other packages are wanted now'; assert 'damaged' in fails(d.NoDownload, dml.install, cache, say); assert os.listdir(cache) == [os.path.basename(home)]
        with changed(dml, PINS={'cp313': (good[0][:1] + (good[0][1] + '.gone',) + good[0][2:],)}): assert 'could not be downloaded' in fails(d.NoDownload, dml.install, cache, say)
        with changed(dml, PINS={'cp313': (wheel('bad', {'../out.py': ''}),)}): assert 'unexpected name' in fails(d.NoAI, dml.install, cache, say) and not os.path.exists(os.path.join(cache, 'out.py'))
        with changed(dml, runtime=lambda: False): assert 'Visual C++' in fails(d.NoAI, dml.install, cache, say)
        assert dml.ready(cache), 'a failed step leaves the packages that were there'

def test_failure(tmp):
    """whatever goes wrong on the DirectML way: the pack of pass 1, one line, one try, and the Vulkan program is not started"""
    ai = os.path.join(tmp, 'ai'); os.makedirs(os.path.join(ai, 'models')); [open(os.path.join(ai, n), 'w').close() for n in ('realesrgan-ncnn-vulkan', 'models/%s-x2.bin' % d.MODEL, 'models/%s-x2.param' % d.MODEL)]
    def vulkan(*a): raise AssertionError('the Vulkan program was started')
    turn = [0]; tries = []
    def build(pool, find=None, ask=None, cards=(INTEL, ONE), **more):
        turn[0] += 1; t = os.path.join(tmp, str(turn[0])); os.makedirs(t); tries.clear(); real = dml.Way.ask
        def once(self, *a): tries.append(a[1]); return (ask or real)(self, *a)
        a = types.SimpleNamespace(**dict(dict(ai=ai, ai_cache=os.path.join(tmp, 'cache'), out=tmp, launcher=False, source=base.__file__, only=None, gpu=None, directml=True), **more)); err = io.StringIO()
        with changed(platform, system=lambda: 'Windows'), changed(dml, adapters=lambda: list(cards), ready=lambda c: True), changed(dml.Way, ask=once), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            with changed(dml, find=find or dml.find): passes, why, _ = d.build(base.TOOL, a, d.Report(False), t, pool)
        new = os.path.join(t, 'new'); return passes, why, {n: open(os.path.join(new, n), 'rb').read() for n in os.listdir(new)}
    def twice(self, exe, src, dst, say, state):
        for n in os.listdir(src): w, h, c, b = d.read_png(os.path.join(src, n)); d.png(os.path.join(dst, n), w * 2, h * 2, b''.join(q * 2 for q in (b''.join(b[i:i + 4] * 2 for i in range(y * w * 4, (y + 1) * w * 4, 4)) for y in range(h))))
        return 0, ''
    def empty(self, exe, src, dst, say, state):                      # what the RTX 5090 gives on Vulkan
        for n in os.listdir(src): w, h, *_ = d.read_png(os.path.join(src, n)); d.png(os.path.join(dst, n), w * 2, h * 2, bytes(w * h * 16))
        return 0, ''
    def late(self, *a): return twice(self, *a) if len(tries) == 1 else (1, 'DirectML: the graphics card stopped (887A0005)')
    def lines(self, *a): return empty(self, *a) if len(tries) > 1 else twice(self, *a)
    def no(cache, want, say): raise d.NoAI('the DirectML packages could not be installed: disc full')
    with multiprocessing.Pool(2) as pool, changed(d, cards=vulkan):
        one, why, first = build(pool, ai=None); assert one == 1 and why is None and first
        for text, tried, more in (('disc full', 0, dict(find=no)), ('DirectML: ', 1, {}), ('came back damaged', 1, dict(ask=empty)), ('887A0005', 2, dict(ask=late)), ('returned damaged pictures', 2, dict(ask=lines))):
            passes, why, new = build(pool, **more); assert passes == 1 and text in why and '\n' not in why and new == first and len(tries) == tried, (text, passes, why, len(tries))
            assert 'Vulkan' not in why, why
        passes, why, new = build(pool, ask=twice, cards=(INTEL, ONE, TWO)); assert passes == 2 and why is None and len(tries) == 2 and set(new) > set(first), (passes, why, tries, sorted(new))
        # the other way is offered only where it can help, and a card named by --gpu stays with the Vulkan program
        with changed(d, cards=lambda *a: [(0, 'NVIDIA')], try_card=lambda *a: 'the test picture came back damaged'):
            for cards, more, offer in (((ONE,), dict(gpu=0, directml=False), True), ((INTEL,), {}, False)): passes, why, new = build(pool, cards=cards, **more); assert passes == 1 and new == first and not tries and why.startswith(dml.OFFER) == offer and 'came back damaged' in why, why

def test_quiet(tmp):
    """a process that hangs is stopped"""
    out = os.path.join(tmp, 'quiet'); os.makedirs(out); w = dml.Way(tmp, ONE, 1)
    def hang(cmd, state, **kw):
        while True: state()
    with changed(dml, QUIET=.05): code, text = w.ask(os.path.join(tmp, 'x'), tmp, out, types.SimpleNamespace(run=hang), lambda: None)
    assert code and 'no new picture' in text

# ---- with numpy
def play(b, x):
    """an ONNX file, step by step, in numpy: only what graph() writes"""
    nodes, tensors, i, o = read_onnx(b); assert list(x.shape) == i[1]; v = {k: np.frombuffer(q, '<f4').reshape(s) for k, (s, q) in tensors.items()}; v['rgb'] = x; v[''] = None
    for kind, into, out, more in nodes:
        a = [v[n] for n in into]
        if kind == 'Conv':
            g, s, k = more.get('group', 1), more.get('strides', [1, 1])[0], more['kernel_shape'][0]; pad = np.pad(a[0], ((0, 0), (0, 0), (1, 1), (1, 1)))
            see = np.lib.stride_tricks.sliding_window_view(pad, (k, k), axis=(2, 3))[0, :, ::s, ::s]; r = np.einsum('chwyx,cyx->chw', see, a[1][:, 0]) if g > 1 else np.einsum('chwyx,ncyx->nhw', see, a[1], optimize=True) + a[2][:, None, None]
            r = r[None]
        elif kind == 'PRelu': r = np.where(a[0] < 0, a[0] * a[1], a[0])
        elif kind == 'DepthToSpace': n, c, h, w = a[0].shape; r = a[0].reshape(n, c // 16, 4, 4, h, w).transpose(0, 1, 4, 2, 5, 3).reshape(n, c // 16, h * 4, w * 4)
        elif kind == 'Resize': r = a[0].repeat(4, axis=2).repeat(4, axis=3)
        elif kind == 'Add': r = a[0] + a[1]
        v[out] = r.astype(np.float32)
    assert list(v['result'].shape) == o[1]; return v['result']

def test_alpha():
    with changed(dml, np=np):
        assert (dml.alpha2(np.full((3, 5), 77, np.uint8)) == np.full((6, 10), 77)).all()
        a = np.array([[(x * x * 5 + y * 41 + x * y) % 256 for x in range(9)] for y in range(7)], np.uint8); got = dml.alpha2(a); assert got.shape == (14, 18) and got.dtype == np.uint8
        def one(line, i):                             # Keys' cubic with A = -0.75, in plain Python
            t = (i + .5) / 2 - .5; u = int(t // 1); r = 0
            for j in range(u - 1, u + 3): q = abs(t - j); r += line[min(max(j, 0), len(line) - 1)] * ((1.25 * q - 2.25) * q * q + 1 if q < 1 else ((-.75 * q + 3.75) * q - 6) * q + 3)
            return r
        rows = [[one([int(v) for v in r], i) for i in range(18)] for r in a]; want = [[min(max(one([r[x] for r in rows], i) + .5, 0), 255) for x in range(18)] for i in range(14)]
        assert all(abs(int(got[y, x]) - want[y][x]) < 1.01 for y in range(14) for x in range(18)) and sum(int(got[y, x]) != int(want[y][x]) for y in range(14) for x in range(18)) < 3

def test_engine(tmp):
    """tiles, graph and transparency together, on a small made-up model, against the picture made in one piece by levraigreg's reference"""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ci')); import reference
    data = made_up(SMALL); stem = pathlib.Path(tmp, 'small'); text = ['7767517', '0 0']
    for i, (n, c) in enumerate(SMALL): text += ['Convolution c%d 1 1 a b 0=%d 1=3 4=1 5=1 6=%d' % (i, n, n * c * 9)] + (['PReLU p%d 1 1 b a 0=%d' % (i, n)] if i < len(SMALL) - 1 else [])
    stem.with_suffix('.param').write_text('\n'.join(text) + '\n'); stem.with_suffix('.bin').write_bytes(data); m = dml.layers(data, SMALL); sizes = []
    def start(self, h, w): sizes.append((h, w)); b = dml.graph(self.model, h, w); return lambda x: play(b, x)
    src, dst = os.path.join(tmp, 'in'), os.path.join(tmp, 'out'); os.makedirs(src); os.makedirs(dst); want = {}
    with changed(dml, np=np), changed(dml.Engine, start=start):
        for name, w, h in (('small.png', 32, 32), ('wide.png', 401, 45), ('wide too.png', 401, 45)):
            y, x = np.indices((h, w)); f = np.stack(((x * 7 + y) % 256, (x + y * 3) % 256, 35 + 180 * ((x // 13 + y // 9) % 2), np.where(y < 9, 0, np.where(y > 30, 255, x % 256))), axis=2).astype(np.uint8)
            d.png(os.path.join(src, name), w, h, f.tobytes()); want[name] = reference.reference(f, stem)
        open(os.path.join(src, 'note.txt'), 'w').close(); dml.convert(dml.Engine(m, None), src, dst); assert sorted(os.listdir(dst)) == sorted(want) and sizes == [(52, 52), (65, 384)], sizes
        for name, q in want.items():
            W, H, c, b = d.read_png(os.path.join(dst, name)); off = np.abs(np.frombuffer(b, np.uint8).reshape(H, W, c).astype(int) - q); assert c == 4 and off.max() <= 1 and off[:, :, 3].max() == 0 and (off > 0).mean() < .001, (name, off.max(), (off > 0).mean())
            assert q[:, :, :3].std() > 20, 'the test picture says something'
        rgb = dml.Engine(m, None).upscale(np.frombuffer(bytes(range(48)) * 4, np.uint8).reshape(8, 8, 3)); assert rgb.shape == (16, 16, 4) and (rgb[:, :, 3] == 255).all()
        with changed(dml.Engine, start=lambda self, h, w: lambda x: np.full((1, 3, h * 2, w * 2), np.nan, np.float32)): assert 'not one' in fails(ValueError, dml.convert, dml.Engine(m, None), src, dst)

def test_command():
    r = subprocess.run([sys.executable, '-I', '-S', dml.__file__, '--run', 'none', '--models', 'none', '--adapter', '0:0', '.', '.'], capture_output=True, text=True)
    assert r.returncode == 1 and r.stderr.startswith('DirectML: ') and r.stderr.count('\n') == 1, r.stderr

if __name__ == '__main__':
    skipped = []
    with tempfile.TemporaryDirectory() as t:
        def go(f, *a): os.makedirs(os.path.join(t, f.__name__)); why = f(*(os.path.join(t, f.__name__),) * f.__code__.co_argcount); skipped.extend([f.__name__ + ' (%s)' % why] if why else [])
        for f in (test_graph, test_model, test_windows, test_png, test_choice, test_install, test_failure, test_quiet, test_command): go(f)
        for f in (test_alpha, test_engine):
            if np: go(f)
            else: skipped.append(f.__name__ + ' (no numpy in this Python)')
    print('dualpass_dml.py: OK' + (', SKIPPED: ' + ', '.join(skipped) if skipped else ', nothing skipped'))

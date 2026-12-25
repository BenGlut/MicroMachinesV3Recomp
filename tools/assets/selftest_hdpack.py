#!/usr/bin/env python3
"""selftest_hdpack.py: run mmv3_hdpack.py on a made-up texture (no game data) and check the pack it writes. Used by the kit tests.
With --ai it also downloads Real-ESRGAN and runs pass 2; a computer without a usable graphics card must fall back to pass 1."""
import os, random, re, struct, subprocess, sys, tempfile, zlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
import mmv3_hdpack as tool
cpp = os.path.join(here, '..', '..', 'mods', 'plugins', 'mmv3_hd_textures.cpp')                      # the launcher's copy of the version
if os.path.isfile(cpp):
    v = int(re.search(r'kToolVersion = (\d+)', open(cpp, encoding='utf-8').read()).group(1))
    assert v == tool.VERSION, 'kToolVersion (%d) and VERSION (%d) differ: the launcher would make the pack at every start' % (v, tool.VERSION)
planes = [bytearray([v]) * (128 * 128) for v in (107, 96, 80)]                                       # a flat colour that the model moved
tool.keep_colour(planes, 128, 0, 128, 128, tool.means([bytes([100]) * 1024] * 3, 32, 0, 32, 32, 16))
assert all(set(p) == {100} for p in planes), 'keep_colour does not give the average colour back'

# A graphics card that returns noise or stripes for a part of a picture: the picture must be refused, a good one kept.
rnd = random.Random(1); pad = 2 * tool.PAD; sw = sh = 32 + 2 * pad                                    # 16 x 16 texels, doubled, with the border
small = bytes(v for y in range(sh) for x in range(sw) for v in (60 + x * 2, 90 + y, 200 - x))
good = [bytearray(small[(y // 2 * sw + x // 2) * 3 + k] for y in range(sh * 2) for x in range(sw * 2)) for k in range(3)]
def spoil(value):
    bad = [bytearray(p) for p in good]
    for y in range(2 * pad, 2 * pad + 24):
        for x in range(2 * pad, 2 * (sw - pad)):
            for k in range(3): bad[k][y * sw * 2 + x] = value(bad[k][y * sw * 2 + x], y)
    return bad
look = lambda planes: tool.damaged(planes, sw * 2, (sw, sh, 3, small))
assert not look(good), 'a good picture is refused'
assert look(spoil(lambda v, y: rnd.randrange(256))), 'noise is not seen'
assert look(spoil(lambda v, y: 255 - 85 * (y % 4))), 'stripes are not seen'

def test_launcher(source, out, expected):
    # The launcher keeps stdin open until the user cancels. communicate() would
    # close it immediately, hiding a Windows hang when the pool starts.
    # Pin the interpreter to this process even if PATH contains another Python.
    with tempfile.TemporaryFile() as progress, subprocess.Popen(
        ['python3', '-I', '-B', os.path.join(here, 'mmv3_hdpack.py'), source,
         '--out', out, '--jobs', '2', '--launcher'],
        executable=sys.executable, stdin=subprocess.PIPE, stdout=progress,
    ) as proc:
        try:
            proc.wait(timeout=30)
        except subprocess.TimeoutExpired:
            proc.stdin.close()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
            raise AssertionError('HD pack generation stalled with launcher stdin open') from None
        assert proc.returncode == 0, 'launcher pack generation failed'
        progress.seek(0)
        lines = progress.read().splitlines()
        assert lines and lines[-1].startswith(b'@1.000 '), 'missing launcher completion'
    actual = os.path.join(out, 'mmv3-texture-replacements', os.path.basename(expected))
    with open(actual, 'rb') as result, open(expected, 'rb') as reference:
        assert result.read() == reference.read(), 'launcher and command-line textures differ'

with tempfile.TemporaryDirectory() as t:
    for d in ('MICRO', 'FRONTEND'): os.makedirs(os.path.join(t, 'MMV3', d))
    img = bytes((x * 7 + y * 3) & 255 for y in range(16) for x in range(8))                       # 16 x 16, 4 bits per pixel
    pal = struct.pack('<16H', *[0] + [0x8000 | k * 2114 for k in range(1, 16)])
    tim = struct.pack('<II', 0x10, 8) + struct.pack('<IHHHH', 44, 0, 480, 16, 1) + pal + struct.pack('<IHHHH', 12 + len(img), 640, 0, 4, 16) + img
    open(os.path.join(t, 'MMV3', 'FRONTEND', 'TEST.DAT'), 'wb').write(tim)
    out = os.path.join(t, 'pack')
    subprocess.run([sys.executable, os.path.join(here, 'mmv3_hdpack.py'), os.path.join(t, 'MMV3'), '--out', out, '--jobs', '2'] + sys.argv[1:], check=True)
    p = os.path.join(out, 'mmv3-texture-replacements', '%08x-index.png' % zlib.crc32(img)); b = open(p, 'rb').read()
    assert struct.unpack('>II', b[16:24]) == (64, 64), 'the picture is not 4 times larger'
    assert os.path.isfile(os.path.join(out, 'Hashes.ini')), 'Hashes.ini is missing'
    status = open(os.path.join(out, 'status.txt')).read().strip(); print(status)
    if '--ai' in sys.argv: assert 'pass 2 (AI)' in status or 'Real-ESRGAN failed' in status, 'Real-ESRGAN was not downloaded'
    else: test_launcher(os.path.join(t, 'MMV3'), os.path.join(t, 'launcher-pack'), p)
    # The launcher's pack used to be in the player's own folder: it leaves it, and a pack this tool did not make stays there.
    theirs = os.path.join(t, 'theirs'); os.makedirs(os.path.join(theirs, 'mmv3-texture-replacements')); open(os.path.join(theirs, 'Hashes.ini'), 'w').close()
    os.makedirs(os.path.join(out, 'replacements'))
    for old, new in ((out, 'moved-1'), (theirs, 'moved-2')):
        subprocess.run([sys.executable, os.path.join(here, 'mmv3_hdpack.py'), os.path.join(t, 'MMV3'), '--out', os.path.join(t, new), '--jobs', '2', '--moved-from', old], check=True, stdout=subprocess.DEVNULL)
        assert os.listdir(os.path.join(t, new, 'mmv3-texture-replacements')), 'the moved pack is empty'
    assert os.listdir(out) == ['replacements'], 'the old pack is still there: %r' % os.listdir(out)
    assert len(os.listdir(theirs)) == 2, "the player's own pack was touched"
print('mmv3_hdpack self test: OK')

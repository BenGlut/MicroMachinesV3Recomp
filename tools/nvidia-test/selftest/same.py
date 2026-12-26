"""same.py <test folder> <old> <new>: the report of a run with stand-in programs says what it must, and its check answers as the one of mmv3_hdpack.py"""
import getpass, os, re, sys, zipfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets'))
import mmv3_hdpack as tool
folder, how = sys.argv[1], dict(zip(('old', 'new'), sys.argv[2:])); z = zipfile.ZipFile(os.path.join(folder, 'SEND-THIS.zip')); text = z.read('report.txt').decode('utf-8-sig')
parts = dict(zip(('old', 'new'), re.split(r'== \w+ program', text)[1:])); pics = sorted(f for f in os.listdir(os.path.join(folder, 'pictures'))); names = [n.replace('\\', '/') for n in z.namelist()]
for k, part in parts.items():
    if how[k] == 'lost': assert part.count('CARD LOST') == 2 and 'lost twice' in part, part; continue
    assert part.count(' s  ') == len(pics) == 10, part
    assert ('200 good, 0 damaged, 0 missing' in part) == (how[k] == 'good'), part
    for f in pics:
        said = re.search(re.escape(f[:-4]) + r'\s+[\d.]+ s  (\w+)', part)[1]; w, h, c, s = tool.read_png(os.path.join(folder, 'pictures', f)); W, H, n, p = tool.read_png(os.path.join(folder, 'work', 'result', k, f))
        bad = tool.damaged([p[i::n] for i in range(3)], W, (w, h, c, s), 16 if min(w, h) > 32 else 0, [v > 0 for v in s[3::4]])
        assert said == ('DAMAGED' if bad else 'good') and bad == (how[k] == 'noise'), (k, f, said, bad)
        assert '%s/%s' % (k, f) in names, names
assert getpass.getuser().lower() not in text.lower() and not re.search(r'[A-Z]:\\', text), 'a name or a folder is in the report'
print('same answers as mmv3_hdpack.py, no name and no folder in the report:', how)

#!/usr/bin/env python3
"""compare.py PACKAGES MODELS WORK --on auto|nvidia|warp|cpu: the made-up pictures through dualpass_dml.py, against ci/reference.py. For a test machine only.
Limits: transparency the same, colours at most 2 levels away and 0.02 on average (those of levraigreg's kit).
auto: the first NVIDIA card, else warp. warp: DirectML on Microsoft Basic Render Driver. cpu: the same graph and packages on the processor, without DirectML.
Ends with 0 = same pictures, 1 = a fault, 3 = this adapter is not there or ONNX Runtime does not take it: nothing is proved."""
import argparse, os, sys, time
from pathlib import Path
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE)]
import dualpass as d, dualpass_dml as dml, pictures

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('packages'); p.add_argument('models'); p.add_argument('work'); p.add_argument('--on', choices=('auto', 'nvidia', 'warp', 'cpu'), default='auto'); a = p.parse_args()
    dml.load(a.packages); import reference; np = dml.np; card = None
    if a.on != 'cpu':
        cards = dml.adapters(); mine = dml.choose(cards) if a.on != 'warp' else None; card = mine[0] if mine else dml.software(cards) if a.on != 'nvidia' else None
        if not card: print('NOT PROVED: no such adapter. Windows names: %s' % ([c.name for c in cards] or 'none')); return 3
    print('on:', '%d %s' % (card.index, card.name) if card else 'the processor, without DirectML', flush=True)
    src, dst = os.path.join(a.work, 'in'), os.path.join(a.work, 'out-' + a.on); os.makedirs(src, exist_ok=True); os.makedirs(dst)
    for name, w, h, f in pictures.PICTURES: d.png(os.path.join(src, name + '.png'), w, h, pictures.draw(w, h, f))
    engine = dml.Engine(dml.model(a.models), card)
    try: engine.session(52, 52)                       # the size of the first picture with its edge
    except Exception as e:
        if a.on == 'cpu' or card.vendor == dml.NVIDIA: raise
        print('NOT PROVED: ONNX Runtime does not take the software adapter: ' + ' '.join(str(e).split())[:300]); return 3
    t = time.time(); dml.convert(engine, src, dst); print('ten pictures in %.1f s' % (time.time() - t), flush=True); bad = 0
    for name, *_ in pictures.PICTURES:
        w, h, _, b = d.read_png(os.path.join(src, name + '.png')); W, H, _, q = d.read_png(os.path.join(dst, name + '.png'))
        want = reference.reference(np.frombuffer(b, np.uint8).reshape(h, w, 4), Path(a.models) / (d.MODEL + '-x2')); off = np.abs(np.frombuffer(q, np.uint8).reshape(H, W, 4).astype(int) - want)
        ok = off[:, :, 3].max() == 0 and off[:, :, :3].max() <= 2 and off.mean() <= .02; bad += not ok
        print('%-16s %-5s colours: largest %d, average %.6f; transparency: largest %d' % (name, 'same' if ok else 'FAULT', off[:, :, :3].max(), off[:, :, :3].mean(), off[:, :, 3].max()), flush=True)
    return bool(bad)
if __name__ == '__main__': sys.exit(main())

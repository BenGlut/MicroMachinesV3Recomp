"""The model in plain numpy, on the whole picture at once: no ONNX, no DirectML, no Vulkan. For tests.

DirectML way: levraigreg. reference() and what it calls are their code, unchanged; only the reading of PNG files with Pillow was taken out."""
import numpy as np


def conv(x, kernel, bias):
    h, w, _ = x.shape
    padded = np.pad(x, ((1, 1), (1, 1), (0, 0)))
    patch = np.lib.stride_tricks.sliding_window_view(padded, (3, 3), axis=(0, 1))
    y = np.empty((h, w, bias.size), np.float32)
    mat = kernel.reshape(bias.size, -1).T
    for i in range(0, h, 16):
        z = patch[i:i+16].reshape(-1, mat.shape[0])
        out = y[i:i+16]
        out[:] = (z @ mat).reshape(out.shape) + bias
    return y


def interp(x, scale):
    for axis in (0, 1):
        x = x.swapaxes(0, axis)
        if scale == 2:
            # Two quarter-pixel phases. The row sums are 256.
            coefficients = [[-9, 67, 225, -27], [-27, 225, 67, -9]]
            a = np.pad(x, ((2, 2), (0, 0)), mode="edge")
            tmp = np.empty((len(x)*2, x.shape[1]), np.float64)
            for p, row in enumerate(coefficients):
                tmp[p::2] = sum(c*a[p+j:p+j+len(x)] for j, c in enumerate(row))/256
            x = tmp
        else:
            a = np.pad(x, ((1, 1), (0, 0), (0, 0)), mode="edge")
            x = (19*(a[1:-1:2]+a[2::2])-3*(a[:-2:2]+a[3::2]))/32
        x = x.swapaxes(0, axis)
    return x


def reference(frame, stem):
    h, w = frame.shape[:2]
    r = frame[:, :, :3].astype(np.float32) / 255
    ids = lambda n: np.abs(np.arange(-10, n+10))
    mirror = lambda n: np.minimum(ids(n), 2*n-2-ids(n))
    x = original = r[mirror(h)[:, None], mirror(w)]
    with stem.with_suffix(".bin").open("rb") as f:
        for line in stem.with_suffix(".param").read_text().splitlines()[2:]:
            tokens = line.split()
            if tokens[0] == "Convolution":
                attrs = dict(a.split("=") for a in tokens[6:])
                n = int(attrs["0"])
                if f.read(4).hex() != "476b3001":
                    raise ValueError("Bad NCNN layer tag")
                k = np.fromfile(f, "<f2", int(attrs["6"])).astype("f").reshape(n, -1, 3, 3)
                b = np.fromfile(f, "<f4", n)
                x = conv(x, k, b)
            elif tokens[0] == "PReLU":
                slope = np.fromfile(f, "<f4", x.shape[-1])
                x = np.where(x >= 0, x, slope*x)
        if f.read(1):
            raise ValueError("Incomplete model read")
    full = np.empty((x.shape[0]*4, x.shape[1]*4, 3), np.float32)
    for dy in range(4):
        for dx in range(4):
            full[dy::4, dx::4] = original + x[:, :, 4*dy+dx::16]
    rgb = interp(full, 0.5)[20:-20, 20:-20]*255
    alpha = interp(frame[:, :, 3].astype(float), 2)
    return np.floor(np.clip(np.dstack((rgb, alpha)), 0, 255)+0.5).astype(np.uint8)


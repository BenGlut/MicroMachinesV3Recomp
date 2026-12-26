// The check of tools/assets/mmv3_hdpack.py (damaged), for Windows without Python: does the picture look like the one it was made from?
using System; using System.Collections.Generic; using System.Drawing; using System.Drawing.Imaging; using System.Runtime.InteropServices;
public static class Check {
    static byte[] Read(string path, out int w, out int h) {
        using (var b = new Bitmap(path)) {
            w = b.Width; h = b.Height; var r = b.LockBits(new Rectangle(0, 0, w, h), ImageLockMode.ReadOnly, PixelFormat.Format32bppArgb);
            var p = new byte[w * h * 4]; for (int y = 0; y < h; y++) Marshal.Copy(new IntPtr(r.Scan0.ToInt64() + (long)y * r.Stride), p, y * w * 4, w * 4);
            b.UnlockBits(r); return p;
        }
    }
    // "good", "wrong size" or "DAMAGED", then the largest average difference in a square of 8 x 8 and of 16 x 16 pixels (limits 70 and 55)
    public static string Look(string source, string result) {
        const int pad = 16; int sw, sh, W, H; var s = Read(source, out sw, out sh); var p = Read(result, out W, out H);
        if (W != sw * 2 || H != sh * 2) return "wrong size " + W + "x" + H;
        double m8 = 0, m16 = 0; var large = new Dictionary<int, long[]>(); int edge = Math.Min(sw, sh) > 2 * pad ? pad : 0;
        for (int y0 = edge; y0 < sh - edge; y0 += 8) for (int x0 = edge; x0 < sw - edge; x0 += 8) {
            long err = 0; int n = 0;
            for (int y = y0; y < Math.Min(y0 + 8, sh - edge); y++) for (int x = x0; x < Math.Min(x0 + 8, sw - edge); x++) {
                int q = (y * sw + x) * 4; if (s[q + 3] == 0) continue; n++;
                for (int k = 0; k < 3; k++) for (int j = 0; j < 4; j++) err += Math.Abs(p[((y * 2 + j / 2) * W + x * 2 + j % 2) * 4 + k] - s[q + k]);
            }
            if (n >= 16) m8 = Math.Max(m8, err / (12.0 * n));
            int at = (y0 - edge) / 16 * 65536 + (x0 - edge) / 16; long[] e; if (!large.TryGetValue(at, out e)) large[at] = e = new long[2]; e[0] += err; e[1] += n;
        }
        foreach (var e in large.Values) if (e[1] >= 16) m16 = Math.Max(m16, e[0] / (12.0 * e[1]));
        return (m8 > 70 || m16 > 55 ? "DAMAGED" : "good") + string.Format(System.Globalization.CultureInfo.InvariantCulture, " ({0:0}, {1:0})", m8, m16);
    }
}

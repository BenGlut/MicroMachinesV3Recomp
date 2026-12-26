// Stands in for Real-ESRGAN on a machine without a graphics card: twice the size, as good, noise, or a lost card (words of the real program).
using System; using System.Drawing; using System.Drawing.Imaging;
public class Fake {
    public static int Main(string[] a) {
        string how = "MODE", from = "", to = "", card = "0"; for (int i = 0; i + 1 < a.Length; i++) { if (a[i] == "-i") from = a[i + 1]; if (a[i] == "-o") to = a[i + 1]; if (a[i] == "-g") card = a[i + 1]; }
        Console.Error.WriteLine("[0 Intel(R) UHD Graphics 770]  queueC=0[1]  queueG=0[1]  queueT=0[1]"); Console.Error.WriteLine("[1 NVIDIA GeForce RTX 0000]  queueC=2[8]  queueG=0[16]  queueT=1[2]");
        if (how == "lost" && card == "1") { Console.Error.WriteLine("vkWaitForFences failed -4"); System.Threading.Thread.Sleep(5000); return 0; }
        if (System.IO.Directory.Exists(from)) foreach (var f in System.IO.Directory.GetFiles(from)) Make(how, card, f, System.IO.Path.Combine(to, System.IO.Path.GetFileName(f)));
        else Make(how, card, from, to);
        return 0;
    }
    static void Make(string how, string card, string from, string to) {
        var r = new Random(1);
        using (var s = new Bitmap(from)) using (var b = new Bitmap(s.Width * 2, s.Height * 2, PixelFormat.Format32bppArgb)) {
            for (int y = 0; y < b.Height; y++) for (int x = 0; x < b.Width; x++) b.SetPixel(x, y, how == "noise" && card == "1" ? Color.FromArgb(255, r.Next(256), r.Next(256), r.Next(256)) : s.GetPixel(x / 2, y / 2));
            b.Save(to, ImageFormat.Png);
        }
    }
}

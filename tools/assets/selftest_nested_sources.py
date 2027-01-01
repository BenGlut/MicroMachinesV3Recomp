"""Synthetic nested-font/TIM discovery and legacy-upgrade coverage."""
from pathlib import Path
import struct,tempfile,unittest,zlib
import mmv3_dat as d,mmv3_gfx as g,mmv3_hdpack as h


def tim(value=0x11):
    palette=struct.pack('<16H',0,0x7fff,0x9234,*([0]*13))
    return struct.pack('<II',16,8)+struct.pack('<I4H',44,0,480,16,1)+palette+struct.pack('<I4H2B',14,832,55,1,1,value,0)


class NestedSources(unittest.TestCase):
    def source(self,root,entry):
        (root/'MICRO').mkdir();(root/'FRONTEND').mkdir()
        (root/'MICRO/PRESENT.DAT').write_bytes(d.build([entry]))
    def test_font_metadata_does_not_hide_nested_images(self):
        a,b=tim(),tim(0x22);block=b'font-metadata-not-a-TIM'+a+b
        entry=struct.pack('<I',len(block))+block
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);self.source(root,entry)
            self.assertEqual(len(list(g.iter_sources(str(root),nested=False))),0)
            found=list(g.iter_sources(str(root)));self.assertEqual(len(found),2)
            self.assertEqual({g.parse_tim(row[-1])['img']['data'] for row in found},{b'\x11\0',b'\x22\0'})
            self.assertEqual(h.collect(str(root),8),[])
            self.assertEqual({j['crc'] for j in h.collect(str(root),9)},{zlib.crc32(b'\x11\0'),zlib.crc32(b'\x22\0')})
    def test_direct_tim_chunk_remains_single(self):
        a=tim();entry=struct.pack('<I',len(a))+a
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);self.source(root,entry)
            self.assertEqual(len(list(g.iter_sources(str(root)))),1)
            self.assertEqual(len(list(g.iter_sources(str(root),nested=False))),1)
    def test_truncated_lookalike_is_not_an_image(self):
        block=b'font-metadata'+tim()[:-3];entry=struct.pack('<I',len(block))+block
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);self.source(root,entry)
            self.assertEqual(list(g.iter_sources(str(root))),[])

if __name__=='__main__':unittest.main()

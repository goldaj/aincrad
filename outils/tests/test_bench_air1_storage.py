"""Synthetic exact AIR1 transport tests, no real assets or Godot required."""
import gzip,json,pathlib,struct,sys,unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'plateau'))
import bench_air1_storage as m

def synthetic(parts):
 h={'format':'aincrad.recette-air/1','entries':{},'aliases':{}};payload=b''
 for n,raw in parts.items():
  k=m.sha(raw);x=gzip.compress(raw,9,mtime=0);h['aliases'][n]=k
  if k not in h['entries']:
   h['entries'][k]={'offset':len(payload),'bytes':len(x),'raw_bytes':len(raw),'sha256':m.sha(x)};payload+=x
 b=m.canonical(h);return b'AIR1'+struct.pack('<I',len(b))+b+payload
class Transport(unittest.TestCase):
 def setUp(self):
  self.a=synthetic({'one':b'{"v":3}'*500,'two':b'{"x":4}'*600});self.b=synthetic({'same':b'{"v":3}'*500,'other':b'{"z":9}'*300});self.files={n:m.parse_air(v) for n,v in [('a',self.a),('b',self.b)]}
 def test_roundtrip(self):
  for codec in ('gzip9','xz6','zstd9'):
   self.assertEqual(self.a,m.inverse(m.primary(self.a,codec),codec))
  self.assertEqual(self.a,m.independent_unpack(m.independent_pack(self.files['a'])))
 def test_solid_dedup(self):
  for raw in (False,True):
   for codec in ('zstd9','xz6'):
    b,_,n=m.solid_pack(self.files,codec,raw);self.assertEqual(n,3);self.assertEqual(m.solid_unpack(b),{'a':self.a,'b':self.b})
 def test_bad_original_sha(self):
  x=bytearray(self.a);x[-1]^=1
  with self.assertRaises((ValueError,EOFError,OSError,gzip.BadGzipFile)):m.parse_air(bytes(x))
 def test_bad_recovered_sha(self):
  f=self.files['a'];parts=f['raw'].copy();key=next(iter(parts));parts[key]=b'changed'
  with self.assertRaisesRegex(ValueError,'identity mismatch'):m.reconstruct(f['header'],parts)
 def test_heldout_training(self):
  samples=m.training_samples(self.files,'a',stride=1024,cap=2);self.assertTrue(samples);self.assertTrue(all(b'"x"' not in s for s in samples))
if __name__=='__main__':unittest.main()

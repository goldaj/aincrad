import pathlib,unittest,hashlib
from proposer_adresses_hors_cite import propose,CSV_SHA
P=pathlib.Path(__file__).parent
class T(unittest.TestCase):
 def setUp(self):self.b=(P.parent/'tests'/'inventaire_hors_cite_001'/'hors_cite_001.csv').read_bytes()
 def test_valid(self):
  d=propose(self.b,set(),set());self.assertEqual(d['candidate_count'],46);self.assertEqual(d['entries'][0]['proposed_key'],'b22468');self.assertEqual(d['entries'][0]['proposed_runtime_id'],422468);self.assertTrue(d['dry_run_only']);self.assertEqual(d['scope_other_statuses']['a_relever_composite'],2);self.assertEqual(d['scope_other_statuses']['a_relever_annexe_fanon'],3)
 def test_bad_csv(self):
  with self.assertRaisesRegex(ValueError,'CSV changed'):propose(self.b+b'\n')
 def test_overlap(self):
  with self.assertRaisesRegex(ValueError,'overlap'):propose(self.b,{'e22468'},set())
 def test_collision(self):
  with self.assertRaisesRegex(ValueError,'collision'):propose(self.b,set(),{422468})
 def test_no_false_verification(self):
  d=propose(self.b);self.assertFalse(d['cite_overlap_checked']);self.assertFalse(d['runtime_id_collision_checked'])
if __name__=='__main__':unittest.main()

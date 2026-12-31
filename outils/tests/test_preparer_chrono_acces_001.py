import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import preparer_chrono_acces_001 as p


class ChronoCopyTests(unittest.TestCase):
    def fixture(self):return '\n# separate\n'.join(a for a,_ in p.EDITS)
    def test_exact_reverse(self):
        x=self.fixture();y=p.transform(x);self.assertEqual(y.count('chrono_001("capture-written",nom)'),1);self.assertIn('if OS.get_cmdline_user_args().has("--chrono-001"):',y);self.assertIn('Time.get_ticks_usec()',y)
        z=y[:-len(p.HELPER)]
        for a,b in reversed(p.EDITS):z=z.replace(b,a)
        self.assertEqual(z,x)
    def test_missing_anchor(self):
        with self.assertRaisesRegex(ValueError,'missing/ambiguous'):p.transform(self.fixture().replace(p.EDITS[0][0],''))
    def test_duplicate_anchor(self):
        with self.assertRaisesRegex(ValueError,'missing/ambiguous'):p.transform(self.fixture()+p.EDITS[0][0])
    def test_already_instrumented(self):
        with self.assertRaisesRegex(ValueError,'already instrumented'):p.transform(p.transform(self.fixture()))

if __name__=='__main__':unittest.main()

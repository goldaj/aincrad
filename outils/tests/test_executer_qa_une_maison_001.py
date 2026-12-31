import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import unittest
from executer_qa_une_maison_001 import selection,PHASES
class Selection(unittest.TestCase):
 def setUp(self):self.plan={'cles':['e00010','l0000'],'phases':[{'cle':k,'phase':p} for k in ['e00010','l0000'] for p in PHASES]}
 def test_valid(self):self.assertEqual([x['cle'] for x in selection(self.plan,'l0000')],['l0000']*4)
 def test_missing(self):self.assertRaises(ValueError,selection,self.plan,'r1217')
 def test_duplicate(self):self.plan['phases'].append(self.plan['phases'][0]);self.assertRaises(ValueError,selection,self.plan,'e00010')
 def test_wrong_order(self):self.plan['phases'][0],self.plan['phases'][1]=self.plan['phases'][1],self.plan['phases'][0];self.assertRaises(ValueError,selection,self.plan,'e00010')
if __name__=='__main__':unittest.main(verbosity=2)

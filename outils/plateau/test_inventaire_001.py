import json
import hashlib
from collections import defaultdict
from pathlib import Path
import tempfile
import unittest
from inventaire_001 import (entrance_id, origin_digest, unique_lod0_match, load_registry, corresponding_entry, progress, plan_digest, QA_CHECKS, load_qa)


def plan(i,x,z):
    return {"format":"aincrad.interieur/1","id":i,"seuil":[x,z],"nom":"fixture"}


def row(x,z,model="Cite3_0"):
    g=[0.0]*16; g[3]=x; g[11]=z
    return model,"ville",tuple(g)


class Matching(unittest.TestCase):
    def test_rounding_across_cell_boundary(self):
        r=row(1.00001,-0.99999); buckets={('Cite3_0',1,-1):[r]}
        self.assertEqual(unique_lod0_match(buckets,'Cite3_0',.99999,-1.00001),r)
    def test_reject_ambiguous_or_far(self):
        r=row(1.001,2); q=row(1.002,2)
        with self.assertRaises(ValueError):unique_lod0_match({('Cite3_0',1,2):[r,q]},'Cite3_0',1,2)
        with self.assertRaises(ValueError):unique_lod0_match({('Cite3_0',1,2):[row(1.02,2)]},'Cite3_0',1,2)
    def test_stable_ids_and_order(self):
        self.assertEqual([entrance_id(i) for i in ('E00001','R0001','L0001')],[100001,200001,300001])
        rows=[{'origin':'R0001'},{'origin':'E00001'},{'origin':'L0001'}]
        self.assertEqual(origin_digest(rows),origin_digest(rows[::-1]))
        self.assertNotEqual(origin_digest(rows),origin_digest(rows[:-1]))
        with self.assertRaises(ValueError):origin_digest(rows+rows[:1])


class Registry(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.mon=self.root/'jeu/monde';self.mon.mkdir(parents=True)
        self.fr=self.mon/'interieurs_001_additions';self.fr.mkdir()
        (self.mon/'interieurs_001.json').write_text(json.dumps({'format':'aincrad.interieurs/1','lieux':{'horloger':plan(1010,10,20)}}))
    def tearDown(self):self.tmp.cleanup()
    def test_direct_and_wrapper_fragments(self):
        (self.fr/'e00001.json').write_text(json.dumps(plan(100001,1,2)))
        (self.fr/'b.json').write_text(json.dumps({'cle':'e00002','plan':plan(100002,3,4)}))
        (self.fr/'c.json').write_text(json.dumps({'format':'aincrad.interieurs/1','lieux':{'e00003':plan(100003,5,6)}}))
        seen,by_id,buckets,files=load_registry(self.root)
        self.assertEqual(len(seen),4);self.assertEqual(len(files),4)
        self.assertEqual(corresponding_entry('E00001',(1.0001,2),seen,by_id,buckets),'e00001')
        self.assertEqual(corresponding_entry('E03937',(10,20),seen,by_id,buckets),'horloger')
        self.assertIsNone(corresponding_entry('E00004',(100,100),seen,by_id,buckets))
        with self.assertRaises(ValueError):corresponding_entry('E00001',(0,0),seen,by_id,buckets)
        with self.assertRaises(ValueError):corresponding_entry('E00004',(1,2),seen,by_id,buckets)
    def test_duplicate_id(self):
        (self.fr/'a.json').write_text(json.dumps(plan(100001,1,2)))
        (self.fr/'b.json').write_text(json.dumps(plan(100001,3,4)))
        with self.assertRaises(ValueError):load_registry(self.root)
    def test_duplicate_threshold(self):
        (self.fr/'a.json').write_text(json.dumps(plan(100001,1,2)))
        (self.fr/'b.json').write_text(json.dumps(plan(100002,1.005,2)))
        seen,by_id,buckets,_=load_registry(self.root)
        with self.assertRaises(ValueError):corresponding_entry('E00001',(1,2),seen,by_id,buckets)
    def test_registry_unknown_schema(self):
        (self.fr/'a.json').write_text(json.dumps({'bad':1}))
        with self.assertRaises(ValueError):load_registry(self.root)


class Quality(unittest.TestCase):
    def test_present_is_not_validated(self):
        p=plan(100001,1,2)
        self.assertEqual(progress('E00001','a',p,'fragment:a.json',{})[:2],('fragment_present','a_controler'))
        self.assertEqual(progress('E00001','a',p,'registre',{})[:2],('a_controler','a_controler'))
        self.assertEqual(progress('E00001',None,None,'',{})[:2],('a_faire','non_commence'))
    def test_digest_and_explicit_complete_checks(self):
        p=plan(100001,1,2)
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);asset=root/'jeu/art/fixture.glb';asset.parent.mkdir(parents=True);asset.write_bytes(b'fixture')
            valid={'plan_sha256':plan_digest(p),'assets_sha256':{'jeu/art/fixture.glb':hashlib.sha256(asset.read_bytes()).hexdigest()},'checks':{k:True for k in QA_CHECKS},'preuve':'docs/essai.md#fixture'}
            self.assertEqual(progress('E00001','a',p,'fragment:a.json',{'E00001':valid},root)[:2],('qa_valide','qa_valide'))
            self.assertEqual(plan_digest(p),plan_digest(dict(reversed(list(p.items())))))
            asset.write_bytes(b'changed asset')
            self.assertEqual(progress('E00001','a',p,'fragment:a.json',{'E00001':valid},root)[:2],('fragment_present','a_controler'))
            asset.write_bytes(b'fixture')
            p['nom']='changed'
            self.assertEqual(progress('E00001','a',p,'fragment:a.json',{'E00001':valid},root)[:2],('fragment_present','a_controler'))
            valid['plan_sha256']=plan_digest(p);valid['checks']['carte']=False
            self.assertEqual(progress('E00001','a',p,'fragment:a.json',{'E00001':valid},root)[:2],('fragment_present','a_controler'))
    def test_ledger_requires_schema(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'qa.json';self.assertEqual(load_qa(p),{})
            p.write_text(json.dumps({'format':'wrong'}))
            with self.assertRaises(ValueError):load_qa(p)

if __name__=='__main__':unittest.main()

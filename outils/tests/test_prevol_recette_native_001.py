import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import prevol_recette_native_001 as pre

class Preflight(unittest.TestCase):
    def test_rectangle(self):
        self.assertTrue(pre.rectangle_clip((-2.6,-5.72),(-2.21,-5.59),-2.53,2.53,-8.31,-5.69))
        self.assertFalse(pre.rectangle_clip((-2.6,-5.69),(-2.21,-5.69),-2.53,2.53,-8.31,-5.69))
        self.assertTrue(pre.rectangle_clip((0,0),(0,0),-1,1,-1,1))
        self.assertFalse(pre.rectangle_clip((1,0),(1,0),-1,1,-1,1))

    def test_reversed_explicit(self):
        plan={'volees':[[2,0,-7,-2,4,-7,1.56]]}
        r=[(2.72,-7,0),(2,-7,0),(-2,-7,4),(-2.72,-7,4)]
        d=pre.strict_flights(plan,r)
        self.assertEqual(d['violations'],[])
        self.assertEqual(d['height_transitions'],[1])
        self.assertEqual(d['explicit_approach'][0][0]['kind'],'lower')
        self.assertEqual(d['explicit_approach'][2][0]['kind'],'upper')
        self.assertTrue(pre.strict_flights(plan,[(2.72,-6.8,0),(2,-7,0)])['violations'])
        self.assertTrue(pre.strict_flights(plan,[(2.72,-7,0),(-2,-7,4)])['violations'])

    def test_capsule_upper_not_exempt(self):
        strict={'explicit_approach':{0:[{'kind':'lower'}],2:[{'kind':'upper'}]}}
        fake={'edges':[{'index':i,'measure':'within_capsule_radius'} for i in [0,2]],'station_results':{'repere':{'measure':'within_capsule_radius'}}}
        s=pre.capsule_summary(fake,[None]*4,strict)
        self.assertEqual(s['lower_approach_hits'],[0]);self.assertEqual(s['other_horizontal_hits'],[2]);self.assertEqual(s['station_hits'],['repere'])

    def test_safe_paths(self):
        with tempfile.TemporaryDirectory() as t:
            r=Path(t)/'stage';f=r/'jeu/monde/interieurs_001_additions/e00001.json';f.parent.mkdir(parents=True)
            plan={'format':'aincrad.interieur/1','id':100001,'parcours':[[]],'stations':[[]],'murs':[[]],'pieces':[[]],'volees':[[]],'series':{'m':[]},'vues':{'v':[]}}
            f.write_bytes((json.dumps(plan)+'\n').encode())
            for k,v in [('jeu/art/interieurs_001/e00001.glb',b'x'),('outils/plateau/interieur_e00001.py',b'pass\n'),('sources/plateau/E00001.blend',b'x')]:
                file=r/k;file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(v)
            self.assertEqual(pre.paths(r,'e00001')[1]['id'],100001)
            with self.assertRaises(ValueError):pre.paths(r,'../evil')
            with self.assertRaises(ValueError):pre.unique_output(r,r/'forbidden')
            out=pre.unique_output(r,Path(t)/'out');self.assertTrue(out.is_dir())
            with self.assertRaises(ValueError):pre.unique_output(r,out)
            f.write_bytes((json.dumps(plan)+'\r\n').encode())
            with self.assertRaises(ValueError):pre.paths(r,'e00001')

    def test_hash_identity(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'report.json';pre.write(p,{'asset_sha256':'abc','plan_sha256':'def'})
            self.assertEqual(pre.check_json_file(p,'abc','def')['plan_sha256'],'def')
            with self.assertRaises(ValueError):pre.check_json_file(p,'abc','different')

    def test_explicit_camera_focus(self):
        class GLB:
            meshes={'Appuis_0':{},'Pans_0':{},'SerieTable_0':{}}
        plan={'series':{'SerieTable_0':[[0,0,0,0],[4,0,0,0]]},'vues':{'vue':[0,1.3,1,3.8,0.8,0,60,1]}}
        r=pre.camera_contract(plan,GLB(),{'vue':'SerieTable_0'},set())
        self.assertEqual(r['views'][0]['focus_ids'],['SerieTable_0#1'])
        self.assertEqual(pre.camera_contract(plan,GLB(),{'vue':None},set())['views'][0]['focus_ids'],[])
        for f in ({},{'vue':'inconnu'}):
            with self.assertRaises(ValueError):pre.camera_contract(plan,GLB(),f,set())

    def test_posed_bounds(self):
        class GLB:
            meshes={'SerieT':{'primitives':[{'attributes':{'POSITION':0}}]}}
            def accessor(self,index,flag):return [(x,y,z) for x in (-1,1) for y in (0,1) for z in (-.5,.5)]
        # A ninety-degree rotation swaps footprint width/depth.
        plan={'series':{'SerieT':[[4,2,7,1.5707963267948966]]},'murs':[[4,7,1,2,2,1]]}
        self.assertTrue(pre.posed_bounds(plan,GLB(),set())[0]['unique'])
        plan['murs'].append(plan['murs'][0][:]);self.assertFalse(pre.posed_bounds(plan,GLB(),set())[0]['unique'])
        plan['murs']=[[4,7,4,4,2,2]];self.assertFalse(pre.posed_bounds(plan,GLB(),set())[0]['unique'])

    def test_domain_l_r(self):
        with tempfile.TemporaryDirectory() as t:
            r=Path(t)/'stage'
            for k,ident in [('l0001',300001),('r1217',201217)]:
                plan={'format':'aincrad.interieur/1','id':ident,'parcours':[[]],'stations':[[]],'murs':[[]],'pieces':[[]],'volees':[[]],'series':{'m':[]},'vues':{'v':[]}}
                for name,data in [(f'jeu/monde/interieurs_001_additions/{k}.json',(json.dumps(plan)+'\n').encode()),(f'jeu/art/interieurs_001/{k}.glb',b'x'),(f'outils/plateau/interieur_{k}.py',b'pass\n'),(f'sources/plateau/{k.upper()}.blend',b'x')]:
                    f=r/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data)
                self.assertEqual(pre.paths(r,k)[1]['id'],ident)
                f=r/f'jeu/monde/interieurs_001_additions/{k}.json'; plan['id']=100001;f.write_bytes((json.dumps(plan)+'\n').encode())
                with self.assertRaises(ValueError):pre.paths(r,k)

if __name__=='__main__':unittest.main()

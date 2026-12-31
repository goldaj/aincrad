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


class OptionalAdvisory(unittest.TestCase):
    def make_doc(self):
        return {'scene':0,'scenes':[{'nodes':[0,1]}], 'nodes':[{'mesh':0},{'mesh':1}],
                'meshes':[{'name':'Appuis_0','primitives':[{}]},{'name':'SerieT_0','primitives':[{}]}]}

    def test_identity_guard(self):
        from types import SimpleNamespace
        from copy import deepcopy
        d=self.make_doc()
        pre.identity_meshes(SimpleNamespace(document=d),['Appuis_0','SerieT_0'])
        d['nodes'][1].update(translation=[0,0,0],rotation=[0,0,0,1],scale=[1,1,1])
        pre.identity_meshes(SimpleNamespace(document=d),['SerieT_0'])
        for mutate in (lambda x:x['nodes'][1].update(translation=[0,0,.001]),
                       lambda x:x['nodes'][1].update(matrix=[1]*16),
                       lambda x:x['nodes'][0].update(children=[1]),
                       lambda x:x['nodes'].append({'mesh':1}),
                       lambda x:x['scenes'][0]['nodes'].append(1),
                       lambda x:x['scenes'][0]['nodes'].remove(1),
                       lambda x:x.update(animations=[{}]),
                       lambda x:x['nodes'][1].update(extensions={'a':{}}),
                       lambda x:x['meshes'][1]['primitives'][0].update(targets=[{}])):
            bad=deepcopy(self.make_doc());mutate(bad)
            with self.assertRaises(ValueError):pre.identity_meshes(SimpleNamespace(document=bad),['SerieT_0'])
        with self.assertRaises(ValueError):pre.identity_meshes(SimpleNamespace(document=d),['unknown'])

    def test_feet_all_levels_no_bypass_and_report_validation(self):
        from types import SimpleNamespace
        p={'series':{},'vues':{'sol':[0,1.67,0,1,1,0,60,0],'haut':[1,4.67,2,2,4,2,60,1]}}
        c=pre.view_feet_contract(p,SimpleNamespace(document=self.make_doc()))
        self.assertEqual([x['id'] for x in c['views']],['haut','sol'])
        self.assertEqual(c['views'][0]['eye'],(1.,4.67,2.))
        r={'schema':'view-feet-diagnostic/1','asset_sha256':'abc','contract_sha256':'def',
           'parameters':pre.FOOT_PARAMETERS.copy(),'collision_meshes':['Appuis_0'],'views':
           {'haut':{'eye':[1,4.67,2],'warnings':['eye_height_mismatch']},'sol':{'eye':[0,1.67,0],'warnings':[]}},
            'warning_views':['haut'],'limitation':'advisory'}
        out=pre.view_feet_summary(r,c,'def','abc')
        self.assertEqual(out['warning_count'],1);self.assertEqual(out['warning_views'],['haut'])
        from copy import deepcopy
        for mutate in (lambda x:x.update(asset_sha256='wrong'),lambda x:x.update(contract_sha256='wrong'),
                       lambda x:x['views'].pop('haut'),lambda x:x['views']['haut'].update(eye=[1,6,2]),
                       lambda x:x.update(warning_views=[]),lambda x:x['parameters'].update(radius=.22)):
            bad=deepcopy(r);mutate(bad)
            with self.assertRaises(ValueError):pre.view_feet_summary(bad,c,'def','abc')

    def test_coplanar_summary_identity_and_counts(self):
        from copy import deepcopy
        r={'schema':'coplanar-axis-probe/1','glb_sha256':'abc','parameters':pre.COPLANAR_PARAMETERS.copy(),
           'meshes':{'SerieT_0':{'warnings':[{'area_m2':.1,'same_facing':True},{'area_m2':.2,'same_facing':False}],
                                  'warning_count':2,'positive_area_sum_m2_nonunion':.3}}}
        x=pre.coplanar_summary(r,['SerieT_0'],'abc')
        self.assertEqual(x['same_facing_pairs'],1);self.assertEqual(x['meshes']['SerieT_0']['opposite_facing_pairs'],1)
        for mutate in (lambda x:x.update(glb_sha256='wrong'),lambda x:x['parameters'].update(max_pairs=1),
                       lambda x:x['meshes']['SerieT_0'].update(warning_count=0),
                       lambda x:x['meshes']['SerieT_0'].update(positive_area_sum_m2_nonunion=.1),
                       lambda x:x['meshes']['SerieT_0']['warnings'][0].update(area_m2=float('nan'))):
            bad=deepcopy(r);mutate(bad)
            with self.assertRaises(ValueError):pre.coplanar_summary(bad,['SerieT_0'],'abc')
        with self.assertRaises(ValueError):pre.coplanar_summary(r,['missing'],'abc')

    def test_optional_missing_tool_and_default_parity(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as t:
            out=Path(t);states={'existing':{'flagged':False}};commands={};tools={}
            pre.optional_advisories(SimpleNamespace(),out,{},None,{},'abc',out,tools,states,commands)
            self.assertEqual(states,{'existing':{'flagged':False}});self.assertEqual(commands,{})
            self.assertEqual(tools,{})
            pre.optional_advisories(SimpleNamespace(foot_diagnostic=True,coplanar_mesh=['mesh']),out,{},None,{},'abc',out,tools,states,commands)
            for name in ('view-feet','coplanar'):
                self.assertEqual(states[name]['status'],'unavailable');self.assertIsNone(states[name]['flagged'])
            self.assertEqual(states['existing'],{'flagged':False});self.assertEqual(commands,{})

    def test_dependency_changes_before_and_during_optional(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as t:
            out=Path(t);tool=out/'tool';tool.mkdir()
            names=['view_feet_diagnostic.py','mesh_support_gap.py','capsule_route.py','scene_assets.py','mesh_intersections.py','interior_audit.py']
            for name in names:(tool/name).write_text('pass\n')
            tools={'capsule_route.py':pre.sha(tool/'capsule_route.py')}
            args=SimpleNamespace(foot_diagnostic=True,coplanar_mesh=None)
            p={'series':{},'vues':{'eye':[0,1.67,0,1,1,0,60,0]}}
            glb=SimpleNamespace(document=self.make_doc())
            (tool/'capsule_route.py').write_text('changed\n')
            states={};commands={}
            with patch.object(pre,'run_tool') as run:
                pre.optional_advisories(args,tool,p,glb,{'glb':out/'unused.glb'},'abc',out,tools,states,commands)
                run.assert_not_called()
            self.assertEqual(states['view-feet']['status'],'unavailable')
            self.assertIn('changed before',states['view-feet']['reason'])
            self.assertIsNone(states['view-feet']['flagged'])
            tools={'capsule_route.py':pre.sha(tool/'capsule_route.py')}
            def mutate(*a,**kw):
                (tool/'capsule_route.py').write_text('changed after\n');return {'returncode':0}
            states={};commands={}
            with patch.object(pre,'run_tool',side_effect=mutate):
                pre.optional_advisories(args,tool,p,glb,{'glb':out/'unused.glb'},'abc',out,tools,states,commands)
            self.assertEqual(states['view-feet']['status'],'unavailable')
            self.assertIn('changed during',states['view-feet']['reason'])
            self.assertIsNone(states['view-feet']['flagged'])
            self.assertNotIn('warning_count',states['view-feet'])

    def test_actual_toolkit_cli_optional(self):
        # Optional integration fixture, explicit dependency snapshot only.
        import os,struct
        from types import SimpleNamespace
        root=os.getenv('AINCRAD_TEST_TOOLKIT')
        if not root:self.skipTest('Set AINCRAD_TEST_TOOLKIT to pinned toolkit checkout')
        tool=Path(root)/'tools/game-development/scene-3d'
        sys.path.insert(0,str(tool))
        from interior_audit import GLB
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);path=root/'synthetic.glb'
            floor=[(-2,0,-2),(2,0,-2),(2,0,2),(-2,0,-2),(2,0,2),(-2,0,2)]
            coincident=[(0,0,0),(1,0,0),(0,1,0),(.25,.25,0),(.75,.25,0),(.25,.75,0)]
            data=b'';doc=self.make_doc();doc.update(asset={'version':'2.0'},bufferViews=[],accessors=[])
            for i,pts in enumerate([floor,coincident]):
                raw=b''.join(struct.pack('<3f',*p) for p in pts)
                doc['bufferViews'].append({'buffer':0,'byteOffset':len(data),'byteLength':len(raw)});data+=raw
                doc['accessors'].append({'bufferView':i,'count':len(pts),'type':'VEC3','componentType':5126})
                doc['meshes'][i]['primitives']=[{'attributes':{'POSITION':i}}]
            doc['buffers']=[{'byteLength':len(data)}];raw=json.dumps(doc).encode();raw+=b' '*(-len(raw)%4)
            path.write_bytes(struct.pack('<4sIIII',b'glTF',2,28+len(raw)+len(data),len(raw),0x4E4F534A)+raw+struct.pack('<I4s',len(data),b'BIN\0')+data)
            g=GLB(path);h=pre.sha(path)
            p={'series':{'SerieT_0':[[1,0,3,1.2]]},'vues':{'clear':[0,1.67,0,1,1,0,60,0],'low':[0,1.2,0,1,1,0,60,1]}}
            states={};commands={};tools={}
            pre.optional_advisories(SimpleNamespace(foot_diagnostic=True,coplanar_mesh=['SerieT_0']),tool,p,g,{'glb':path},h,root,tools,states,commands)
            self.assertEqual(pre.sha(path),h)
            self.assertEqual(states['view-feet']['status'],'completed',states['view-feet'])
            self.assertEqual(states['view-feet']['warning_views'],['low'])
            self.assertEqual(states['coplanar']['status'],'completed',states['coplanar'])
            self.assertEqual(states['coplanar']['same_facing_pairs'],1)
            self.assertIsNone(states['view-feet']['flagged']);self.assertIsNone(states['coplanar']['flagged'])
            for name in ('view-feet','coplanar'):
                self.assertEqual(commands[name]['returncode'],0)
                self.assertTrue((root/f'{name}.json').is_file())
            self.assertEqual(set(['view_feet_diagnostic.py','mesh_support_gap.py','coplanar_axis_probe.py'])&set(tools),
                             {'view_feet_diagnostic.py','mesh_support_gap.py','coplanar_axis_probe.py'})

if __name__=='__main__':unittest.main()

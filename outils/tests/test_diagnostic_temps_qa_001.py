import datetime as dt
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import diagnostic_temps_qa_001 as d


class TimingTests(unittest.TestCase):
    def setUp(self):
        x=tempfile.TemporaryDirectory();self.addCleanup(x.cleanup);self.p=Path(x.name);self.key='e00001';self.commit='a'*40
        self.start=1700000000;self.phases=[]
        def iso(t):return dt.datetime.fromtimestamp(t,dt.timezone.utc).isoformat()
        for i,name in enumerate(('geometrie','marche','jour','soir')):
            folder=self.p/self.key/name;folder.mkdir(parents=True);(folder/'sortie.log').write_bytes(b'synthetic footer');(folder/'erreurs.log').write_bytes(b'')
            logs={n:d.sha(folder/n) for n in ('sortie.log','erreurs.log')};images={};proofs=logs.copy();a=self.start+i*20
            if i>=2:
                c=folder/'captures';c.mkdir();f=c/'2-e00001-rue.png';f.write_bytes(b'fake synthetic bytes');os.utime(f,(a+3,a+3));images[f.name]={'sha256':d.sha(f),'octets':f.stat().st_size};proofs['captures/'+f.name]=d.sha(f)
            self.phases.append({'cle':self.key,'phase':name,'statut':'technique_ok','controles':1,'ecarts':0,'images':images,'preuves':logs,'recu':{'debut':iso(a),'fin':iso(a+10),'duree_s':10.,'commit':self.commit,'code':0,'empreintes_verifiees':True,'preuves':proofs}})
        self.report={'commit':self.commit,'provenance_verifiee':True,'maisons':{self.key:{'phases':self.phases,'controles':4,'images':2}}};(self.p/'plan.json').write_text(json.dumps({'commit':self.commit}),encoding='utf8')
    def audit(self):
        (self.p/'rapport.json').write_text(json.dumps(self.report),encoding='utf8');return d.audit(self.p)
    def test_exact_native_timing(self):
        x=self.audit();self.assertEqual((x['engine_seconds'],x['graphics_seconds'],x['native_phase_wall_seconds']),(40,20,70));self.assertEqual(x['phases'][2]['observational_capture_mtime']['before_first_png_s'],3);self.assertFalse(x['validation_artistique'])
    def test_touched_mtime_discarded_not_evidence(self):
        p=self.p/self.key/'jour/captures/2-e00001-rue.png';os.utime(p,(1,1));x=self.audit();self.assertIsNone(x['phases'][2]['observational_capture_mtime']);self.assertIn('mtime_unusable',x['phases'][2])
    def test_wrong_commit(self):
        self.phases[1]['recu']['commit']='b'*40
        with self.assertRaisesRegex(ValueError,'receipt mismatch'):self.audit()
    def test_modified_capture(self):
        (self.p/self.key/'jour/captures/2-e00001-rue.png').write_bytes(b'modified')
        with self.assertRaisesRegex(ValueError,'SHA mismatch'):self.audit()
    def test_repeated_phase(self):
        self.phases[-1]['phase']='jour'
        with self.assertRaisesRegex(ValueError,'four phases'):self.audit()
    def test_unsafe_extra_proof(self):
        self.phases[0]['recu']['preuves']['../outside']='0'*64
        with self.assertRaisesRegex(ValueError,'scope'):self.audit()
    def test_duration_mismatch(self):
        self.phases[1]['recu']['duree_s']=3.
        with self.assertRaisesRegex(ValueError,'clock divergence'):self.audit()
    def test_missing_image(self):
        (self.p/self.key/'jour/captures/2-e00001-rue.png').unlink()
        with self.assertRaisesRegex(ValueError,'roster mismatch'):self.audit()

if __name__=='__main__':unittest.main()

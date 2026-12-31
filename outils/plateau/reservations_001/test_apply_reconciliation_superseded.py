import copy,unittest
from apply_reconciliation_superseded import apply_reviewed_superseded
from test_reconcile_superseded_known_candidate import Fixture,K,OTHER,SOURCE
from test_apply_reconciliation import RaceWriter,DriftBeforeCAS,run,raw
from reservations import Git as WriteGit
from snapshot_exclusions import sha
from reconcile_known_candidate import canonical

def apply(f,d=None,writer=None,confirm=True,proposal_sha=None,refs_sha=None):
    if d is None:d=f.propose()
    data=raw(d)
    return apply_reviewed_superseded(f.audit,writer or f.writer,data,proposal_sha or sha(data),K,f.reg,f.main,f.old,f.new,SOURCE,refs_sha or d["refs_sha256"],f.inventory,f.expected,confirm)

class RefusalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f=Fixture();cls.d=cls.f.propose()
    @classmethod
    def tearDownClass(cls):cls.f.close()
    def test_01_explicit_confirmation(self):
        for x in (False,1,None):
            with self.assertRaisesRegex(ValueError,"explicit"):apply(self.f,self.d,confirm=x)
    def test_02_wrong_sha(self):
        with self.assertRaisesRegex(ValueError,"SHA mismatch"):apply(self.f,self.d,proposal_sha="0"*64)
    def test_03_typed_tamper(self):
        d=copy.deepcopy(self.d);d["proposed_registry"]["entries"][OTHER]["history"][0]["utc_ns"]=1000.0
        with self.assertRaisesRegex(ValueError,"altered"):apply(self.f,d)
        d=copy.deepcopy(self.d);d["dry_run_only"]=1
        with self.assertRaisesRegex(ValueError,"invalid approved proposal"):apply(self.f,d)
        d=copy.deepcopy(self.d);d["event"]["nonce"]=int("1"*32);d["proposed_registry"]["entries"][K]["history"][-1]=d["event"]
        with self.assertRaisesRegex(ValueError,"invalid approved event"):apply(self.f,d)
    def test_04_chain_and_target_tamper(self):
        d=copy.deepcopy(self.d);d["event"]["chain"][0]["changed"][0]["path"]="README.md";d["proposed_registry"]["entries"][K]["history"][-1]=d["event"]
        with self.assertRaisesRegex(ValueError,"facts differ"):apply(self.f,d)
        d=copy.deepcopy(self.d);d["proposed_registry"]["entries"][K]["history"][0]["pin"]="0"*40
        with self.assertRaisesRegex(ValueError,"altered"):apply(self.f,d)
    def test_05_stale_refs(self):
        f=self.f
        run(f.repo,"push","origin",f.main+":refs/heads/drift")
        try:
            with self.assertRaisesRegex(ValueError,"stale"):apply(f,self.d)
        finally:run(f.repo,"push","origin","--delete","drift")
    def test_06_bad_local_commit(self):
        class BadWriter(WriteGit):
            def make(self,parent,d):return super().make(None,d)
        with self.assertRaisesRegex(ValueError,"wrong parent"):apply(self.f,self.d,writer=BadWriter(self.f.repo))
    def test_07_drift_before_CAS(self):
        with self.assertRaisesRegex(ValueError,"drift before CAS"):apply(self.f,self.d,writer=DriftBeforeCAS(self.f))
        run(self.f.repo,"push","origin","--delete","drift-before-cas")
        self.assertEqual(self.f.writer.read(),(self.f.reg,self.f.seed))
    def test_08_success(self):
        f=self.f;r=apply(f,self.d);self.assertEqual(r["status"],"verified");self.assertIs(r["only_registry_ref_changed"],True);self.assertIs(r["retry_authorized"],False)
        tip,d=f.writer.read();self.assertEqual(tip,r["commit"]);self.assertEqual(run(f.repo,"rev-parse",tip+"^"),f.reg)
        self.assertEqual(canonical(d),canonical(self.d["proposed_registry"]))
        self.assertEqual(d["entries"][OTHER],f.seed["entries"][OTHER])
        with self.assertRaisesRegex(ValueError,"stale"):apply(f,self.d)

class RaceTests(unittest.TestCase):
    def single(self,mode):
        f=Fixture()
        try:
            d=f.propose();w=RaceWriter(f,mode)
            if mode=="before":
                with self.assertRaisesRegex(ValueError,"no retry"):apply(f,d,w)
                self.assertEqual(f.writer.read()[1]["entries"][K]["status"],"known_candidate")
                return
            result=apply(f,d,w)
            self.assertTrue(result["applied_registry_verified"]);self.assertFalse(result["retry_authorized"])
            self.assertEqual(canonical(f.writer.read()[1]["entries"][K]),canonical(d["proposed_registry"]["entries"][K]))
            if mode=="other_ref":
                self.assertEqual(result["status"],"verified_registry_but_other_refs_changed");self.assertFalse(result["only_registry_ref_changed"])
            elif mode=="descendant":
                self.assertTrue(result["transport_recovered"]);self.assertTrue(result["descendant_observed"]);self.assertTrue(result["only_registry_ref_changed"])
            else:self.assertFalse(result["descendant_observed"]);self.assertTrue(result["transport_recovered"])
        finally:f.close()
    def test_ambiguous_descendant(self):self.single("descendant")
    def test_ambiguous_same(self):self.single("same")
    def test_concurrent_registry_refused(self):self.single("before")
    def test_other_ref_drift(self):self.single("other_ref")
class CliOutputTests(unittest.TestCase):
    def run_cli(self,out,apply_result=None):
        import pathlib,tempfile,sys
        from unittest.mock import patch
        import apply_reconciliation_superseded as mod
        with tempfile.TemporaryDirectory() as t:
            proposal=pathlib.Path(t)/"proposal.json";proposal.write_bytes(b"synthetic mocked input")
            argv=["apply","--repo",t,"--key","e00001","--registry","1"*40,"--main","2"*40,"--old","3"*40,"--new","4"*40,"--source-ref","refs/heads/synthetic","--expected-proposal-sha256","1"*64,"--expected-refs-sha256","2"*64,"--inventory-csv",str(proposal),"--inventory-summary",str(proposal),"--proposal",str(proposal),"--out",str(out),"--confirm-coordinator-apply"]
            for k in mod.EXPECTED_KEYS:argv.extend(["--"+k.replace("_","-"),"3"*64])
            with patch.object(sys,"argv",argv),patch.object(mod,"AuditGit"),patch.object(mod,"WriteGit"),patch.object(mod,"external_output",return_value=out),patch.object(mod,"inventory_proof"),patch.object(mod,"apply_reviewed_superseded",return_value=apply_result) as apply_mock:
                if apply_result is None:
                    with self.assertRaises(SystemExit) as ex:mod.main()
                    self.assertEqual(ex.exception.code,2);apply_mock.assert_not_called()
                else:
                    self.assertEqual(mod.main(),3);apply_mock.assert_called_once()
    def test_missing_parent_and_existing_output_refuse_before_apply(self):
        import pathlib,tempfile
        with tempfile.TemporaryDirectory() as t:
            root=pathlib.Path(t)
            self.run_cli(root/"absent"/"receipt.json")
            existing=root/"existing.json";existing.write_text("unchanged",encoding="utf8")
            self.run_cli(existing);self.assertEqual(existing.read_text(encoding="utf8"),"unchanged")
    def test_drift_result_exclusive_receipt_and_exit3(self):
        import pathlib,tempfile,json
        with tempfile.TemporaryDirectory() as t:
            out=pathlib.Path(t)/"receipt.json"
            result={"applied_registry_verified":True,"only_registry_ref_changed":False,"status":"verified_registry_but_other_refs_changed","retry_authorized":False}
            self.run_cli(out,result)
            self.assertEqual(json.loads(out.read_bytes()),result)
if __name__=="__main__":unittest.main()

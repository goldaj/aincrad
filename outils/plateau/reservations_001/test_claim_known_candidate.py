import copy,json,pathlib,struct,subprocess,tempfile,unittest
from claim_known_candidate import plan_claim,apply_claim,parse,sha,STATIC,QA_PATH,FRAG,REF,external_output
from snapshot_exclusions import Git as AuditGit
from reservations import Git as WriteGit
from test_apply_reconciliation import run,raw,RaceWriter,DriftBeforeCAS
P=pathlib.Path
K="e00001";OTHER="e00002";SOURCE="refs/heads/generic-historical"
class Fixture:
    def __init__(self):
        self.tmp=tempfile.TemporaryDirectory()
        base=P(self.tmp.name);self.bare=base/"remote.git";self.bare.mkdir();run(self.bare,"init","--bare")
        self.repo=base/"work";self.repo.mkdir();run(self.repo,"init","-b","main")
        run(self.repo,"config","user.name","Synthetic Coordinator");run(self.repo,"config","user.email","coordinator@example.invalid");run(self.repo,"remote","add","origin",str(self.bare))
        def put(path,data):
            q=self.repo/path;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
        for path in STATIC:put(path,b"synthetic baseline")
        for path in ("jeu/monde/interieurs_001.json","jeu/monde/interieurs_001_adresses.json"):put(path,raw({"lieux":{}}))
        put(QA_PATH,raw({"validations":{}}))
        run(self.repo,"add",".");run(self.repo,"commit","-m","baseline")
        self.main=run(self.repo,"rev-parse","HEAD");run(self.repo,"push","origin","main")
        self.plan=FRAG+"/"+K+".json";self.asset="jeu/art/interieurs_001/"+K+".glb"
        put(self.plan,raw({"format":"aincrad.interieur/1","id":100001}))
        put(self.asset,struct.pack("<4sIIII",b"glTF",2,24,4,0x4e4f534a)+b"{}  ")
        run(self.repo,"add",".");run(self.repo,"commit","-m","candidate")
        self.candidate=run(self.repo,"rev-parse","HEAD");run(self.repo,"push","origin",self.candidate+":"+SOURCE)
        self.writer=WriteGit(self.repo);self.audit=AuditGit(self.repo)
        self.seed={"schema":"aincrad.reservations/1","entries":{K:{"owner":"unassigned","status":"known_candidate","pin":self.candidate,"history":[{"op":"seed","owner":"unassigned","pin":self.candidate,"nonce":"1"*32}]},OTHER:{"owner":"test-agent","status":"reserved","pin":None,"history":[{"op":"reserve","owner":"test-agent","nonce":"2"*32,"utc_ns":1000}]}}}
        self.reg=self.writer.make(None,self.seed);assert self.writer.publish(self.reg).returncode==0
        self.inventory=({K,OTHER},{"source_commit":self.main,"inventory_sha256":"a"*64},"b"*64)
        self.d=self.propose()
    def close(self):self.tmp.cleanup()
    def propose(self,**kw):
        base=dict(g=self.audit,key=K,registry=self.reg,main=self.main,candidate=self.candidate,source_ref=SOURCE,owner="producer",reason="synthetic exact historical claim",inventory=self.inventory)
        return plan_claim(**(base|kw))
    def apply(self,proposal=None,expected_sha=None,writer=None,confirm=True):
        p=raw(self.d if proposal is None else proposal)
        return apply_claim(self.audit,writer or self.writer,p,expected_sha or sha(p),K,self.reg,self.main,self.candidate,SOURCE,"producer",self.d["refs_sha256"],self.inventory,confirm)
    def latest(self):return self.writer.read()
class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.f=Fixture()
    @classmethod
    def tearDownClass(cls):
        cls.f.close()
    def test_01_parse(self):
        for bad in (b"[]",b"null",b'{"a":1,"a":2}',b'{"x":NaN}',b'{"x":1e309}'):
            with self.assertRaises(ValueError):parse(bad)
    def test_02_invalid_owner_source_inventory(self):
        for fields in ({"owner":"unassigned"},{"owner":"coordinateur"},{"source_ref":"refs/heads/main"},{"source_ref":"refs/heads/missing"},{"inventory":(set(),self.f.inventory[1],self.f.inventory[2])}):
            with self.assertRaises(ValueError):self.f.propose(**fields)
    def test_03_missing_or_drift(self):
        for fields in ({"candidate":"1"*40},{"main":"1"*40},{"registry":"1"*40}):
            with self.assertRaises(ValueError):self.f.propose(**fields)
    def test_04_tamper(self):
        for transform in (lambda d:d["proposed_registry"]["entries"][OTHER].update(status="released"),lambda d:d["proposed_registry"]["entries"][K]["history"][0].update(owner="producer"),lambda d:d["event"].update(asset_sha256="0"*64)):
            d=copy.deepcopy(self.f.d);transform(d)
            with self.assertRaises(ValueError):self.f.apply(d)
        with self.assertRaises(ValueError):self.f.apply(expected_sha="0"*64)
        self.assertEqual(self.f.latest()[0],self.f.reg)
    def test_05_confirm(self):
        with self.assertRaisesRegex(ValueError,"explicit"):self.f.apply(confirm=False)
    def test_041_strict_json_type_tampering(self):
        for value in (1,1.0,False,None):
            d=copy.deepcopy(self.f.d);d["dry_run_only"]=value
            with self.assertRaisesRegex(ValueError,"boolean true"):self.f.apply(d)
        d=copy.deepcopy(self.f.d)
        d["proposed_registry"]["entries"][OTHER]["history"][0]["utc_ns"]=1000.0
        with self.assertRaisesRegex(ValueError,"altered"):self.f.apply(d)
        d=copy.deepcopy(self.f.d);d["event"]["nonce"]=int("1"*32);d["proposed_registry"]["entries"][K]["history"][-1]=d["event"]
        with self.assertRaisesRegex(ValueError,"invalid reviewed event"):self.f.apply(d)
        with self.assertRaisesRegex(ValueError,"explicit"):self.f.apply(confirm=1)
        self.assertEqual(self.f.latest()[0],self.f.reg)
    def test_042_external_output(self):
        f=self.f
        for path in (f.repo/"proposal.json", f.repo/".git"/"proposal.json",f.bare/"proposal.json"):
            with self.assertRaisesRegex(ValueError,"outside"):external_output(f.audit,path)
        self.assertEqual(external_output(f.audit,P(f.tmp.name)/"proposal.json").parent,P(f.tmp.name).resolve())
        # Exercise nested path and resolved symlink where supported.
        link=P(f.tmp.name)/"linked"
        try:
            link.symlink_to(f.repo,target_is_directory=True)
        except OSError:
            pass
        else:
            with self.assertRaisesRegex(ValueError,"outside"):external_output(f.audit,link/"proposal.json")
            link.unlink()
    def test_052_bad_candidate_artifact_and_main(self):
        class Audit:
            def __init__(self,g,pin,path,value):self.g=g;self.pin=pin;self.path=path;self.value=value
            def __getattr__(self,k):return getattr(self.g,k)
            def file(self,pin,path):
                if (pin,path)==(self.pin,self.path):
                    if self.value is None:raise ValueError("missing exact file")
                    return self.value
                return self.g.file(pin,path)
        for pin,path,bad in ((self.f.candidate,self.f.plan,raw({"format":"aincrad.interieur/1","id":100001.0})),(self.f.candidate,self.f.asset,b"bad"),(self.f.candidate,self.f.asset,None),(self.f.main,QA_PATH,raw({"validations":{"E00001":{}}})),(self.f.main,"jeu/monde/interieurs_001_adresses.json",raw({"lieux":{"e00001":{}}}))):
            with self.assertRaises(ValueError):self.f.propose(g=Audit(self.f.audit,pin,path,bad))
    def test_053_source_advance_and_pre_cas_drift(self):
        run(self.f.repo,"push","origin",self.f.main+":refs/heads/drift")
        try:
            with self.assertRaisesRegex(ValueError,"stale"):self.f.apply()
        finally:
            run(self.f.repo,"push","origin","--delete","drift")
        with self.assertRaisesRegex(ValueError,"drift before CAS"):self.f.apply(writer=DriftBeforeCAS(self.f))
        run(self.f.repo,"push","origin","--delete","drift-before-cas")
        self.assertEqual(self.f.latest()[0],self.f.reg)
    def test_06_success(self):
        r=self.f.apply()
        self.assertTrue(r["applied"])
        p,d=self.f.latest();self.assertEqual(d["entries"][K]["pin"],self.f.candidate);self.assertEqual(d["entries"][K]["owner"],"producer")
        self.assertEqual(d["entries"][K]["status"],"candidate");self.assertEqual(d["entries"][OTHER],self.f.seed["entries"][OTHER])
        self.assertEqual(d["entries"][K]["history"][:-1],self.f.seed["entries"][K]["history"]);self.assertEqual(d["entries"][K]["history"][-1],self.f.d["event"])
        self.assertEqual(run(self.f.repo,"rev-parse",p+"^"),self.f.reg)
        with self.assertRaisesRegex(ValueError,"stale"):self.f.apply()
class RaceTests(unittest.TestCase):
    def test_concurrent_registry_refuses(self):
        f=Fixture()
        try:
            with self.assertRaisesRegex(ValueError,"CAS not verified"):f.apply(writer=RaceWriter(f,"before"))
            self.assertEqual(f.latest()[1]["entries"][K]["status"],"known_candidate")
        finally:f.close()
    def test_ambiguous_transport_verified(self):
        f=Fixture()
        try:
            r=f.apply(writer=RaceWriter(f,"descendant"))
            self.assertTrue(r["transport_recovered"])
            self.assertNotEqual(r["commit"],r["verified_registry_tip"])
            self.assertEqual(f.latest()[1]["entries"][K]["status"],"candidate")
            self.assertEqual(f.latest()[1]["entries"][K]["pin"],f.candidate)
        finally:f.close()
if __name__=="__main__":unittest.main()

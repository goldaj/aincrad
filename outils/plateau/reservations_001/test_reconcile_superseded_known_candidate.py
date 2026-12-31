import copy,json,pathlib,struct,subprocess,tempfile,unittest
from reconcile_superseded_known_candidate import plan_reconcile_superseded,asset_paths,linear_chain,INDEX,INDEX_FIELDS,INDEX_FORMAT
from reconcile_known_candidate import plan_reconcile,QA_PATH,QA_CHECKS,canonical
from snapshot_exclusions import Git,sha,STATIC
from reservations import Git as WriteGit
from test_apply_reconciliation import run,raw
from claim_known_candidate import validate_reconstructed_strict
P=pathlib.Path
K="e00001";OTHER="e00002";SOURCE="refs/heads/generic-historical"
def glb(payload):return struct.pack("<4sIIII",b"glTF",2,20+len(payload),len(payload),0x4e4f534a)+payload
class Fixture:
    def __init__(self):
        self.tmp=tempfile.TemporaryDirectory();base=P(self.tmp.name);self.bare=base/"remote.git";self.bare.mkdir();run(self.bare,"init","--bare")
        self.repo=base/"work";self.repo.mkdir();run(self.repo,"init","-b","main");run(self.repo,"config","user.name","Synthetic Coordinator");run(self.repo,"config","user.email","coordinator@example.invalid");run(self.repo,"remote","add","origin",str(self.bare))
        def put(path,data):
            q=self.repo/path;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
        for path in STATIC:put(path,b"synthetic baseline")
        self.paths=asset_paths(K);p={"format":"aincrad.interieur/1","id":100001,"nom":"synthetic room","seuil":[1,2],"dehors":[0,1],"normale":[1,0],"recul":1.5}
        for path,data in zip(self.paths,(raw(p),glb(b"{}  "),b"old source",b"old blend",b"old fiche\n")):put(path,data)
        run(self.repo,"add",".");run(self.repo,"commit","-m","old candidate");self.old=run(self.repo,"rev-parse","HEAD")
        for path,data in zip(self.paths[1:],(glb(b'{"x":1} '),b"new source",b"new blend",b"corrected fiche\n")):put(path,data)
        run(self.repo,"add",".");run(self.repo,"commit","-m","corrected asset");self.mid=run(self.repo,"rev-parse","HEAD")
        put(self.paths[-1],b"corrected fiche\nreview details\n");run(self.repo,"add",".");run(self.repo,"commit","-m","doc only");self.new=run(self.repo,"rev-parse","HEAD");run(self.repo,"push","origin",self.new+":"+SOURCE)
        proof="docs/plateau/essais.md#synthetic";proof_raw=b"synthetic proof\n";put("docs/plateau/essais.md",proof_raw)
        put(self.paths[-1],("corrected fiche\nreview details\n\n### Validation finale\n\n[Recette compl\u00e8te et revue ind\u00e9pendante](../../plateau/essais.md#synthetic) : 100/100, 40 nouvelles vues, 12.34 m \u00e0 pied, r\u00e9gression E00002 10/10.\n").encode())
        qa=raw({"validations":{"E00001":{"plan_sha256":sha(canonical(p)),"checks":{x:True for x in QA_CHECKS},"assets_sha256":{self.paths[1]:sha(glb(b'{"x":1} '))},"preuve":proof}}})
        put(QA_PATH,qa);put(INDEX,("FORMAT = "+repr(INDEX_FORMAT)+"\nCHAMPS = "+repr(INDEX_FIELDS)+"\n").encode());put("jeu/monde/interieurs_001_adresses.json",raw({"format":INDEX_FORMAT,"lieux":{K:p}}));run(self.repo,"add",".");run(self.repo,"commit","-m","main QA fixture");self.main=run(self.repo,"rev-parse","HEAD");run(self.repo,"push","origin","main")
        self.writer=WriteGit(self.repo);self.audit=Git(self.repo);self.seed={"schema":"aincrad.reservations/1","entries":{K:{"owner":"unassigned","status":"known_candidate","pin":self.old,"history":[{"op":"seed","owner":"unassigned","pin":self.old,"nonce":"1"*32}]},OTHER:{"owner":"test-agent","status":"reserved","pin":None,"history":[{"op":"reserve","owner":"test-agent","nonce":"2"*32,"utc_ns":1000}]}}}
        self.reg=self.writer.make(None,self.seed);assert self.writer.publish(self.reg).returncode==0
        self.inventory=({K,OTHER},{"source_commit":self.old,"inventory_sha256":"a"*64},"b"*64)
        self.expected={"old_glb_sha256":sha(glb(b"{}  ")),"new_glb_sha256":sha(glb(b'{"x":1} ')),"plan_raw_sha256":sha(raw(p)),"qa_registry_sha256":sha(qa),"qa_proof_sha256":sha(proof_raw)}
    def propose(self,**kw):
        base=dict(g=self.audit,key=K,registry=self.reg,main=self.main,old=self.old,new=self.new,source_ref=SOURCE,reason="synthetic exact corrected publication",inventory=self.inventory,expected=self.expected)
        return plan_reconcile_superseded(**(base|kw))
    def close(self):self.tmp.cleanup()

class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.f=Fixture()
    @classmethod
    def tearDownClass(cls):cls.f.close()
    def test_01_old_reconciliation_refuses(self):
        f=self.f
        with self.assertRaisesRegex(ValueError,"candidate and main asset differ"):
            plan_reconcile(f.audit,K,f.reg,f.main,f.old,"coordinateur","synthetic")
    def test_02_dry_success(self):
        f=self.f;before=f.audit.heads();d=f.propose()
        self.assertEqual(f.audit.heads(),before);self.assertEqual(f.writer.read(),(f.reg,f.seed))
        self.assertIs(d["dry_run_only"],True);x=d["proposed_registry"]["entries"][K]
        self.assertEqual(x["owner"],"coordinateur");self.assertEqual(x["status"],"merged");self.assertEqual(x["pin"],f.main)
        self.assertEqual(x["history"][:-1],f.seed["entries"][K]["history"]);self.assertEqual(x["history"][-1],d["event"])
        self.assertEqual(d["proposed_registry"]["entries"][OTHER],f.seed["entries"][OTHER]);self.assertEqual(d["event"]["corrected_candidate_pin"],f.new)
        self.assertEqual([x["commit"] for x in d["event"]["chain"]],[f.mid,f.new])
        validate_reconstructed_strict(d,f.propose(),K)
    def test_03_stale_source(self):
        for fields in ({"new":self.f.mid},{"source_ref":"refs/heads/main"},{"registry":"0"*40},{"main":"0"*40}):
            with self.assertRaises(ValueError):self.f.propose(**fields)
    def test_04_hash_mismatch(self):
        for k in self.f.expected:
            e=self.f.expected.copy();e[k]="0"*64
            with self.assertRaises(ValueError):self.f.propose(expected=e)
    def test_05_unrelated_or_plan_diff(self):
        class Fake:
            def __init__(self,g,path):self.g=g;self.path=path
            def __getattr__(self,k):return getattr(self.g,k)
            def run(self,*a):
                if a[0]=="diff":return ("M\0"+self.path+"\0").encode()
                return self.g.run(*a)
        for path in ("README.md",self.f.paths[0]):
            with self.assertRaisesRegex(ValueError,"outside"):
                self.f.propose(g=Fake(self.f.audit,path))
    def test_06_merge_refused(self):
        class Fake:
            def __init__(self,g):self.g=g
            def __getattr__(self,k):return getattr(self.g,k)
            def run(self,*a):
                if a[:3]==("show","-s","--format=%P"):return ("1"*40+" "+"2"*40).encode()
                return self.g.run(*a)
        with self.assertRaisesRegex(ValueError,"nonlinear"):self.f.propose(g=Fake(self.f.audit))
    def test_07_tamper_other_history(self):
        d=self.f.propose();d["proposed_registry"]["entries"][OTHER]["history"][0]["utc_ns"]=1000.0
        with self.assertRaisesRegex(ValueError,"altered"):validate_reconstructed_strict(d,self.f.propose(),K)
    def test_08_wrong_publication_fiche(self):
        class Fake:
            def __init__(self,f):self.f=f
            def __getattr__(self,k):return getattr(self.f.audit,k)
            def file(self,pin,path):
                if (pin,path)==(self.f.main,self.f.paths[-1]):return b"rewritten"
                return self.f.audit.file(pin,path)
        with self.assertRaisesRegex(ValueError,"rewrote candidate history"):self.f.propose(g=Fake(self.f))
    def test_09_corrected_material_and_plan_main_mismatch(self):
        class Fake:
            def __init__(self,f,path,value):self.f=f;self.path=path;self.value=value
            def __getattr__(self,k):return getattr(self.f.audit,k)
            def file(self,pin,path):
                if (pin,path)==(self.f.main,self.path):return self.value
                return self.f.audit.file(pin,path)
        for path,value in ((self.f.paths[1],glb(b"{}  ")),(self.f.paths[0],raw({"format":"aincrad.interieur/1","id":100001,"new_field":True})),(self.f.paths[2],b"tamper source")):
            with self.assertRaisesRegex(ValueError,"differs from main"):
                self.f.propose(g=Fake(self.f,path,value))
    def test_10_qa_false_even_with_expected_hash(self):
        class Fake:
            def __init__(self,f,qa):self.f=f;self.qa=qa
            def __getattr__(self,k):return getattr(self.f.audit,k)
            def file(self,pin,path):
                if (pin,path)==(self.f.main,QA_PATH):return self.qa
                return self.f.audit.file(pin,path)
        for k,val in (("assets_graphiques",False),("assets_graphiques",1),("assets_graphiques",1.0),("assets_graphiques",None),("new_failure",False),("new_success",True)):
            d=json.loads(self.f.audit.file(self.f.main,QA_PATH));d["validations"][K.upper()]["checks"][k]=val
            qa=raw(d);e=self.f.expected.copy();e["qa_registry_sha256"]=sha(qa)
            with self.assertRaisesRegex(ValueError,"QA checks"):self.f.propose(g=Fake(self.f,qa),expected=e)
    def test_11_ref_drift_during_proof(self):
        class Fake:
            def __init__(self,g):self.g=g;self.count=0
            def __getattr__(self,k):return getattr(self.g,k)
            def heads(self):
                self.count+=1
                digest,refs=self.g.heads()
                if self.count>1:return "0"*64,refs|{"refs/heads/drift":"0"*40}
                return digest,refs
        with self.assertRaisesRegex(ValueError,"refs advanced"):self.f.propose(g=Fake(self.f.audit))
    def test_12_qa_source_proof_hash(self):
        d=self.f.propose();self.assertEqual(d["event"]["qa_registry_sha256"],self.f.expected["qa_registry_sha256"])
        self.assertEqual(d["event"]["qa_proof_sha256"],self.f.expected["qa_proof_sha256"])
        self.assertEqual(d["proposed_registry"]["entries"][OTHER],self.f.seed["entries"][OTHER])
    def test_13_stale_address_projection(self):
        class Fake:
            def __init__(self,f,field,value):self.f=f;self.field=field;self.value=value
            def __getattr__(self,k):return getattr(self.f.audit,k)
            def file(self,pin,path):
                if (pin,path)==(self.f.main,"jeu/monde/interieurs_001_adresses.json"):
                    d=json.loads(self.f.audit.file(pin,path));d["lieux"][K][self.field]=self.value
                    return raw(d)
                return self.f.audit.file(pin,path)
        for k,v in (("seuil",[3,2]),("normale",[0,1]),("nom","wrong"),("recul",1.0)):
            with self.assertRaisesRegex(ValueError,"projection mismatch"):self.f.propose(g=Fake(self.f,k,v))
    def test_14_executable_intermediate_or_publication_refused(self):
        class Fake:
            def __init__(self,g,pin,path,mode):self.g=g;self.pin=pin;self.path=path;self.mode=mode
            def __getattr__(self,k):return getattr(self.g,k)
            def run(self,*a):
                result=self.g.run(*a)
                if a==("ls-tree","-z",self.pin,"--",self.path):return result.replace(b"100644 ",self.mode+b" ",1)
                return result
        for pin,path,mode in ((self.f.mid,self.f.paths[2],b"100755"),(self.f.main,self.f.paths[0],b"100755"),(self.f.main,self.f.paths[-1],b"120000"),(self.f.main,INDEX,b"100755"),(self.f.main,QA_PATH,b"120000")):
            with self.assertRaisesRegex(ValueError,"mode 100644"):self.f.propose(g=Fake(self.f.audit,pin,path,mode))
if __name__=="__main__":unittest.main()

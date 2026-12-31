import copy,json,unittest
from review_historical_revision import propose,canonical,sha,QA_PATH,QA_CHECKS,legal_paths
from snapshot_exclusions import REF,REG,FRAG
M,R,O,N,X=("a"*40,"b"*40,"c"*40,"d"*40,"e"*40)
K="e00028";P=FRAG+"/"+K+".json";A="jeu/art/interieurs_001/"+K+".glb";F="docs/atelier/interieurs-001-"+K+".md"
F2="docs/atelier/001/e00028.md";B="sources/plateau/E00028.blend";S="outils/plateau/interieur_e00028.py"
BR="refs/heads/dot/interieurs001-metiers-example";D="f"*64
class Fake:
    def __init__(self):
        self.refs={"refs/heads/main":M,REF:R,BR:N};self.registry={"schema":"aincrad.reservations/1","entries":{K:{"owner":"unassigned","status":"known_candidate","pin":O,"history":[{"op":"seed","pin":O}]},"e00029":{"owner":"other","status":"reserved","history":[{"op":"reserve"}]}}}
        self.plan={"id":100028,"format":"aincrad.interieur/1"}
        self.qa={"validations":{K.upper():{"plan_sha256":sha(canonical(self.plan)),"assets_sha256":{A:sha(b"new")},"checks":{x:True for x in QA_CHECKS},"preuve":"docs/test.md#new"}}}
        self.files={(pin,P):canonical(self.plan) for pin in (O,N,M)}
        for pin in (O,N,M):self.files[(pin,A)]=b"old" if pin==O else b"new"
        for pin in (O,N,M):self.files.update({(pin,F):b"fiche",(pin,B):b"blend",(pin,S):b"recipe"})
        self.files[(M,"docs/test.md")]=b"proof-new";self.changed=["M",A];self.parents=[N,O];self.commits=[N];self.head_calls=0;self.stale=False;self.missing=set();self.mode="100644"
    def heads(self):
        self.head_calls+=1
        return ("0"*64,self.refs|{"x":X}) if self.stale and self.head_calls>1 else (D,self.refs)
    def objects(self,requested):return set(requested)-self.missing
    def file(self,pin,path):
        if (pin,path)==(R,REG):return canonical(self.registry)
        if (pin,path)==(M,QA_PATH):return canonical(self.qa)
        return self.files[(pin,path)]
    def run(self,*args):
        if args[:2]==("rev-list","--reverse"):return ("\n".join(self.commits)+"\n").encode()
        if args[:2]==("rev-list","--parents"):return (" ".join(self.parents)+"\n").encode()
        if args[0]=="diff-tree":return ("\0".join(self.changed)+"\0").encode()
        if args[0]=="ls-tree":return (self.mode+" blob "+"0"*40+"\t"+args[-1]+"\n").encode() if (args[1],args[-1]) in self.files else b""
        raise AssertionError(args)
    def review(self,paths=None,**kw):
        args=dict(key=K,registry=R,main=M,old=O,new=N,ref=BR,refs_sha=D,paths=paths or [A],reason="exact QA")
        return propose(self,**(args|kw))
class Tests(unittest.TestCase):
    def test_success_only_key(self):
        g=Fake();old=copy.deepcopy(g.registry);x=g.review();self.assertEqual(g.registry,old)
        self.assertEqual(x["schema"],"aincrad.coordinator-historical-revision-dry/1")
        self.assertTrue(x["dry_run_only"])
        v=x["proposed_registry"]["entries"][K];self.assertEqual((v["owner"],v["status"],v["pin"]),("unassigned","known_candidate",N))
        self.assertEqual(v["history"][:-1],old["entries"][K]["history"]);self.assertEqual(v["history"][-1]["prior_candidate_pin"],O)
        self.assertEqual(x["proposed_registry"]["entries"]["e00029"],old["entries"]["e00029"]);self.assertEqual(len(x["event"]["verified_files"]),5)
    def test_bad_ancestry(self):
        g=Fake();g.parents=[N,X]
        with self.assertRaisesRegex(ValueError,"linear"):g.review()
    def test_merge(self):
        g=Fake();g.parents=[N,O,X]
        with self.assertRaisesRegex(ValueError,"linear"):g.review()
    def test_unrelated_path(self):
        g=Fake();g.changed+=["M","AGENTS.md"]
        with self.assertRaisesRegex(ValueError,"unexpected"):g.review()
    def test_wrong_address(self):
        g=Fake()
        with self.assertRaisesRegex(ValueError,"explicit"):g.review(paths=["jeu/art/interieurs_001/e00029.glb"])
    def test_declared_not_changed(self):
        g=Fake()
        with self.assertRaisesRegex(ValueError,"actual paths"):g.review(paths=[A,F])
    def test_delete_rename(self):
        for status in ("D","R100","A","T"):
            g=Fake();g.changed=[status,A]
            with self.assertRaisesRegex(ValueError,"unexpected"):g.review()
    def test_mode(self):
        g=Fake();g.mode="120000"
        with self.assertRaisesRegex(ValueError,"nonregular"):g.review()
    def test_old_qa(self):
        g=Fake();g.qa["validations"][K.upper()]["assets_sha256"][A]=sha(b"old")
        with self.assertRaisesRegex(ValueError,"QA asset"):g.review()
    def test_fail_qa(self):
        g=Fake();g.qa["validations"][K.upper()]["checks"]["assets_graphiques"]=False
        with self.assertRaisesRegex(ValueError,"QA record"):g.review()
    def test_old_owner(self):
        g=Fake();g.registry["entries"][K]["owner"]="other"
        with self.assertRaisesRegex(ValueError,"unassigned"):g.review()
    def test_wrong_pin(self):
        g=Fake();g.registry["entries"][K]["pin"]=X
        with self.assertRaisesRegex(ValueError,"historical"):g.review()
    def test_ref_drift(self):
        g=Fake();g.stale=True
        with self.assertRaisesRegex(ValueError,"drift"):g.review()
    def test_missing_object(self):
        g=Fake();g.missing={O}
        with self.assertRaisesRegex(ValueError,"missing"):g.review()
    def test_main_mismatch(self):
        g=Fake();g.files[(M,A)]=b"other"
        with self.assertRaisesRegex(ValueError,"assets differ"):g.review()
    def test_main_fiche_different(self):
        g=Fake();g.changed+=["M",F];g.files.update({(O,F):b"old",(N,F):b"new",(M,F):b"other"})
        with self.assertRaisesRegex(ValueError,"main revision file differs"):g.review(paths=[A,F])
    def test_plan_identity(self):
        g=Fake();g.files[(N,P)]=canonical(g.plan|{"id":100029})
        with self.assertRaisesRegex(ValueError,"identity"):g.review()
    def test_not_revised_content(self):
        g=Fake();g.files[(N,A)]=b"old"
        with self.assertRaisesRegex(ValueError,"no net content"):g.review()
    def test_proof(self):
        g=Fake();g.qa["validations"][K.upper()]["preuve"]="docs/../secret"
        with self.assertRaisesRegex(ValueError,"unsafe proof"):g.review()
class Finalizer(unittest.TestCase):
    def fixture(self):
        g=Fake();g.changed+=["M",F]
        doc=b"candidate\n"
        proof="docs/plateau/essais.md#controle-e00028"
        suffix=("\n### Validation finale\n\n[Recette complète et revue indépendante](../plateau/essais.md#controle-e00028) : 617/617, 60 nouvelles vues.\n").encode()
        g.files.update({(O,F):b"old",(N,F):doc,(M,F):doc+suffix,(M,"docs/plateau/essais.md"):b"proof-new"})
        g.qa["validations"][K.upper()]["preuve"]=proof
        return g,doc,suffix
    def test_explicit_success(self):
        g,doc,suffix=self.fixture();d=g.review(paths=[A,F],finalizer_append_sha256=sha(suffix));self.assertEqual(d["event"]["finalizer_fiche_append"]["normalized_append_sha256"],sha(suffix))
    def test_default_refusal(self):
        g,doc,suffix=self.fixture()
        with self.assertRaisesRegex(ValueError,"main revision file differs"):g.review(paths=[A,F])
    def test_wrong_digest(self):
        g,doc,suffix=self.fixture()
        with self.assertRaisesRegex(ValueError,"append SHA mismatch"):g.review(paths=[A,F],finalizer_append_sha256="0"*64)
    def test_prefix_rewrite(self):
        g,doc,suffix=self.fixture();g.files[(M,F)]=b"rewritten\n"+suffix
        with self.assertRaisesRegex(ValueError,"prefix was modified"):g.review(paths=[A,F],finalizer_append_sha256=sha(suffix))
    def test_extra_line(self):
        g,doc,suffix=self.fixture();suffix+=b"hidden\n";g.files[(M,F)]=doc+suffix
        with self.assertRaisesRegex(ValueError,"unexpected finalizer summary"):g.review(paths=[A,F],finalizer_append_sha256=sha(suffix))
    def test_wrong_proof_link(self):
        g,doc,suffix=self.fixture();suffix=suffix.replace(b"controle-e00028",b"unrelated");g.files[(M,F)]=doc+suffix
        with self.assertRaisesRegex(ValueError,"heading/link"):g.review(paths=[A,F],finalizer_append_sha256=sha(suffix))
    def test_crlf_canonical(self):
        g,doc,suffix=self.fixture();g.files[(N,F)]=doc.replace(b"\n",b"\r\n");g.files[(M,F)]=(doc+suffix).replace(b"\n",b"\r\n")
        d=g.review(paths=[A,F],finalizer_append_sha256=sha(suffix));self.assertEqual(d["event"]["finalizer_fiche_append"]["normalized_append_sha256"],sha(suffix))
class CanonicalPlan(unittest.TestCase):
    def fixture(self):
        g=Fake();g.changed+=["M",P];d=g.plan|{"detail":2}
        g.files[(N,P)]=canonical(d);g.files[(M,P)]=json.dumps(d,indent=2).encode()
        g.qa["validations"][K.upper()]["plan_sha256"]=sha(canonical(d))
        return g
    def test_explicit_canonical(self):
        g=self.fixture();d=g.review(paths=[A,P],canonical_main_plan=True);self.assertEqual(d["event"]["main_plan_normalization"]["canonical_sha256"],g.qa["validations"][K.upper()]["plan_sha256"])
    def test_default_strict(self):
        g=self.fixture()
        with self.assertRaisesRegex(ValueError,"main revision file differs"):g.review(paths=[A,P])
    def test_duplicate_keys(self):
        g=self.fixture();g.files[(M,P)]=b'{"id":100028,"id":100028,"format":"aincrad.interieur/1","detail":2}'
        with self.assertRaisesRegex(ValueError,"duplicate JSON key"):g.review(paths=[A,P],canonical_main_plan=True)
    def test_unnecessary(self):
        g=Fake()
        with self.assertRaisesRegex(ValueError,"unnecessary"):g.review(canonical_main_plan=True)


class FicheConvention(unittest.TestCase):
    def legacy(self):
        g=Fake()
        for pin in (O,N,M):g.files[(pin,F2)]=g.files.pop((pin,F))
        return g
    def test_e28_convention(self):
        g=self.legacy();g.changed+=["M",F2];g.files[(N,F2)]=b"new fiche";g.files[(M,F2)]=b"new fiche"
        d=g.review(paths=[A,F2]);self.assertEqual(d["event"]["fiche"],F2)
    def test_e28_append_only(self):
        g=self.legacy();doc=b"candidate\n";proof="docs/plateau/essais.md#controle-e00028"
        suffix=("\n### Validation finale\n\n[Recette complète et revue indépendante](../../plateau/essais.md#controle-e00028) : 617/617.\n").encode()
        g.files[(N,F2)]=doc;g.files[(O,F2)]=doc;g.files[(M,F2)]=doc+suffix
        g.files[(M,"docs/plateau/essais.md")]=b"proof";g.qa["validations"][K.upper()]["preuve"]=proof
        d=g.review(finalizer_append_sha256=sha(suffix));self.assertEqual(d["event"]["fiche"],F2)
    def test_ambiguous_fiche(self):
        g=self.legacy();g.files[(N,F)]=b"ambiguous"
        with self.assertRaisesRegex(ValueError,"ambiguous"):g.review()
    def test_missing_fiche(self):
        g=self.legacy();del g.files[(M,F2)]
        with self.assertRaisesRegex(ValueError,"missing fiche"):g.review()
    def test_moved_fiche(self):
        g=self.legacy();g.files[(M,F)]=g.files.pop((M,F2))
        with self.assertRaisesRegex(ValueError,"convention changed"):g.review()
    def test_declared_wrong_legacy_path(self):
        g=self.legacy()
        with self.assertRaisesRegex(ValueError,"wrong fiche"):g.review(paths=[A,F])
    def test_unchanged_recipe_mismatch(self):
        g=self.legacy();g.files[(M,S)]=b"other"
        with self.assertRaisesRegex(ValueError,"main revision file differs"):g.review()
    def test_unchanged_blend_mismatch(self):
        g=self.legacy();g.files[(M,B)]=b"other"
        with self.assertRaisesRegex(ValueError,"main revision file differs"):g.review()
    def test_unchanged_missing_core(self):
        g=self.legacy();del g.files[(N,S)]
        with self.assertRaisesRegex(ValueError,"nonregular or missing file"):g.review()
    def test_extra_qa_asset_candidate_mismatch(self):
        g=self.legacy();p="jeu/art/interieurs_001/e00028-extra.glb";g.files[(M,p)]=b"good";g.files[(N,p)]=b"bad";g.qa["validations"][K.upper()]["assets_sha256"][p]=sha(b"good")
        with self.assertRaisesRegex(ValueError,"QA asset path/hash mismatch"):g.review()
if __name__=="__main__":unittest.main()

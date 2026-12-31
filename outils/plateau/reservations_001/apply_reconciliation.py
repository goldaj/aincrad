"""Coordinator-only reviewed reconciliation APPLY. Normal CAS push, no force.

Use only when all producers paused pushes and exact ref protection active.
This is cooperative role discipline, not separate GitHub authentication.
"""
import argparse, copy, hashlib, json, pathlib, re
from reconcile_known_candidate import plan_reconcile, PIN
from snapshot_exclusions import Git as AuditGit, REF, REG
from reservations import Git as WriteGit, validate
P=pathlib.Path
def without_registry(refs):return {k:v for k,v in refs.items() if k!=REF}
def approved_proposal(raw,expected_sha,key,registry,main,candidate,refs_sha,coordinator):
 if hashlib.sha256(raw).hexdigest()!=expected_sha:raise ValueError("reviewed proposal SHA mismatch")
 d=json.loads(raw);e=d.get("event",{})
 if d.get("schema")!="aincrad.coordinator-reconcile-proposal/1"or d.get("dry_run_only")is not True or d.get("key")!=key or d.get("baseline_registry_pin")!=registry or d.get("main_pin")!=main or d.get("refs_sha256")!=refs_sha or e.get("prior_candidate_pin")!=candidate or e.get("prior_registry_pin")!=registry or e.get("main_pin")!=main or e.get("owner")!=coordinator or coordinator!="coordinateur":raise ValueError("proposal identity mismatch")
 if not re.fullmatch(r"[0-9a-f]{32}",str(e.get("nonce","")))or type(e.get("utc_ns"))is not int or e["utc_ns"]<=0 or not isinstance(e.get("reason"),str)or not e["reason"].strip():raise ValueError("invalid approved event")
 if e.get("op")!="coordinator_reconcile_known_candidate"or e.get("prior_owner")!="unassigned"or e.get("pin")!=main:raise ValueError("invalid transition")
 return d
def validate_reconstructed(original,fresh,key):
 # Exactly match fresh proof and resulting registry, using approved event's nonce/time.
 a=original["event"];b=fresh["event"]
 if {k:v for k,v in a.items()if k not in ("nonce","utc_ns")}!={k:v for k,v in b.items()if k not in ("nonce","utc_ns")}:raise ValueError("proposal facts differ from fresh proof")
 if set(original)!=set(fresh):raise ValueError("unexpected proposal fields")
 expected=copy.deepcopy(fresh);expected["event"]=a;expected["proposed_registry"]["entries"][key]["history"][-1]=a
 if original!=expected:raise ValueError("proposal altered registry/history or other key")
 validate(original["proposed_registry"])
def apply_reviewed(audit,writer,raw,expected_sha,key,registry,main,candidate,refs_sha,coordinator,confirm=False):
 if not confirm:raise ValueError("coordinator explicit approval and exact-ref protection attestation required")
 proposal=approved_proposal(raw,expected_sha,key,registry,main,candidate,refs_sha,coordinator)
 digest,before=audit.heads()
 if digest!=refs_sha or before.get(REF)!=registry or before.get("refs/heads/main")!=main:raise ValueError("approved refs stale")
 fresh=plan_reconcile(audit,key,registry,main,candidate,coordinator,proposal["event"]["reason"])
 if fresh["refs_sha256"]!=refs_sha:raise ValueError("fresh review refs changed")
 validate_reconstructed(proposal,fresh,key)
 # Full ref digest rechecked immediately before local object creation and again before push.
 digest,heads=audit.heads()
 if digest!=refs_sha or heads!=before:raise ValueError("refs drift before commit")
 new=writer.make(registry,proposal["proposed_registry"])
 digest,heads=audit.heads()
 if digest!=refs_sha or heads!=before:raise ValueError("refs drift before CAS")
 p=writer.publish(new)  # normal fast-forward only; no ref overwrite.
 # Always verify remote tip and exact event, even when transport reports success.
 tip,observed=writer.read()
 event=proposal["event"]
 if tip is None:raise ValueError("registry disappeared after CAS")
 ok=tip==new or writer.run("merge-base","--is-ancestor",new,tip,check=False).returncode==0
 actual=observed.get("entries",{}).get(key,{})
 exact_event=any(h==event for h in actual.get("history",[]))
 if not (ok and exact_event and actual.get("status")=="merged"and actual.get("owner")==coordinator and actual.get("pin")==main):
  raise ValueError("CAS not verified or concurrent advance; do not retry old proposal")
 after_digest,after=audit.heads()
 return {"applied":True,"commit":new,"verified_registry_tip":tip,"key":key,"main_pin":main,"nonce":event["nonce"],"transport_recovered":p.returncode!=0,"other_refs_changed_after_push":without_registry(after)!=without_registry(before),"post_refs_sha256":after_digest}
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin");a.add_argument("--proposal",type=P,required=True);a.add_argument("--expected-proposal-sha256",required=True);a.add_argument("--key",required=True);a.add_argument("--expected-registry",required=True);a.add_argument("--expected-main",required=True);a.add_argument("--expected-candidate",required=True);a.add_argument("--expected-refs-sha256",required=True);a.add_argument("--coordinator",choices=("coordinateur",),required=True);a.add_argument("--confirm-coordinator-apply",action="store_true");x=a.parse_args()
 print(json.dumps(apply_reviewed(AuditGit(x.repo,x.remote),WriteGit(x.repo,x.remote),x.proposal.read_bytes(),x.expected_proposal_sha256,x.key,x.expected_registry,x.expected_main,x.expected_candidate,x.expected_refs_sha256,x.coordinator,x.confirm_coordinator_apply),indent=2))
if __name__=="__main__":main()

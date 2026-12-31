"""Coordinator-only APPLY for previously reviewed historical revision proposal.

Separate from original strict reconcile. No automatic retry or main write.
Requires explicit approval, protected exact registry ref, and frozen producers.
Cooperative role controls are not independent GitHub authentication.
"""
import argparse,copy,hashlib,json,pathlib,re,subprocess
from review_historical_revision import propose,strict_json,HASH
from snapshot_exclusions import Git as AuditGit,REF,REG,KEY
from reservations import Git as WriteGit,validate
from reconcile_known_candidate import PIN
P=pathlib.Path
SCHEMA="aincrad.coordinator-historical-revision-dry/1"

def approved_proposal(raw,expected_sha,key,registry,main,old,new,ref,refs_sha,coordinator):
    if not HASH.fullmatch(expected_sha) or hashlib.sha256(raw).hexdigest()!=expected_sha:raise ValueError("reviewed proposal SHA mismatch")
    if not KEY.fullmatch(key) or not all(PIN.fullmatch(x) for x in (registry,main,old,new)) or old==new or not HASH.fullmatch(refs_sha) or coordinator!="coordinateur":raise ValueError("proposal identity mismatch")
    d=strict_json(raw);e=d.get("event",{})
    if d.get("schema")!=SCHEMA or d.get("dry_run_only")is not True or d.get("key")!=key or d.get("baseline_registry_pin")!=registry or d.get("main_pin")!=main or d.get("refs_sha256")!=refs_sha or e.get("prior_candidate_pin")!=old or e.get("pin")!=new or e.get("prior_registry_pin")!=registry or e.get("main_pin")!=main or e.get("candidate_ref")!=ref or e.get("refs_sha256")!=refs_sha or e.get("owner")!=coordinator:raise ValueError("proposal identity mismatch")
    if e.get("op")!="coordinator_review_historical_revision" or e.get("prior_owner")!="unassigned":raise ValueError("invalid historical transition")
    if not re.fullmatch(r"[0-9a-f]{32}",str(e.get("nonce",""))) or type(e.get("utc_ns"))is not int or e["utc_ns"]<=0 or not isinstance(e.get("reason"),str) or not e["reason"].strip():raise ValueError("invalid approved event")
    return d

def validate_reconstructed(original,fresh,key,old,new,baseline):
    # Reconstruct full approved proposal, preserving ONLY approved nonce/time.
    a=original["event"];b=fresh["event"]
    if {k:v for k,v in a.items()if k not in ("nonce","utc_ns")}!={k:v for k,v in b.items()if k not in ("nonce","utc_ns")}:raise ValueError("proposal facts differ from fresh proof")
    expected=copy.deepcopy(fresh);expected["event"]=a;expected["proposed_registry"]["entries"][key]["history"][-1]=a
    if original!=expected:raise ValueError("proposal altered registry/history or other key")
    proposed=original["proposed_registry"];validate(baseline);validate(proposed)
    prior=baseline["entries"][key];actual=proposed["entries"][key]
    if prior.get("owner")!="unassigned" or prior.get("status")!="known_candidate" or prior.get("pin")!=old:raise ValueError("prior historical entry mismatch")
    if any(h.get("nonce")==a["nonce"] for v in baseline["entries"].values() for h in v["history"]):raise ValueError("approved nonce already present")
    exact=copy.deepcopy(baseline)
    exact["entries"][key]={**prior,"owner":"unassigned","status":"known_candidate","pin":new,"history":prior["history"]+[a]}
    if proposed!=exact or actual!=exact["entries"][key]:raise ValueError("must preserve old history, owner, status and all other entries")

def apply_reviewed_revision(audit,writer,raw,expected_sha,key,registry,main,old,new,ref,refs_sha,coordinator,confirm=False,frozen_and_protected=False):
    if not confirm or not frozen_and_protected:raise ValueError("coordinator explicit approval and freeze/exact-ref protection attestation required")
    proposal=approved_proposal(raw,expected_sha,key,registry,main,old,new,ref,refs_sha,coordinator)
    e=proposal["event"]
    digest,before=audit.heads()
    if digest!=refs_sha or before.get(REF)!=registry or before.get("refs/heads/main")!=main or before.get(ref)!=new:raise ValueError("approved refs stale")
    baseline_bytes=audit.file(registry,REG)
    if hashlib.sha256(baseline_bytes).hexdigest()!=proposal.get("registry_sha256"):raise ValueError("baseline registry hash changed")
    baseline=strict_json(baseline_bytes)
    path_records=e.get("changed_paths")
    if not isinstance(path_records,list) or not path_records or any(not isinstance(x,dict) or not isinstance(x.get("path"),str) for x in path_records):raise ValueError("invalid approved paths")
    paths=[x["path"] for x in path_records]
    append=e.get("finalizer_fiche_append")
    if append is not None and not isinstance(append,dict):raise ValueError("invalid append record")
    fresh=propose(audit,key,registry,main,old,new,ref,refs_sha,paths,e["reason"],coordinator=coordinator,
                  finalizer_append_sha256=None if append is None else append.get("normalized_append_sha256"),
                  canonical_main_plan="main_plan_normalization" in e)
    validate_reconstructed(proposal,fresh,key,old,new,baseline)
    digest,heads=audit.heads()
    if digest!=refs_sha or heads!=before:raise ValueError("refs drift before commit")
    commit=writer.make(registry,proposal["proposed_registry"])
    # Make the actual object contract explicit, not just trust writer interface.
    if writer.get("rev-list","--parents","-n","1",commit).split()!=[commit,registry]:raise ValueError("invalid local transaction parent")
    if writer.get("ls-tree","-r","--name-only",commit).splitlines()!=[REG]:raise ValueError("invalid local transaction tree")
    if strict_json(writer.run("show",commit+":"+REG).stdout)!=proposal["proposed_registry"]:raise ValueError("invalid local transaction registry bytes")
    digest,heads=audit.heads()
    if digest!=refs_sha or heads!=before:raise ValueError("refs drift before CAS")
    # Normal fast-forward push only. Never force, never auto-retry a stale proposal.
    transport_failure=False
    try:
        p=writer.publish(commit);transport_failure=p.returncode!=0
    except (OSError,subprocess.SubprocessError,RuntimeError):
        transport_failure=True
    # Always reconcile ambiguous/successful transport with remote receipt.
    try:
        tip,observed=writer.read()
        ok=tip is not None and (tip==commit or writer.run("merge-base","--is-ancestor",commit,tip,check=False).returncode==0)
    except (OSError,subprocess.SubprocessError,RuntimeError,ValueError) as err:
        raise ValueError("uncertain remote receipt; do not retry old proposal") from err
    if tip is None:raise ValueError("registry disappeared after CAS; do not retry old proposal")
    actual=observed.get("entries",{}).get(key)
    expected=proposal["proposed_registry"]["entries"][key]
    if not (ok and actual==expected and (tip!=commit or observed==proposal["proposed_registry"])):
        raise ValueError("CAS not verified or concurrent advance; do not retry old proposal")
    try:
        after_digest,after=audit.heads()
    except (OSError,subprocess.SubprocessError,RuntimeError,ValueError) as err:
        return {"applied":True,"commit":commit,"verified_registry_tip":tip,"key":key,"main_pin":main,"new_candidate_pin":new,"nonce":e["nonce"],"transport_recovered":transport_failure,"other_refs_changed_after_push":None,"post_refs_sha256":None,"post_ref_check":"unavailable; receipt verified, audit refs separately"}
    other_before={k:v for k,v in before.items() if k!=REF}
    other_after={k:v for k,v in after.items() if k!=REF}
    return {"applied":True,"commit":commit,"verified_registry_tip":tip,"key":key,"main_pin":main,"new_candidate_pin":new,"nonce":e["nonce"],"transport_recovered":transport_failure,"other_refs_changed_after_push":other_after!=other_before,"post_refs_sha256":after_digest,"post_registry_tip":after.get(REF),"registry_advanced_after_receipt":after.get(REF)!=tip}

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin");a.add_argument("--proposal",type=P,required=True)
    for k in ("expected-proposal-sha256","key","expected-registry","expected-main","expected-old","expected-new","candidate-ref","expected-refs-sha256"):a.add_argument("--"+k,required=True)
    a.add_argument("--coordinator",choices=("coordinateur",),required=True);a.add_argument("--confirm-coordinator-apply",action="store_true");a.add_argument("--confirm-frozen-and-protected",action="store_true");x=a.parse_args()
    print(json.dumps(apply_reviewed_revision(AuditGit(x.repo,x.remote),WriteGit(x.repo,x.remote),x.proposal.read_bytes(),x.expected_proposal_sha256,x.key,x.expected_registry,x.expected_main,x.expected_old,x.expected_new,x.candidate_ref,x.expected_refs_sha256,x.coordinator,x.confirm_coordinator_apply,x.confirm_frozen_and_protected),indent=2))
if __name__=="__main__":main()

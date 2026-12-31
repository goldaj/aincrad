"""Coordinator-only APPLY of reviewed, superseded historical reconciliation.

Synthetic testing only until separately reviewed. No retry; normal FF CAS.
"""
import argparse,json,pathlib,re,subprocess
from claim_known_candidate import parse,require,external_output,inventory_proof,validate_reconstructed_strict,MAIN
from reconcile_superseded_known_candidate import plan_reconcile_superseded,regular_blob
from reconcile_known_candidate import canonical,PIN
from snapshot_exclusions import Git as AuditGit,REF,REG,sha
from reservations import Git as WriteGit
from apply_reconciliation import without_registry
P=pathlib.Path
EXPECTED_KEYS=("old_glb_sha256","new_glb_sha256","plan_raw_sha256","qa_registry_sha256","qa_proof_sha256")

def apply_reviewed_superseded(audit,writer,raw,proposal_sha,key,registry,main,old,new,source_ref,refs_sha,inventory,expected,confirm=False):
    require(confirm is True,"explicit coordinator approval and exact-ref protection attestation required")
    require(sha(raw)==proposal_sha,"reviewed proposal SHA mismatch")
    proposal=parse(raw)
    require(isinstance(proposal.get("event"),dict) and proposal.get("dry_run_only") is True,"invalid approved proposal")
    event=proposal["event"]
    require(isinstance(event.get("nonce"),str) and re.fullmatch(r"[0-9a-f]{32}",event["nonce"]) and type(event.get("utc_ns")) is int and event["utc_ns"]>0,"invalid approved event identity")
    digest,before=audit.heads()
    require(digest==refs_sha and before.get(REF)==registry and before.get(MAIN)==main and before.get(source_ref)==new,"approved refs stale")
    fresh=plan_reconcile_superseded(audit,key,registry,main,old,new,source_ref,event.get("reason"),inventory,expected)
    require(fresh["refs_sha256"]==refs_sha,"fresh refs changed")
    validate_reconstructed_strict(proposal,fresh,key)
    require(audit.heads()==(digest,before),"refs drift before commit")
    commit=writer.make(registry,proposal["proposed_registry"])
    require(isinstance(commit,str) and PIN.fullmatch(commit),"invalid local commit")
    require(audit.run("show","-s","--format=%P",commit).decode().strip()==registry,"local commit wrong parent")
    require(audit.run("ls-tree","--name-only",commit).decode().splitlines()==[REG],"local commit wrong tree")
    regular_blob(audit,commit,REG)
    require(canonical(parse(audit.file(commit,REG)))==canonical(proposal["proposed_registry"]),"local commit differs from approved registry")
    require(audit.heads()==(digest,before),"refs drift before CAS")
    try:
        push=writer.publish(commit) # normal fast-forward only
    except (OSError,RuntimeError,subprocess.SubprocessError) as error:
        raise ValueError("push outcome uncertain; verify manually, no retry") from error
    # Always read remote after attempted push, even when return code is nonzero.
    try:
        tip,observed=writer.read()
        require(isinstance(tip,str) and PIN.fullmatch(tip),"registry disappeared after CAS")
        require(tip==commit or writer.run("merge-base","--is-ancestor",commit,tip,check=False).returncode==0,"CAS not verified: proposed commit not ancestral; do not retry")
        regular_blob(audit,tip,REG)
        exact=parse(audit.file(tip,REG))
        require(canonical(exact)==canonical(observed),"observed registry mismatch")
        expected_target=proposal["proposed_registry"]["entries"][key]
        actual_target=exact.get("entries",{}).get(key)
        require(canonical(actual_target)==canonical(expected_target),"CAS not verified: target entry/history changed; do not retry")
        if tip==commit:
            require(canonical(exact)==canonical(proposal["proposed_registry"]),"CAS registry contents differ; do not retry")
        after_digest,after=audit.heads()
        require(after.get(REF)==tip,"registry advanced during post-verification; do not retry")
    except (ValueError,OSError,RuntimeError,KeyError,AttributeError,TypeError,subprocess.SubprocessError) as error:
        raise ValueError("registry CAS outcome uncertain or concurrent advance; no retry: "+str(error)) from error
    unchanged=without_registry(after)==without_registry(before)
    # A verified application cannot be undone if unrelated refs changed after
    # the last pre-CAS observation; surface this separately, never retry.
    return {"applied_registry_verified":True,"only_registry_ref_changed":unchanged,"status":"verified" if unchanged else "verified_registry_but_other_refs_changed","commit":commit,"verified_registry_tip":tip,"descendant_observed":tip!=commit,"key":key,"main_pin":main,"historical_pin":old,"corrected_candidate_pin":new,"nonce":event["nonce"],"transport_recovered":push.returncode!=0,"post_refs_sha256":after_digest,"retry_authorized":False}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--repo",type=P,required=True);a.add_argument("--remote",default="origin")
    for n in ("key","registry","main","old","new","source-ref","expected-proposal-sha256","expected-refs-sha256",*(k.replace("_","-") for k in EXPECTED_KEYS)):a.add_argument("--"+n,required=True)
    for n in ("inventory-csv","inventory-summary","proposal","out"):a.add_argument("--"+n,type=P,required=True)
    a.add_argument("--confirm-coordinator-apply",action="store_true")
    x=a.parse_args()
    try:
        g=AuditGit(x.repo,x.remote)
        out=external_output(g,x.out)
        require(out.parent.is_dir() and not out.exists(),"exclusive result output requires existing parent and fresh file")
        expected={k:getattr(x,k) for k in EXPECTED_KEYS}
        result=apply_reviewed_superseded(g,WriteGit(x.repo,x.remote),x.proposal.read_bytes(),x.expected_proposal_sha256,x.key,x.registry,x.main,x.old,x.new,x.source_ref,x.expected_refs_sha256,inventory_proof(x.inventory_csv,x.inventory_summary),expected,x.confirm_coordinator_apply)
        try:
            with out.open("x",encoding="utf8") as file:json.dump(result,file,indent=2,ensure_ascii=False);file.write("\n")
        except OSError as error:
            print(json.dumps(result,indent=2))
            raise ValueError("registry outcome above verified, receipt write failed; do not retry") from error
        print(json.dumps(result,indent=2))
        return 0 if result["only_registry_ref_changed"] else 3
    except (ValueError,TypeError,KeyError,OSError,RuntimeError,AttributeError) as e:
        a.exit(2,"reconciliation apply refused or uncertain: "+str(e)+"\n")
if __name__=="__main__":raise SystemExit(main())

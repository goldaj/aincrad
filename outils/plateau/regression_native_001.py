"""Prospective regression receipt for the exact isolated QA HEAD; no retroactive mode."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,sys
from datetime import datetime,timezone
from preuve_qa_interieur_001 import sha,valid_key
SCHEMA='aincrad.regression_native_001/1'
LOGS=('sortie.log','erreurs.log','lanceur.stdout.log','lanceur.stderr.log')
def require(ok,msg):
    if not ok:raise ValueError(msg)
def read(p):return json.loads(Path(p).read_bytes())
def write(p,d):
    with Path(p).open('x',encoding='utf-8',newline='\n') as f:json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n')
def source_pin(repo,key,godot):
    from file_qa_interieurs_001 import identite_repo,empreintes
    return {'commit':identite_repo(repo),'arbre_jeu':hashlib.sha256(subprocess.check_output(['git','-C',str(repo),'ls-tree','-r','HEAD','--','jeu'])).hexdigest(),'godot_sha256':sha(godot),'empreintes':empreintes(repo,[key]),'outil_regression_sha256':sha(repo/'outils/plateau/regression_native_001.py')}
def command(repo,godot,reg,key):
    require(valid_key(key),'bad regression address')
    return [sys.executable,'-B',str(repo/'outils/horunka/controle_isole.py'),str(godot),str(reg),'--projet',str(repo/'jeu'),'--script',str(repo/'outils/plateau/verifier_acces_001.gd'),'--delai','1800','--','--jouer','--lieu='+key,'--cadre=tout','--profils=2','--soir=0','--sans-lanterne','--clavier']
def valid_logs(reg,key,n,code):
    require(code==0 and isinstance(n,int) and not isinstance(n,bool) and n>0,'failed regression or invalid count')
    require((reg/'erreurs.log').stat().st_size==0 and (reg/'lanceur.stderr.log').stat().st_size==0,'regression stderr nonempty')
    st=(reg/'sortie.log').read_text(encoding='utf-8')
    footer=re.findall(r'(?m)^Acc\u00e8s 001\s+(\d+) contr\u00f4les, (\d+) \u00e9carts\s*$',st)
    gates=re.findall(r'(?m)^Seuil (\S+)\s',st)
    require(footer==[(str(n),'0')] and gates==[key] and not re.search(r'(?im)^\s*(?:SCRIPT ERROR|SHADER ERROR|ERROR:|Parse Error|\u00e9cart )',st),'regression raw checks/door inconsistent')
    return {f:sha(reg/f) for f in LOGS}
def check_qa(repo,q,reg,key,n):
    require(valid_key(key) and isinstance(n,int) and not isinstance(n,bool) and n>0,'bad key/count')
    require(repo not in q.parents and repo not in reg.parents and q not in reg.parents and repo!=q and repo!=reg and q!=reg,'proofs must be isolated outside repository')
    qa=read(q/'plan.json');require(len(qa['cles'])==1 and valid_key(qa['cles'][0]) and qa['cles'][0]!=key and Path(qa['repo']).resolve()==repo,'plan scope or repository inconsistent')
    old=read(repo/'jeu/monde/interieurs_001_validation.json');require(key.upper() in old['validations'],'regression is not a previously validated address')
    godot=Path(qa['godot']).resolve(strict=True);origin=source_pin(repo,key,godot)
    require(origin['commit']==qa['commit'] and origin['godot_sha256']==qa['godot_sha256'],'regression wrong HEAD/engine')
    return qa,godot,origin

def expected_plan(repo,q,reg,key,n):
    qa,godot,origin=check_qa(repo,q,reg,key,n)
    return {'format':SCHEMA,'cle':key,'attendu':n,'qa_plan_sha256':sha(q/'plan.json'),'sources':origin,'commande':command(repo,godot,reg,key)}
def run(repo,q,reg,key,n):
    repo=repo.resolve(strict=True);q=q.resolve(strict=True);reg=reg.resolve();require(not reg.exists(),'regression output already exists')
    plan=expected_plan(repo,q,reg,key,n);pfile=reg.with_name(reg.name+'-plan-regression.json');write(pfile,plan)
    # The plan is written exclusively BEFORE launching. Existing log folders cannot be attested retrospectively.
    start=datetime.now(timezone.utc).isoformat();proc=subprocess.run(plan['commande'],cwd=repo,capture_output=True,check=False);end=datetime.now(timezone.utc).isoformat()
    reg.mkdir(exist_ok=True);(reg/'lanceur.stdout.log').write_bytes(proc.stdout);(reg/'lanceur.stderr.log').write_bytes(proc.stderr)
    require(expected_plan(repo,q,reg,key,n)==plan,'regression provenance changed during run')
    journal=valid_logs(reg,key,n,proc.returncode)
    data={'format':SCHEMA,'ordre':'plan_avant_execution','plan_sha256':sha(pfile),'plan':plan,'debut':start,'fin':end,'code':proc.returncode,'journaux':journal,'validation_artistique':False,'fusion_autorisee':False}
    # Copy the exact immutable plan into the result only after successful native run.
    (reg/'plan-regression.json').write_bytes(pfile.read_bytes());write(reg/'recu-regression.json',data)
    return data

def verify(repo,q,reg,key,n,expected_sha):
    repo=repo.resolve(strict=True);q=q.resolve(strict=True);reg=reg.resolve(strict=True)
    proof=reg/'recu-regression.json';pfile=reg/'plan-regression.json';prior=reg.with_name(reg.name+'-plan-regression.json')
    require(re.fullmatch('[0-9a-f]{64}',expected_sha or '') and sha(proof)==expected_sha,'regression receipt hash absent or wrong')
    receipt=read(proof);plan=read(pfile);require(receipt['format']==SCHEMA and receipt['ordre']=='plan_avant_execution' and sha(pfile)==receipt['plan_sha256']==sha(prior) and receipt['plan']==plan,'prospective plan missing or inconsistent')
    require(expected_plan(repo,q,reg,key,n)==plan,'regression source/command/QA plan changed')
    start=datetime.fromisoformat(receipt['debut']);end=datetime.fromisoformat(receipt['fin']);require(start.tzinfo is not None and end.tzinfo is not None and start<=end,'invalid time interval')
    require(receipt['journaux']==valid_logs(reg,key,n,receipt['code']) and receipt['fusion_autorisee'] is False and receipt['validation_artistique'] is False,'regression journals inconsistent')
    return receipt

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--qa',type=Path,required=True);p.add_argument('--regression',type=Path,required=True);p.add_argument('--cle',required=True);p.add_argument('--attendu',type=int,required=True);a=p.parse_args()
    try:
        run(a.repo,a.qa,a.regression,a.cle,a.attendu);print(sha(a.regression/'recu-regression.json'));return 0
    except (OSError,ValueError,TypeError,KeyError,subprocess.SubprocessError) as e:print(e,file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())

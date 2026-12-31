"""Isolated initial QA runner: default dry plan, never publish or certify artwork."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

FORMAT = 'aincrad.qa_interieurs_001/1'
KEY = r'(?:e[0-9]{5}|[rl][0-9]{4})'
SHA = r'[0-9a-f]{40}'
TAG = r'initial-[a-z0-9]+(?:-[a-z0-9]+)*'


def require(value, message):
    if not value:
        raise ValueError(message)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_bytes())


def git(repo, *args):
    return subprocess.check_output(['git', '-c', 'gc.auto=0', '-c', 'maintenance.auto=false', '-C', str(repo), *args], text=True, encoding='utf-8').strip('\n')


def clean(repo, base):
    require(git(repo, 'rev-parse', 'HEAD') == base and not git(repo, 'status', '--porcelain', '--untracked-files=all'), 'worktree HEAD or status incompatible')


def prior_count(folder, key, report_sha):
    report_path = folder / 'rapport.json'
    require(re.fullmatch(r'[0-9a-f]{64}', report_sha) and sha(report_path) == report_sha, 'prior report SHA mismatch')
    report = read(report_path)
    require(report['format'] == FORMAT and report['provenance_verifiee'] is True and re.fullmatch(SHA, report['commit']), 'prior report provenance invalid')
    house = report['maisons'][key]
    require(house['statut'] == 'revue_visuelle_requise', 'prior house not technically complete')
    phases = house['phases']
    require(len(phases) == 4 and {p['phase'] for p in phases} == {'geometrie', 'marche', 'jour', 'soir'}, 'prior report needs four distinct phases')
    require(all(p['cle'] == key and p['statut'] == 'technique_ok' and p['ecarts'] == 0 and p['recu']['code'] == 0 and p['recu']['commit'] == report['commit'] and p['recu']['empreintes_verifiees'] is True for p in phases), 'prior phase receipt invalid')
    walk = next(p for p in phases if p['phase'] == 'marche')
    count = walk['controles']
    require(type(count) is int and count > 0, 'prior walk count invalid')
    require(walk['preuves'] == walk['recu']['preuves'], 'prior walk proof mismatch')
    logs = folder / key / 'marche'
    for name in ('sortie.log', 'erreurs.log'):
        require(sha(logs / name) == walk['preuves'][name], 'prior walk log hash mismatch: ' + name)
    require((logs / 'erreurs.log').stat().st_size == 0, 'prior walk stderr not empty')
    raw = (logs / 'sortie.log').read_text(encoding='utf-8')
    footer = re.findall(r'(?m)^Acc\u00e8s 001\s+(\d+) contr\u00f4les, (\d+) \u00e9carts\s*$', raw)
    gates = re.findall(r'(?m)^Seuil (\S+)\s', raw)
    require(footer == [(str(count), '0')] and gates == [key] and not re.search(r'(?im)^\s*(?:SCRIPT ERROR|SHADER ERROR|ERROR:|Parse Error|\u00e9cart )', raw), 'prior raw walk log checks/door invalid')
    return count, report['commit']


def choose_branch(worktree, key, tag):
    first = 'dot/interieurs001-qa-pub-' + key
    def exists(branch):
        # Includes local and remote-tracking refs; never overwrite a failed branch.
        return bool(git(worktree, 'for-each-ref', '--format=%(refname)', 'refs/heads/' + branch, 'refs/remotes/origin/' + branch).splitlines())
    branch = first if not exists(first) else first + '-' + tag
    require(not exists(branch), 'initial/retry QA branch already exists')
    return branch


def isolation(path, roots):
    require(all(path != root and root not in path.parents for root in roots), 'proof or lock inside repository')


def spec_check(spec, key):
    require(isinstance(spec, list) and len(spec) == 1 and spec[0]['cle'] == key, 'spec must contain the selected address only')
    commits = spec[0]['commits']
    require(isinstance(commits, list) and commits and len(set(commits)) == len(commits) and all(re.fullmatch(SHA, c) for c in commits), 'explicit full candidate pins required')


def build_plan(a):
    require(re.fullmatch(KEY, a.cle) and re.fullmatch(KEY, a.prev) and a.cle != a.prev and re.fullmatch(SHA, a.base) and re.fullmatch(TAG, a.tag) and len(a.tag) <= 32, 'invalid key, base or retry tag')
    repo, work = a.repo.resolve(strict=True), a.worktree.resolve(strict=True)
    require(repo != work and git(repo, 'rev-parse', '--show-toplevel') and git(work, 'rev-parse', '--show-toplevel'), 'distinct repositories/worktrees required')
    clean(work, a.base)
    require(git(repo, 'rev-parse', a.base) == a.base, 'base absent in source')
    prior = a.prior_qa.resolve(strict=True)
    count, prior_head = prior_count(prior, a.prev, a.prior_report_sha)
    git(work, 'merge-base', '--is-ancestor', prior_head, a.base)
    registry = json.loads(git(work, 'show', a.base + ':jeu/monde/interieurs_001_validation.json'))
    require(a.prev.upper() in registry['validations'] and a.cle.upper() not in registry['validations'], 'prior address unvalidated or candidate already validated')
    spec = a.spec.resolve(strict=True)
    specification = read(spec)
    spec_check(specification, a.cle)
    for commit in specification[0]['commits']:
        require(git(repo, 'rev-parse', commit) == commit, 'candidate commit absent')
    engine = a.godot.resolve(strict=True)
    console = a.console.resolve(strict=True)
    stage, root, lock = a.staging_dir.resolve(strict=True), a.qa_dir.resolve(strict=True), a.gpu_lock.resolve()
    roots = (repo, work)
    for path in (stage, root, lock, prior):
        isolation(path, roots)
    require(lock.parent.is_dir(), 'shared explicit lock parent absent')
    paths = dict(manifest=stage / ('plan-' + a.tag + '.json'), staging=stage / ('stage-' + a.tag + '.json'), attestation=stage / ('attestation-import-' + a.tag + '.json'), qa=root / a.tag, regression=root / (a.tag + '-regression-' + a.prev), headless=root / (a.tag + '-headless.json'), stdout=root / (a.tag + '-import.stdout.log'), stderr=root / (a.tag + '-import.stderr.log'), appdata=root / (a.tag + '-appdata'), localappdata=root / (a.tag + '-localappdata'), receipt=root / (a.tag + '-runner-plan.json'), import_eol=root / (a.tag + '-import-eol'))
    require(not any(p.exists() for p in paths.values()) and not paths['regression'].with_name(paths['regression'].name + '-plan-regression.json').exists(), 'existing proof output; use fresh retry tag')
    require(not lock.exists() or getattr(a, 'under_lock', False), 'shared GPU lock occupied')
    return {'format': 'aincrad.runner_initial_001/1', 'candidate': a.cle, 'previous': a.prev, 'previous_walk_count': count, 'prior_commit': prior_head, 'prior_report_sha256': a.prior_report_sha, 'base': a.base, 'branch': choose_branch(work,a.cle,a.tag), 'spec_sha256': sha(spec), 'specification': specification, 'engine_sha256': sha(engine), 'console_sha256': sha(console), 'paths': {k:str(v) for k,v in paths.items()}, 'lock':str(lock), 'source':str(repo), 'worktree':str(work), 'engine':str(engine), 'console':str(console), 'validation_artistique':False, 'publication_autorisee':False}


def expected_remaps(candidate):
    paths = sorted(n+'.import' for n in candidate['artefacts'] if re.fullmatch(r'jeu/art/interieurs_001/[^/]+\.glb', n))
    require(1 <= len(paths) <= 2, 'unexpected GLB bank count')
    return paths


# Only old regular, unstaged, interior import descriptors may be recovered.
# Git's clean hash alone is insufficient: a filter could hide edits.
OLD_REMAP = r'jeu/art/interieurs_001/(?:e[0-9]{5}|[rl][0-9]{4})(?:_[A-Za-z0-9_-]+)?\.glb\.import'


def import_status(work):
    return sorted(git(work,'status','--porcelain','--untracked-files=all').splitlines())


def import_eol_probe(work, head, name):
    require(re.fullmatch(OLD_REMAP,name), 'unexpected import changes: '+name)
    path=work/name
    require(path.is_file() and not path.is_symlink() and path.resolve()==path, 'not a regular interior remap: '+name)
    tracked=git(work,'ls-files','--stage','--',name)
    blob=git(work,'rev-parse',head+':'+name)
    require(tracked=='100644 '+blob+' 0\t'+name and not git(work,'diff','--summary','--',name), 'remap index/mode changed: '+name)
    require(git(work,'check-attr','filter','--',name) in (name+': filter: unspecified',name+': filter: unset'), 'custom remap filter not permitted: '+name)
    raw=path.read_bytes()
    original=subprocess.check_output(['git','-C',str(work),'cat-file','blob',blob])
    require(raw!=original and raw.replace(b'\r\n',b'\n')==original.replace(b'\r\n',b'\n'), 'remap differs beyond CRLF/LF: '+name)
    require(git(work,'hash-object','--path='+name,str(path))==blob, 'remap normalized Git hash differs: '+name)
    return raw, {'path':name,'head_blob':blob,'raw_sha256':hashlib.sha256(raw).hexdigest(),'head_sha256':hashlib.sha256(original).hexdigest()}


def reconcile_import_remaps(work, head, expected, backup):
    """Keep exact bytes before narrowly restoring CRLF/LF-only tracked changes.

    Call only after a clean pinned stage, successful import and under the runner's
    exclusive worktree/GPU protocol. Unexpected edits stop before any restore.
    """
    work,backup=work.resolve(),backup.resolve()
    isolation(backup,[work]); require(not backup.exists(),'existing import EOL backup')
    require(git(work,'rev-parse','HEAD')==head,'import HEAD changed')
    expected_status=sorted('?? '+n for n in expected)
    current=import_status(work)
    if current==expected_status:
        return []
    extra=sorted(set(current)-set(expected_status))
    require(set(expected_status)<=set(current) and extra and all(x.startswith(' M ') for x in extra),'unexpected import changes')
    names=[x[3:] for x in extra]
    # Full validation before changing anything, even when a later file is bad.
    candidates=[import_eol_probe(work,head,n) for n in names]
    require(import_status(work)==current and git(work,'rev-parse','HEAD')==head,'import changed during EOL check')
    backup.mkdir()
    for raw,record in candidates:
        path=backup/record['path']; path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('xb') as f: f.write(raw); f.flush(); os.fsync(f.fileno())
        require(sha(path)==record['raw_sha256'],'import EOL backup verification failed')
    with (backup/'manifest.json').open('x',encoding='utf-8',newline='\n') as f:
        json.dump({'format':'aincrad.import_eol_backup/1','head':head,'files':[r for _,r in candidates]},f,indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())
    # Revalidate raw bytes, HEAD/index and status after backup, before restore.
    require(import_status(work)==current and git(work,'rev-parse','HEAD')==head,'import changed after EOL backup')
    require(all(import_eol_probe(work,head,r['path'])==(raw,r) for raw,r in candidates),'remap changed after EOL backup')
    git(work,'restore','--source='+head,'--worktree','--',*names)
    require(import_status(work)==expected_status and git(work,'rev-parse','HEAD')==head,'unexpected import changes after narrow restore')
    require(all(git(work,'hash-object','--path='+r['path'],str(work/r['path']))==r['head_blob'] for _,r in candidates),'restored remap normalized hash mismatch')
    return [r for _,r in candidates]


def execute(a, plan):
    work, repo = Path(plan['worktree']), Path(plan['source'])
    p = {k:Path(v) for k,v in plan['paths'].items()}
    lock = Path(plan['lock'])
    # Cooperative interprocess lock: every GPU user must honor the same path.
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        os.write(fd, str(os.getpid()).encode()); os.close(fd)
        a.under_lock = True
        require(build_plan(a) == plan, 'inputs changed before execution')
        with p['receipt'].open('x',encoding='utf-8',newline='\n') as f:
            json.dump(plan,f,ensure_ascii=False,indent=2); f.write('\n')
        env = os.environ.copy()
        env.update(APPDATA=str(p['appdata']), LOCALAPPDATA=str(p['localappdata']), XDG_DATA_HOME=str(p['appdata']), XDG_CONFIG_HOME=str(p['localappdata']))
        if a.pythonpath:
            env['PYTHONPATH'] = os.pathsep.join(str(x.resolve(strict=True)) for x in a.pythonpath)
        if a.dll_path:
            env['PATH'] = os.pathsep.join([*(str(x.resolve(strict=True)) for x in a.dll_path),env.get('PATH','')])
        def py(script,*args):
            subprocess.run([sys.executable,'-B',str(work/'outils/plateau'/script),*(str(x) for x in args)],cwd=work,env=env,check=True)
        py('staging_candidats_001.py','planifier','--repo',repo,'--base',a.base,'--specification',a.spec.resolve(),'--godot',plan['engine'],'--sortie',p['manifest'])
        require(sha(a.spec)==plan['spec_sha256'] and sha(plan['engine'])==plan['engine_sha256'] and sha(plan['console'])==plan['console_sha256'], 'input pins changed')
        manifest=read(p['manifest'])
        require(manifest['base']==a.base and len(manifest['candidats'])==1 and manifest['candidats'][0]['cle']==a.cle and manifest['candidats'][0]['commits']==plan['specification'][0]['commits'] and manifest['moteur']['sha256']==plan['engine_sha256'], 'staging manifest scope/pins mismatch')
        clean(work,a.base)
        git(work,'switch','-c',plan['branch'],a.base)
        py('staging_candidats_001.py','stager','--manifest',p['manifest'],'--worktree',work,'--preuve',p['staging'])
        stage=read(p['staging']); clean(work,stage['commit'])
        require(stage['base']==a.base and stage['branche']==plan['branch'] and stage['candidats']==manifest['candidats'], 'staged manifest pins mismatch')
        require(sha(plan['console'])==plan['console_sha256'], 'console binary changed')
        with p['stdout'].open('xb') as out, p['stderr'].open('xb') as err:
            cmd=[plan['console'],'--headless','--path',str(work/'jeu'),'--xr-mode','off','--audio-driver','Dummy','--editor','--import']
            subprocess.run(cmd,cwd=work,env=env,stdout=out,stderr=err,check=True,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
        require(p['stderr'].stat().st_size==0 and not re.search(rb'(?mi)^\s*(?:SCRIPT ERROR|SHADER ERROR|ERROR:|Parse Error)',p['stdout'].read_bytes()), 'Godot import error')
        remaps=expected_remaps(stage['candidats'][0])
        reconcile_import_remaps(work,stage['commit'],remaps,p['import_eol'])
        git(work,'add','--',*remaps); git(work,'diff','--cached','--check'); git(work,'commit','-m','Attest generated import remap of '+a.cle)
        head=git(work,'rev-parse','HEAD'); clean(work,head)
        py('file_qa_interieurs_001.py','planifier','--repo',work,'--godot',plan['engine'],'--sortie',p['qa'],a.cle)
        py('staging_candidats_001.py','attester-import','--manifest',p['manifest'],'--staging',p['staging'],'--plan-qa',p['qa']/'plan.json','--sortie',p['attestation'])
        py('rejouer_headless_001.py',p['qa'],a.cle,'--sortie',p['headless'])
        py('regression_native_001.py','--repo',work,'--qa',p['qa'],'--regression',p['regression'],'--cle',a.prev,'--attendu',plan['previous_walk_count'])
        clean(work,head)
        require(sha(plan['engine'])==plan['engine_sha256'], 'engine changed before GPU')
        py('executer_qa_une_maison_001.py',p['qa'],a.cle)
        py('file_qa_interieurs_001.py','agreger',p['qa'])
        clean(work,head)
    finally:
        lock.unlink()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for field in ('cle','prev','base','tag','prior-report-sha'):
        parser.add_argument('--'+field,required=True)
    for field in ('repo','worktree','prior-qa','spec','godot','console','staging-dir','qa-dir','gpu-lock'):
        parser.add_argument('--'+field,type=Path,required=True)
    parser.add_argument('--pythonpath',type=Path,action='append',default=[])
    parser.add_argument('--dll-path',type=Path,action='append',default=[])
    parser.add_argument('--executer',action='store_true',help='Run the local technical QA; default is dry-only. No publication.')
    args=parser.parse_args()
    try:
        plan=build_plan(args)
        print(json.dumps(plan,ensure_ascii=False,indent=2))
        if args.executer: execute(args,plan)
        return 0
    except (OSError,ValueError,TypeError,KeyError,subprocess.SubprocessError) as exc:
        print(exc,file=sys.stderr); return 2


if __name__=='__main__': raise SystemExit(main())

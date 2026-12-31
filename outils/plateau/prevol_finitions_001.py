"""Optional, isolated advisory audits of a pinned candidate, never native QA."""
from __future__ import annotations
import argparse, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

PIN="ccb2c9808140f52f61a4af037d98e40405419c5b"
TOOLS={"variation":("mesh_variation.py","mesh-variation-advisory/2","asset_sha256","contract_raw_sha256"),
       "topography":("mesh_region_topography_pinned.py","mesh-region-topography/2","glb_sha256","contract_sha256"),
       "seam":("mesh_seam_continuity.py","mesh-seam-continuity/1","asset_sha256","contract_sha256")}
DEP_NAMES={v[0] for v in TOOLS.values()}|{"interior_audit.py","mesh_intersections.py","mesh_support_gap.py","camera_diagnostic.py","scene_assets.py"}
HEX=re.compile(r"[0-9a-f]{64}\Z")

def req(ok,msg):
    if not ok: raise ValueError(msg)

def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()
def pairs(items):
    d={}
    for k,v in items:
        req(k not in d,"duplicate JSON key");d[k]=v
    return d

def parse(b):
    return json.loads(b.decode('utf8'),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
def bounded(p,max_size):
    with p.open('rb') as f:b=f.read(max_size+1)
    req(len(b)<=max_size,'input byte budget');return b

def write(p,o):
    with p.open('x',encoding='utf8',newline='\n') as f:json.dump(o,f,ensure_ascii=False,allow_nan=False,indent=2,sort_keys=True);f.write('\n')
def within(a,b):return a==b or b in a.parents

def verify_report(r,kind,asset,contract):
    _,schema,a,c=TOOLS[kind]
    req(isinstance(r,dict) and r.get('schema')==schema and r.get(a)==asset and r.get(c)==contract and 'error' not in r,'diagnostic provenance/schema mismatch')
    if kind=='variation':req(isinstance(r.get('groups'),list) and type(r.get('instances')) is int and r['instances']>=0,'missing variation results')
    elif kind=='topography':req(isinstance(r.get('regions'),dict) and bool(r['regions']),'missing topography results')
    else:req(isinstance(r.get('regions'),list) and bool(r['regions']) and r.get('advisory_only') is True,'missing seam results')

def verified_sources(toolkit,revision):
    m=parse(bounded(revision,65536));req(isinstance(m,dict) and set(m)=={'revision','files'} and m['revision']==PIN and isinstance(m['files'],dict) and set(m['files'])==DEP_NAMES,'invalid release manifest')
    out={}
    for name,want in m['files'].items():
        req(isinstance(want,str) and HEX.fullmatch(want),'invalid source digest')
        b=bounded(toolkit/name,2*1024*1024).replace(b'\r\n',b'\n');req(sha_bytes(b)==want,'toolkit source digest mismatch: '+name);out[name]=b
    return out

def run(stage,key,manifest,toolkit,output,revision):
    stage=stage.resolve();output=output.resolve();toolkit=toolkit.resolve();manifest=manifest.resolve()
    req(not output.exists() and not within(output,stage) and not within(stage,output) and not within(output,toolkit) and not within(toolkit,output),'fresh output outside stage/toolkit required')
    # Reject output under a Git checkout (including invoked tool's checkout),
    # even if the candidate is a detached scratch copy. No repository query or write.
    for ancestor in (output,*output.parents):
        req(not (ancestor/'.git').exists(),'output inside Git checkout forbidden')
    for ancestor in Path(__file__).resolve().parents:
        if (ancestor/'.git').exists():
            req(not within(output,ancestor) and not within(ancestor,output),'output intersects tool repository');break
    req(re.fullmatch(r'e[0-9]{5}|[rl][0-9]{4}',key) and key!='e00000','invalid ordinary key')
    glb=(stage/f'jeu/art/interieurs_001/{key}.glb').resolve();plan=(stage/f'jeu/monde/interieurs_001_additions/{key}.json').resolve()
    req(within(glb,stage) and within(plan,stage),'candidate escapes stage')
    raw=bounded(manifest,65536);m=parse(raw)
    req(isinstance(m,dict) and set(m)=={'schema','key','glb_sha256','plan_sha256','contracts'} and m['schema']=='aincrad.prevol-finitions/1' and m['key']==key,'invalid candidate manifest')
    req(all(isinstance(m[k],str) and HEX.fullmatch(m[k]) for k in ('glb_sha256','plan_sha256')),'invalid asset digest')
    req(glb.stat().st_size<=512*1024*1024,'GLB byte budget')
    plan_raw=bounded(plan,16*1024*1024);req(sha(glb)==m['glb_sha256'] and sha_bytes(plan_raw)==m['plan_sha256'],'candidate asset/plan SHA mismatch')
    p=parse(plan_raw);expected={'e':100000,'r':200000,'l':300000}[key[0]]+int(key[1:]);req(isinstance(p,dict) and p.get('format')=='aincrad.interieur/1' and type(p.get('id')) is int and p['id']==expected,'wrong plan identity')
    c=m['contracts'];req(isinstance(c,dict) and set(c)<=set(TOOLS),'unknown diagnostic')
    # No-contract path makes no claim and does not load external modules.
    src=verified_sources(toolkit,revision) if c else {}
    cs={}
    for kind,row in c.items():
        req(isinstance(row,dict) and set(row)=={'file','sha256','purpose'} and isinstance(row['purpose'],str) and 0<len(row['purpose'].strip())<=1024,'invalid diagnostic declaration')
        req(isinstance(row['file'],str) and re.fullmatch(r'[A-Za-z0-9_.-]+\.json',row['file']) and isinstance(row['sha256'],str) and HEX.fullmatch(row['sha256']),'contract must be sibling JSON and pinned')
        cp=(manifest.parent/row['file']).resolve();req(cp.parent==manifest.parent,'contract escapes manifest folder')
        b=bounded(cp,(16 if kind=='variation' else 1)*1024*1024);req(sha_bytes(b)==row['sha256'],'contract digest mismatch');contract=parse(b)
        req(isinstance(contract,dict) and contract.get('asset_sha256')==m['glb_sha256'] and contract.get('schema')==TOOLS[kind][1],'contract asset or schema mismatch');cs[kind]=(cp,b)
    output.mkdir(parents=True,exist_ok=False)
    mods=output/'toolkit';mods.mkdir()
    for n,b in src.items():(mods/n).write_bytes(b)
    (output/'candidate-manifest.json').write_bytes(raw)
    result={'schema':'aincrad.prevol-finitions-result/1','candidate':key,'glb_sha256':m['glb_sha256'],'plan_sha256':m['plan_sha256'],'manifest_sha256':sha_bytes(raw),'toolkit_revision':PIN if c else None,'toolkit_files':{n:sha_bytes(b) for n,b in src.items()},'diagnostics':{},'game_qa_passed':False,'visual_qa_passed':False,'publication_allowed':False,'advisory_only':True}
    # Python isolated mode avoids current-dir/PYTHONPATH injection; fixed exact script and copied contracts.
    stub="import sys,runpy;sys.path.insert(0,sys.argv[1]);sys.argv=sys.argv[2:];runpy.run_path(sys.argv[0],run_name='__main__')"
    for kind,(script,*_) in TOOLS.items():
        if kind not in c:result['diagnostics'][kind]={'status':'not_requested'};continue
        cp,b=cs[kind];dst=output/(kind+'-contract.json');dst.write_bytes(b);report=output/(kind+'-report.json')
        args=[sys.executable,'-I','-B','-c',stub,str(mods),str(mods/script),str(glb),str(dst)]
        if kind!='variation':args+=['--out',str(report)]
        t=time.monotonic();state={'status':'unavailable','purpose':c[kind]['purpose'],'contract_sha256':sha_bytes(b)}
        try:
            with (output/(kind+'-stdout.log')).open('xb') as so,(output/(kind+'-stderr.log')).open('xb') as se:
                proc=subprocess.run(args,stdout=so,stderr=se,cwd=output,timeout=300)
            state['returncode']=proc.returncode
            req(proc.returncode==0 and (output/(kind+'-stderr.log')).stat().st_size==0,'tool nonzero exit or stderr')
            if kind=='variation':report.write_bytes(bounded(output/(kind+'-stdout.log'),64*1024*1024))
            r=parse(bounded(report,64*1024*1024));verify_report(r,kind,m['glb_sha256'],sha_bytes(b))
            state.update(status='completed',report_sha256=sha(report))
        except (ValueError,OSError,subprocess.TimeoutExpired) as exc:state['reason']=str(exc)
        state['seconds']=round(time.monotonic()-t,6)
        for n in ('stdout','stderr'):
            f=output/(kind+'-'+n+'.log')
            if f.exists():state[n+'_sha256']=sha(f)
        result['diagnostics'][kind]=state
    try:
        stable=sha(glb)==m['glb_sha256'] and sha(plan)==m['plan_sha256'] and sha(manifest)==sha_bytes(raw) and all(sha(cp)==sha_bytes(b) for cp,b in cs.values()) and all(sha(mods/n)==sha_bytes(b) for n,b in src.items())
    except OSError:stable=False
    result['inputs_unchanged']=stable
    if not stable:
        for v in result['diagnostics'].values():
            if v['status']=='completed':v['status']='unavailable';v['reason']='input changed during run'
    write(output/'rapport.json',result)
    return 0 if stable and all(v['status']!='unavailable' for v in result['diagnostics'].values()) else 2

def main():
    a=argparse.ArgumentParser(description=__doc__)
    for x in ('stage','manifest','toolkit','sortie'):a.add_argument('--'+x,type=Path,required=True)
    a.add_argument('--key',required=True);n=a.parse_args()
    try:return run(n.stage,n.key,n.manifest,n.toolkit,n.sortie,Path(__file__).with_name('prevol_finitions_001_revision.json'))
    except (ValueError,OSError,TypeError,KeyError) as e:print(e,file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())

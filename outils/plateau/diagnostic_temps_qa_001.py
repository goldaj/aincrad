"""Read-only technical timing audit; never validates art or launches the engine."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import sys


def require(ok, message):
    if not ok: raise ValueError(message)


def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()


def read(path): return json.loads(path.read_bytes())
def epoch(value): return dt.datetime.fromisoformat(value).timestamp()
def seconds(a,b): return round(b-a,3)


def audit(qa):
    qa=qa.resolve(strict=True)
    report=read(qa/'rapport.json');plan=read(qa/'plan.json');head=report['commit']
    require(report['provenance_verifiee'] is True and plan['commit']==head and re.fullmatch(r'[0-9a-f]{40}',head),'provenance/commit mismatch')
    require(len(report['maisons'])==1,'one isolated house only')
    key,house=next(iter(report['maisons'].items()));require(re.fullmatch(r'(?:e\d{5}|[rl]\d{4})',key),'unknown address')
    phases=house['phases'];require([p['phase'] for p in phases]==['geometrie','marche','jour','soir'],'four phases in native order required')
    rows=[];previous_end=None
    for p in phases:
        phase=p['phase'];receipt=p['recu'];folder=qa/key/phase
        require(p['cle']==key and p['statut']=='technique_ok' and p['ecarts']==0 and receipt['commit']==head and receipt['code']==0 and receipt['empreintes_verifiees'] is True and set(p['preuves'])=={'sortie.log','erreurs.log'} and all(receipt['preuves'].get(n)==v for n,v in p['preuves'].items()),'phase receipt mismatch')
        start,end=epoch(receipt['debut']),epoch(receipt['fin']);elapsed=receipt['duree_s']
        require(type(elapsed) in (int,float) and end>start and elapsed>0 and abs(elapsed-(end-start))<1.,'receipt wall clock divergence')
        require(previous_end is None or start>=previous_end,'overlapping/reordered phases');previous_end=end
        images=p['images'];files=sorted((folder/'captures').glob('*.png'))
        require(len(files)==len(images) and set(images)=={q.name for q in files},'capture roster mismatch')
        expected={'sortie.log','erreurs.log'}|{'captures/'+n for n in images}
        require(set(receipt['preuves'])==expected,'unexpected evidence scope')
        for name,value in receipt['preuves'].items():
            require(re.fullmatch(r'(?:sortie\.log|erreurs\.log|captures/[A-Za-z0-9_-]+\.png)',name),'unsafe proof path')
            require(sha(folder/name)==value,'evidence SHA mismatch : '+name)
        require((folder/'erreurs.log').stat().st_size==0,'native stderr nonempty')
        for file in files:
            evidence=images[file.name];require(evidence['sha256']==receipt['preuves']['captures/'+file.name] and evidence['octets']==file.stat().st_size,'image evidence metadata mismatch')
        if phase in ('jour','soir'):require(files,'missing graphic evidence')
        else:require(not files,'unexpected headless images')
        row={'phase':phase,'receipt_seconds':elapsed,'wall_seconds':seconds(start,end),'images':len(files),'image_bytes':sum(q.stat().st_size for q in files),'checks':p['controles'],'observational_capture_mtime':None}
        if files:
            times=[q.stat().st_mtime for q in files]
            # Files may have been copied/touched, so this is strictly diagnostic;
            # do not silently clamp timestamps outside the actual receipt window.
            if start<=min(times)<=max(times)<=end:
                row['observational_capture_mtime']={'before_first_png_s':seconds(start,min(times)),'first_to_last_png_s':seconds(min(times),max(times)),'after_last_png_s':seconds(max(times),end)}
            else: row['mtime_unusable']='capture timestamp outside receipt window'
        rows.append(row)
    require(sum(x['checks'] for x in rows)==house['controles'] and sum(x['images'] for x in rows)==house['images'],'aggregate count mismatch')
    elapsed=sum(x['receipt_seconds'] for x in rows);graphic=sum(x['receipt_seconds'] for x in rows if x['phase'] in ('jour','soir'))
    return {'format':'aincrad.qa_timing_diagnostic/1','commit':head,'key':key,'rapport_sha256':sha(qa/'rapport.json'),'plan_sha256':sha(qa/'plan.json'),'phases':rows,'engine_seconds':round(elapsed,3),'graphics_seconds':round(graphic,3),'native_phase_wall_seconds':seconds(epoch(phases[0]['recu']['debut']),epoch(phases[-1]['recu']['fin'])),'graphic_ratio_of_engine':round(graphic/elapsed,5),'limits':['Capture mtimes are local observational timestamps, not authenticated event receipts.','Before first PNG includes boot, menu, route, frame stabilisation and PNG writing; not pure startup.','No automatic approval, no counterfactual gain estimate.'], 'validation_artistique':False,'fusion_autorisee':False}


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('qa',type=Path,nargs='+');args=ap.parse_args()
    try: print(json.dumps([audit(p) for p in args.qa],indent=2)); return 0
    except (OSError,ValueError,TypeError,KeyError) as exc: print(exc,file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())

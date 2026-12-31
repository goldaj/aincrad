"""Optional per-series finishing parameters and deterministic native shader variant.
No Blender/Godot execution. Old plans and original shader remain unchanged.
"""
from pathlib import Path
import argparse,math
FIELDS={'couche','echelle_uv','albedo','rugosite','relief','variation'}
COUCHES={0,2,3,4,5,8,9,20,21,22,23,25,42,43,44}
ANCHOR='uniform float phase_ailes=-1.;\n'
CALL='\tif(lieu>=2) logis(couche,p,uv,UV,a,v,veine,grain,masse,c,n,e,met,rug);\n'

def valid_value(x,lo,hi):return type(x) in (float,int) and math.isfinite(x) and lo<=x<=hi

def verifier(plan):
    if 'finitions_locales' not in plan:return
    fs=plan['finitions_locales'];series=plan.get('series',{})
    if type(fs) is not dict or not fs or not isinstance(series,dict) or not set(fs)<=set(series) or not 1<=len(fs)<=64:raise ValueError('invalid per-series finish selection')
    for key,v in fs.items():
        if not isinstance(key,str) or not key or key.startswith(('Appuis','Issues','Vitraux','Voiles')) or type(v) is not dict or set(v)!=FIELDS:raise ValueError('invalid finishing entry '+str(key))
        uv=v['echelle_uv'];c=v['couche']
        if type(c) is not int or c not in COUCHES or not isinstance(uv,list) or len(uv)!=2 or not all(valid_value(x,.25,16) for x in uv):raise ValueError('invalid finish target or UV scale '+key)
        for name,lo,hi in [('albedo',0,.25),('rugosite',-.25,.25),('relief',0,.03),('variation',0,1)]:
            if not valid_value(v[name],lo,hi):raise ValueError('invalid '+name+' '+key)

def variante(source):
    if source.count(ANCHOR)!=1 or source.count(CALL)!=1:raise ValueError('historical shader anchors changed; review variant manually')
    return source.replace(ANCHOR,ANCHOR+'\n#include "res://plateau/finition_locale_001.gdshaderinc"\n').replace(CALL,CALL+'\tif(lieu>=2) finition_locale(p,UV,couche,c,n,rug);\n')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--check',action='store_true');a=p.parse_args();d=a.repo/'jeu/plateau';b=d/'interieurs_001.gdshader';v=d/'interieurs_001_detail.gdshader';expected=variante(b.read_text(encoding='utf-8')).encode()
    if a.check:
        if v.read_text(encoding="utf-8").encode()!=expected:raise SystemExit('finish shader variant stale')
    else:
        with v.open('xb') as f:f.write(expected)
if __name__=='__main__':main()

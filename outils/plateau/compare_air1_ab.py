"""Strict no-registration pixel screen, exact native camera and shader metadata.
No adaptive thresholds, geometric alignment, cropping, masked exceptions, or
claim of visual qualification. Human/agent review of all matched images follows.
"""
from pathlib import Path
import argparse,json,math,sys
import numpy as np
from PIL import Image

LIMITS={'mean_abs':.5,'pixel_max_p99':3.,'fraction_over_8':.005}
METADATA={'format','cle','view','repeat','provider','plan_sha256','shader_sha256','fixed_shader_sha256','camera','fov','near','far','size','lights','quality','soir','uniform_names','uniform_values','texture_hashes','environment','reference_glb_sha256','native_import_sha256'}
def scalar_equal(a,b):
 if isinstance(a,bool) or isinstance(b,bool):return a==b
 if isinstance(a,(int,float)) and isinstance(b,(int,float)):return math.isfinite(a) and math.isfinite(b) and abs(a-b)<=1e-5
 if isinstance(a,list) and isinstance(b,list):return len(a)==len(b) and all(scalar_equal(x,y) for x,y in zip(a,b))
 if isinstance(a,dict) and isinstance(b,dict):return a.keys()==b.keys() and all(scalar_equal(a[k],b[k]) for k in a)
 return a==b

def pixel_metrics(a,b):
 if a.shape!=b.shape:raise ValueError('image shape mismatch; alignment forbidden')
 delta=np.abs(a.astype(np.int16)-b.astype(np.int16));mx=delta.max(axis=2)
 return {'mean_abs':float(delta.mean()),'rmse':float(np.sqrt(np.mean(delta.astype(np.float64)**2))),'pixel_max_p99':float(np.percentile(mx,99)),'fraction_over_8':float((mx>8).mean()),'exact_pixel_fraction':float((mx==0).mean()),'max_abs':int(mx.max())},mx

def passed(m):return all(m[k]<=v for k,v in LIMITS.items())
def load(p,provider):
 meta=json.loads(p.with_suffix('.json').read_text('utf8'));missing=METADATA-meta.keys()
 if missing or meta.get('format')!='aincrad.air1_ab/1' or meta.get('provider')!=provider:raise ValueError(f'wrong/missing metadata {p.name}: {missing}, provider={meta.get("provider")}')
 if p.stem!=f"{meta['cle']}-{meta['view']}-{meta['repeat']}" or str(meta['repeat']) not in ('1','2'):raise ValueError(f'filename/metadata mismatch {p.name}')
 if any(not isinstance(meta[k],str) or len(meta[k])!=64 for k in ('plan_sha256','shader_sha256','fixed_shader_sha256','reference_glb_sha256','native_import_sha256')):raise ValueError(f'missing shader/plan hash {p.name}')
 if not all(k in meta['texture_hashes'] and len(meta['texture_hashes'][k].get('sha256',''))==64 for k in ('bruit','pigments','normales','reponse','epaisseur')):raise ValueError(f'actual texture identity missing {p.name}')
 im=np.asarray(Image.open(p).convert('RGB'));assert [im.shape[1],im.shape[0]]==meta['size'],p.name
 return im,meta

def fields_diff(a,b,repeat=False):
 ignored={'provider'}|({'repeat'} if repeat else set())
 return [k for k in sorted(METADATA-ignored) if not scalar_equal(a[k],b[k])]

def compare(ref,air,out):
 ref=ref.resolve(strict=True);air=air.resolve(strict=True);out=out.resolve()
 if ref==air or any(out==p or out.is_relative_to(p) or p.is_relative_to(out) for p in (ref,air)):raise ValueError('dedicated disjoint result directory required')
 names={p.name for p in ref.glob('*.png')};other={p.name for p in air.glob('*.png')}
 if names!=other or not names:raise ValueError(f'incomplete picture set; native-only {sorted(names-other)} AIR-only {sorted(other-names)}')
 groups={p.rsplit('-',1)[0] for p in names}
 if names!={f'{g}-{i}.png' for g in groups for i in ('1','2')}:raise ValueError('exactly two predeclared repetitions required per view')
 out.mkdir(exist_ok=True,parents=True);rows=[];overall=True
 for g in sorted(groups):
  a1,ma1=load(ref/f'{g}-1.png','glb');a2,ma2=load(ref/f'{g}-2.png','glb');b1,mb1=load(air/f'{g}-1.png','air1');b2,mb2=load(air/f'{g}-2.png','air1')
  mismatches={'glb_repeats':fields_diff(ma1,ma2,True),'air_repeats':fields_diff(mb1,mb2,True),'cross_1':fields_diff(ma1,mb1),'cross_2':fields_diff(ma2,mb2)}
  data={'view':g,'metadata_mismatches':mismatches,'metrics':{}};metrics=data['metrics']
  if any(mismatches.values()):data['status']='METADATA_MISMATCH';overall=False
  else:
   for name,x,y in [('glb_repeat',a1,a2),('air_repeat',b1,b2),('cross_1',a1,b1),('cross_2',a2,b2)]:
    m,mx=pixel_metrics(x,y);metrics[name]=m
    # Difference false-colour diagnostic only; not used to calculate metrics.
    if name.startswith('cross'):
     heat=np.zeros((*mx.shape,3),dtype=np.uint8);heat[:,:,0]=np.minimum(mx.astype(np.int16)*8,255).astype(np.uint8);heat[:,:,1]=np.minimum(mx.astype(np.int16)*2,255).astype(np.uint8);Image.fromarray(heat).save(out/f'{g}-{name}-diff.png')
   if not all(passed(metrics[k]) for k in ('glb_repeat','air_repeat')):data['status']='TEMPORAL_INSTABILITY';overall=False
   elif not all(passed(metrics[k]) for k in ('cross_1','cross_2')):data['status']='PIXEL_DIFFER';overall=False
   else:data['status']='PIXEL_SCREEN_PASS_REVIEW_REQUIRED'
  rows.append(data)
 report={'schema':'aincrad.air1_ab_comparison/1','limits':LIMITS,'views':len(rows),'screen_pass':overall,'review_required':True,'rows':rows};(out/'rapport.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');return report

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('glb',type=Path);p.add_argument('air1',type=Path);p.add_argument('output',type=Path);a=p.parse_args();r=compare(a.glb,a.air1,a.output);print(json.dumps({k:v for k,v in r.items() if k!='rows'},indent=2));sys.exit(0 if r['screen_pass'] else 2)
if __name__=='__main__':main()

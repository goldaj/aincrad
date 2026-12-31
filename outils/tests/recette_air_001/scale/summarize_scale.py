"""Summarize frozen sample of real GLB candidates and isolated Godot CPU measurements."""
import argparse,pathlib,json,statistics,collections
P=pathlib.Path
def report(root):
 d=json.loads((root/'candidate-glb-metadata.json').read_text());sizes=collections.defaultdict(dict)
 for x in d.values():
  for f in x.get('glb',[]):sizes[f['name']][f['blob']]=f['size']
 per_id=[max(v.values()) for v in sizes.values()]
 out={'scope_potential':19791,'sample_ids':len(sizes),'sample_revisions':sum(len(v) for v in sizes.values()),'glb_sample':{'min':min(per_id),'max':max(per_id),'median':statistics.median(per_id),'mean':statistics.mean(per_id),'conditional_full_bytes':statistics.mean(per_id)*19791},'providers':{},'method':'Non-probabilistic sample, not estimate with confidence interval'}
 for m in ['glb','air','cache']:
  runs=[json.loads((root/f'{m}-{i}.json').read_text()) for i in (1,2,3)];a={'processes':len(runs),'steps':sum(len(x['steps']) for x in runs),'peak_rss_mib':statistics.median(x['peak_rss_mib'] for x in runs),'cpu_s':statistics.median(x['cpu_user_seconds']+x['cpu_system_seconds'] for x in runs),'wall_s':statistics.median(x['elapsed_process_seconds'] for x in runs),'per_house':{}}
  for k in ('e00003','e00004','e00016'):
   a['per_house'][k]={}
   for w in (False,True):
    z=[i for x in runs for i in x['steps'] if i['key']==k and i['warm']==w]
    a['per_house'][k]['warm' if w else 'cold']={'n':len(z),**{f:statistics.median(i[f] for i in z) for f in ('provider_ms','assembly_ms','teardown_ms','live_mem_mib','released_mem_mib')}}
  out['providers'][m]=a
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('results',type=P);a=p.parse_args();print(json.dumps(report(a.results),indent=2))

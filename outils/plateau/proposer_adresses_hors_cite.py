"""Dry-only frozen B namespace proposal. No runtime or registry mutation."""
import argparse,csv,hashlib,json,pathlib,re,io,collections
CSV_SHA='9f5d6506e5dbe856751205d2abab801f652bbbbc01895c060104ec6260135513'
ORIGINS_SHA='7ebfd1de9a8b971d8fd0ccff7cd267005aabf456d6705739a8b1ee7fcda0dbef'
BASE_PIN='47ee5d0aea41d0c3c2e692e39b3b2c8ba2925842'
COUNTS={'Medai':10,'Rezeru':8,'Tolbana':28}
P=pathlib.Path
def sha(b):return hashlib.sha256(b).hexdigest()
def propose(raw,cite_origins=None,occupied_ids=None,expected_sha=CSV_SHA,origin_sha=ORIGINS_SHA,counts=COUNTS):
 if sha(raw)!=expected_sha:raise ValueError('baseline CSV changed; explicit review required')
 rows=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))));cand=[x for x in rows if x['status']=='candidat'];origins=sorted(x['origin']for x in cand)
 if len(origins)!=len(set(origins))or not all(re.fullmatch(r'E\d{5}',x)for x in origins)or sha(('\n'.join(origins)+'\n').encode())!=origin_sha or dict(collections.Counter(x['region']for x in cand))!=counts:raise ValueError('scope changed')
 if cite_origins is not None and set(origins)&{x.upper()for x in cite_origins}:raise ValueError('outside origins overlap city')
 result=[]
 for x in sorted(cand,key=lambda y:y['origin']):
  rank=int(x['origin'][1:]);i=400000+rank
  if occupied_ids is not None and i in occupied_ids:raise ValueError('proposed runtime ID collision')
  y={'proposed_key':'b'+x['origin'][1:],'proposed_runtime_id':i,'original_origin':x['origin'],'region':x['region'],'model':x['model'],'bank':x['bank'],'status':'proposal_only','source_provenance':x['provenance'],'existing_key':x['known_key'],'reconcile_from_previous_proposed_id':int(x['proposed_entrance_id']),'coordinates':{k:x[k]for k in ('game_x','game_y','game_z','angle_rad','sx','sy','sz','threshold_x','threshold_y','threshold_z','door_width','door_height','outward_x','outward_z','shell_width','shell_depth','storeys','ground_storey_height','upper_storey_height','wall_height')},'needs_independent_door_and_walk_QA':True};result.append(y)
 assert len({x['proposed_key']for x in result})==len(result)==len({x['proposed_runtime_id']for x in result})
 return {'schema':'aincrad.hors_cite_b_proposal/1','dry_run_only':True,'source_pin':BASE_PIN,'csv_sha256':expected_sha,'origin_sha256':origin_sha,'counts':counts,'cite_overlap_checked':cite_origins is not None,'runtime_id_collision_checked':occupied_ids is not None,'candidate_count':len(result),'scope_other_statuses':dict(collections.Counter(x['status']for x in rows if x['status']!='candidat')),'entries':result}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--csv',type=P,required=True);p.add_argument('--cite-keys',type=P);p.add_argument('--occupied-ids',type=P);p.add_argument('--out',type=P,required=True);x=p.parse_args();d=propose(x.csv.read_bytes(),set(json.loads(x.cite_keys.read_bytes()))if x.cite_keys else None,set(json.loads(x.occupied_ids.read_bytes()))if x.occupied_ids else None)
 with x.out.open('x',encoding='utf-8')as f:json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n')
 print(d['candidate_count'],d['counts'],d['cite_overlap_checked'],d['runtime_id_collision_checked'])
if __name__=='__main__':main()

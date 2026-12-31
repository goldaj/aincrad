"""Frozen 100-entry transport benchmark: 3 real AIR1 houses + 97 synthetic sentinels.
Sentinels are artificial stress data, not playable houses or quality claims.
"""
from __future__ import annotations
import argparse,concurrent.futures,gzip,hashlib,json,pathlib,random,shutil,struct,sys,time,os
from paquet_air1_local import *
try:import resource
except ImportError:resource=None
# Benchmark-only comparator, not an installer dependency.
try:import bench_air1_storage as solid
except ImportError:
 sys.path.append(str(P(__file__).resolve().parents[1]/'compression-air1'));import bench_air1_storage as solid

def sentinel(i):
 rng=random.Random(31012026+i);count=[200,600,1500,3000,6000][(i-1)%5];num=2+(i%3);blocks={};payload=bytearray();aliases={}
 for j in range(num):
  # Structured, varied command-like records, no geometry, no Appuis, explicit sentinel.
  rows=[]
  for k in range(count):
   rows.append([k%23,[round(rng.uniform(-7.,7.),3),round(rng.uniform(.1,5.5),3),round(rng.uniform(-12.,0.),3)],[round(rng.uniform(.01,2.0),4) for _ in range(3)],rng.randrange(18),rng.randrange(256),f'motif_synthetic_{k%17}'])
  raw=canonical({'synthetic':True,'not_house':True,'seed':i,'block':j,'kind':'sentinel_stress','records':rows});key=sha(raw);z=gzip.compress(raw,9,mtime=0);blocks[key]={'offset':len(payload),'bytes':len(z),'raw_bytes':len(raw),'sha256':sha(z)};payload.extend(z);aliases[f'SENTINEL_{i}_{j}']=key
 head=canonical({'format':'aincrad.recette-air/1','source_sha256':sha(canonical([i,num,count])),'source':'synthetic stress sentinel NOT house','plan_fields':{'format':'aincrad.synthetic-sentinel/1','id':900000+i,'synthetic':True,'seed':i},'sample':'SENTINEL_NOT_HOUSE','aliases':aliases,'entries':blocks,'payload_bytes':len(payload),'engine_contract':'none - synthetic storage fixture'})
 return b'AIR1'+struct.pack('<I',len(head))+head+payload

def fixture(src,dst):
 dst.mkdir();m=jload((src/'air1-panel.json').read_bytes());native={}
 for cle,e in m['entries'].items():
  b=(src/e['file']).read_bytes();assert sha(b)==e['sha256'];(dst/e['file']).write_bytes(b);native[cle]=e
 native_manifest=dst/'native-only.json';native_manifest.write_bytes(canonical(m))
 entries=native.copy()
 for i in range(1,98):
  cle=f'sentinel_{i:04d}';b=sentinel(i);(dst/f'{cle}.air').write_bytes(b);entries[cle]={'file':cle+'.air','sha256':sha(b),'synthetic':True}
 f=dst/'fixture.json';f.write_bytes(canonical({'format':'aincrad.air1_offline_fixture/1','entries':entries,'explicit_warning':'97 synthetic sentinels from fixed seeds, NOT houses'}));return f,native_manifest,entries

def expect_error(fn,token):
 try:fn()
 except Exception as e:
  if token.lower() not in str(e).lower():raise AssertionError((token,type(e).__name__,str(e))) from e
  return str(e)
 raise AssertionError('unexpected success: '+token)

def run(src,out):
 out.mkdir(exist_ok=False);source=out/'source';t=time.perf_counter();m,native_m,entries=fixture(src,source);gen_s=time.perf_counter()-t
 archive=out/'panel100.ad01';t=time.perf_counter();build=pack(m,archive,allow_synthetic=True);build_s=time.perf_counter()-t
 # Native-only baseline with same transport format, no sentinels.
 real_archive=out/'real3.ad01';t=time.perf_counter();real=pack(native_m,real_archive);real_build_s=time.perf_counter()-t
 t=time.perf_counter();cat=Catalog(archive,build['index_sha256']);open_s=time.perf_counter()-t;open_bytes=cat.bytes_read
 t=time.perf_counter();assert sha_file(archive)==build['package_sha256'];full_sha_s=time.perf_counter()-t
 expected={k:v['sha256'] for k,v in entries.items()};cache=out/'cache';chosen=['e00003','sentinel_0005','e00004','sentinel_0050','e00016','sentinel_0097'];rows=[]
 for cle in chosen:
  # Logical cold: destination absent, OS page cache not flushed.
  row=cat.restore(cle,cache,allow_synthetic=True);assert row['sha256']==expected[cle] and row['archive_bytes_read']==cat.entries[cle]['chunk_bytes'];row['phase']='logical_cold';rows.append(row)
  row=cat.restore(cle,cache,allow_synthetic=True);assert row['status']=='hit' and row['archive_bytes_read']==0;row['phase']='warm';rows.append(row)
 # Restart with fresh Catalog, same existing verified cache.
 cat2=Catalog(archive,build['index_sha256']);restart=cat2.restore('e00003',cache);assert restart['status']=='hit' and restart['archive_bytes_read']==0
 # Interrupted staging partial is ignored, never used as cache hit.
 partial=cache/'.sentinel_0096.abandoned.partial';partial.write_bytes(b'half-written independent test');resumed=cat.restore('sentinel_0096',cache,True);assert resumed['status']=='installed' and partial.read_bytes()==b'half-written independent test'
 # Safe manifest only native restored entries; sentinel never activated.
 active=cache/'active-native.json';cat.native_manifest(['e00003','e00004','e00016'],cache,active);valid=jload(active.read_bytes());assert len(valid['entries'])==3
 negative={}
 negative['sentinel_default_refusal']=expect_error(lambda:cat.restore('sentinel_0001',cache),'synthetic')
 negative['sentinel_manifest_refusal']=expect_error(lambda:cat.native_manifest(['sentinel_0005'],cache,cache/'bad-active.json'),'sentinel')
 negative['manifest_not_overwritten']=expect_error(lambda:cat.native_manifest(['e00003'],cache,active),'divergent')
 # Cache corruption retained. Separate recovery directory installs original.
 stale=cache/'e00004.air';bad=bytearray(stale.read_bytes());bad[-1]^=1;stale.write_bytes(bad)
 negative['corrupt_cache_refused']=expect_error(lambda:cat.restore('e00004',cache),'divergent');assert stale.read_bytes()==bad
 fresh=out/'repair';recovery=Catalog(archive,build['index_sha256']).restore('e00004',fresh);assert recovery['sha256']==expected['e00004']
 # Package with corrupted index refuses before any extraction.
 badheader=out/'bad-header.ad01';shutil.copyfile(archive,badheader)
 with badheader.open('r+b') as f:f.seek(13);v=f.read(1);f.seek(13);f.write(bytes([v[0]^1]))
 negative['bad_index_refused']=expect_error(lambda:Catalog(badheader,build['index_sha256']),'identity')
 wrong=out/'bad-chunk.ad01';shutil.copyfile(archive,wrong);e=cat.entries['sentinel_0097']
 with wrong.open('r+b') as f:f.seek(cat.offset+e['offset']+e['chunk_bytes']//2);v=f.read(1);f.seek(-1,1);f.write(bytes([v[0]^1]))
 broken=Catalog(wrong,build['index_sha256']);negative['bad_selected_chunk_refused']=expect_error(lambda:broken.extract('sentinel_0097',True),'chunk hash');assert sha(broken.extract('e00003'))==expected['e00003'] # untouched entries remain recoverable
 negative['package_changed_after_open']=None
 with wrong.open('ab') as f:f.write(b'x')
 negative['package_changed_after_open']=expect_error(lambda:broken.extract('e00003'),'changed')
 # Two local installers same key: one publish, the other only exact hit; no overwrite.
 concurrent_cache=out/'concurrent'
 def worker(_):return Catalog(archive,build['index_sha256']).restore('sentinel_0088',concurrent_cache,True)
 with concurrent.futures.ThreadPoolExecutor(2) as pool:race=list(pool.map(worker,range(2)))
 assert all(x['sha256']==expected['sentinel_0088'] for x in race) and sum(x['status']=='installed' for x in race)==1
 # Every entry verified byte-for-byte, one at a time, without retaining prior output.
 all_files_s=time.perf_counter();all_exact=0;total_bytes=0;all_cat=Catalog(archive,build['index_sha256'])
 for cle in sorted(entries):
  b=all_cat.extract(cle,allow_synthetic=True)
  assert b==(source/entries[cle]['file']).read_bytes();all_exact+=1;total_bytes+=len(b)
 all_roundtrip_s=time.perf_counter()-all_files_s
 # Separate solid XZ baseline with identical 100 fixture bytes (not runtime).
 reference={cle:solid.parse_air((source/e['file']).read_bytes()) for cle,e in entries.items()};t=time.perf_counter();packed,solid_raw,unique=solid.solid_pack(reference,'xz6',True);solid_pack_s=time.perf_counter()-t;t=time.perf_counter();reconstructed=solid.solid_unpack(packed);solid_restore_s=time.perf_counter()-t
 assert all(reconstructed[cle]==reference[cle]['air'] for cle in entries);solid_size=len(packed);del reconstructed,reference,packed
 report={'schema':'aincrad.air1_offline_bench/1','real_houses':3,'synthetic_sentinels':97,'total_entries':100,'fixture_generation_s':gen_s,'pack100':{**build,'pack_s':build_s},'real3':{**real,'pack_s':real_build_s,'entries':{k:{'air_bytes':v['air_bytes'],'chunk_bytes':v['chunk_bytes']} for k,v in Catalog(real_archive,real['index_sha256']).entries.items()}},'source_air_bytes':total_bytes,'synthetic_air_bytes':sum(cat.entries[k]['air_bytes'] for k in entries if k.startswith('sentinel_')),'index_open_s':open_s,'index_open_bytes':open_bytes,'full_package_sha_check_s':full_sha_s,'cold_warm':rows,'restart_hit':restart,'interruption_recovery':resumed,'corruption_recovery_new_cache':recovery,'negative_checks':negative,'concurrent':race,'all_entries_exact':all_exact,'all_roundtrip_s':all_roundtrip_s,'all_archive_bytes_read':all_cat.bytes_read,'solid_xz100':{'bytes':solid_size,'decompressed_frame_bytes':solid_raw,'unique_blocks':unique,'pack_s':solid_pack_s,'restore_all_s':solid_restore_s,'roundtrip_exact':True},'indexed_overhead_vs_solid_pct':100*(build['package_bytes']/solid_size-1),'benchmark_peak_rss_kib_includes_solid':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if resource else None,'limits':'97 artificial distinct sentinels have no native geometry, no playability, no inferred throughput for city; logical cache cold/warm, no OS disk cache flushing; pure offline test.'}
 (out/'report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n');print(json.dumps(report,indent=2,ensure_ascii=False));return report
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=P);p.add_argument('output',type=P);a=p.parse_args();run(a.source.resolve(strict=True),a.output.resolve())

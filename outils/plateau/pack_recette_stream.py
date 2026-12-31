"""AIR1: canonical header with authentic plan, versioned/deduplicated shape
commands, offset-bounded independent gzip blocks. No raw mesh positions or GLB.
Each unique shape is hashed and replayed once; aliases share ArrayMesh.
"""
import argparse,hashlib,json,gzip,struct,pathlib

def canonical(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode('utf-8')
def sha(x):return hashlib.sha256(x).hexdigest()
def pack(source,dest):
 raw=source.read_bytes();p=json.loads(raw);assert p['format']=='aincrad.recette-compacte/1';entries={};aliases={};payload=[];offset=0
 for name,shape in sorted(p['shape'].items()):
  # Hash includes commands, triangulation patterns, and optional shading residuals.
  # Thus aliasing cannot erase visible differences.
  serial=canonical(shape);tag=sha(serial);aliases[name]=tag
  if tag in entries:continue
  blob=gzip.compress(serial,compresslevel=9,mtime=0);entries[tag]=dict(offset=offset,bytes=len(blob),raw_bytes=len(serial),sha256=sha(blob));payload.append(blob);offset+=len(blob)
 header=dict(format='aincrad.recette-air/1',source_sha256=sha(raw),source=p['source'],plan_fields=p['plan_fields'],sample=p['sample'],aliases=aliases,entries=entries,payload_bytes=offset,engine_contract='Godot4 ArrayMesh native axes/UV2/material IDs')
 h=canonical(header);assert len(h)<1_000_000;dest.write_bytes(b'AIR1'+struct.pack('<I',len(h))+h+b''.join(payload))
 return dict(file_bytes=dest.stat().st_size,header_bytes=len(h),unique_shapes=len(entries),lots=len(aliases),maximum_lot_raw_bytes=max(v['raw_bytes']for v in entries.values()),sha256=sha(dest.read_bytes()))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);a=p.parse_args();print(json.dumps(pack(a.source,a.output),sort_keys=True))

"""Experimental localized GLB index partition; no artistic or engine validation.
Retain all original buffer bytes/accessors/attributes/nodes, append index-only
accessors. No opt-in returns exact original bytes. A keeps original material.
B shader is not embedded: a separate explicit native adapter must verify receipt.
"""
from __future__ import annotations
import argparse, copy, hashlib, json, math, struct
from pathlib import Path

SCHEMA = 'local-glass-split/1'
def sha(data): return hashlib.sha256(data).hexdigest()
def need(condition, message):
    if not condition: raise ValueError(message)
def integer(x): return type(x) is int and x >= 0

def unpack(data):
    need(len(data)>=28 and struct.unpack_from('<4sII',data)==(b'glTF',2,len(data)), 'invalid GLB header')
    n,t=struct.unpack_from('<I4s',data,12); need(t==b'JSON' and n%4==0 and 20+n+8<=len(data),'invalid JSON chunk')
    doc=json.loads(data[20:20+n]); off=20+n
    m,t=struct.unpack_from('<I4s',data,off); need(t==b'BIN\0' and off+8+m==len(data) and m%4==0,'invalid embedded BIN')
    buf=doc.get('buffers',[]); need(len(buf)==1 and 'uri' not in buf[0] and integer(buf[0].get('byteLength')) and 0<=m-buf[0]['byteLength']<=3,'only embedded single buffer')
    return doc,data[off+8:]
def pack(doc,bin_data):
    j=json.dumps(doc,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode(); j+=b' '*(-len(j)%4)
    bin_data+=b'\0'*(-len(bin_data)%4)
    return struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(bin_data))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(bin_data),b'BIN\0')+bin_data

def accessor(doc,binary,ix,kind):
    need(integer(ix) and ix<len(doc['accessors']),'accessor index')
    a=doc['accessors'][ix];vi=a.get('bufferView'); need(integer(vi) and vi<len(doc['bufferViews']) and not a.get('sparse') and not a.get('normalized') and not a.get('extensions'),'unsupported accessor')
    v=doc['bufferViews'][vi];need(v.get('buffer')==0 and not v.get('extensions'),'unsupported compressed/external buffer')
    if kind=='uv':
        need(a.get('type')=='VEC2' and a.get('componentType')==5126,'expected float VEC2 UV2'); f=struct.Struct('<2f')
    else:
        codes={5121:'B',5123:'H',5125:'I'};c=a.get('componentType');need(a.get('type')=='SCALAR' and c in codes,'expected unsigned indices');f=struct.Struct('<'+codes[c])
    start=v.get('byteOffset',0);length=v.get('byteLength');offset=a.get('byteOffset',0);stride=v.get('byteStride',f.size);count=a.get('count')
    need(all(integer(x) for x in (start,length,offset,stride,count)) and stride>=f.size and count>0 and start+length<=doc['buffers'][0]['byteLength'] and offset+(count-1)*stride+f.size<=length,'accessor extent')
    return [f.unpack_from(binary,start+offset+i*stride) for i in range(count)]

def declarations(plan, names):
    if 'verre_local' not in plan:return {}
    need(type(plan['verre_local']) is list and type(plan.get('series')) is dict,'invalid plan-local declaration')
    out={}
    for r in plan['verre_local']:
        need(type(r) is dict and set(r)=={'schema','scope','mesh_name','layer'} and r['schema']==SCHEMA and r['scope']=='local-decoration' and type(r['mesh_name']) is str and integer(r['layer']) and r['layer']<=65535,'invalid declaration')
        n=r['mesh_name'];lower=n.lower();need(lower.startswith('serie') and not any(x in lower for x in ('croisee','croisée','fenetre','fenêtre','window','huis','appuis')),'architectural/non-series target refused')
        need(n in names and n in plan['series'] and n not in out,'unknown/duplicate target');out[n]=r['layer']
    return out

def split(data,plan):
    # Legacy plan: exact bytes returned, no parsing or mutation.
    if 'verre_local' not in plan:return data,{'schema':SCHEMA,'source_sha256':sha(data),'output_sha256':sha(data),'targets':{},'preserved_exact_bytes':True}
    original,bin0=unpack(data);doc=copy.deepcopy(original)
    names=[m.get('name') for m in doc['meshes']];need(len(set(names))==len(names),'duplicate mesh names')
    targets=declarations(plan,names)
    if not targets:return data,{'schema':SCHEMA,'source_sha256':sha(data),'output_sha256':sha(data),'targets':{},'preserved_exact_bytes':True}
    # No unsupported compression/morph/skinned target silently accepted. Non-target meshes untouched.
    for node in doc.get('nodes',[]):
        if node.get('mesh') in [names.index(n) for n in targets]:need('skin' not in node,'skinned target refused')
    binary=bytearray(bin0); receipt={}
    def add_indices(ids):
        binary.extend(b'\0'*(-len(binary)%4));off=len(binary); c=5123 if max(ids)<=65535 else 5125;fmt='H' if c==5123 else 'I';raw=struct.pack('<'+fmt*len(ids),*ids);binary.extend(raw)
        v=len(doc['bufferViews']);doc['bufferViews'].append({'buffer':0,'byteOffset':off,'byteLength':len(raw),'target':34963})
        a=len(doc['accessors']);doc['accessors'].append({'bufferView':v,'byteOffset':0,'componentType':c,'count':len(ids),'type':'SCALAR','min':[min(ids)],'max':[max(ids)]});return a
    for name,layer in targets.items():
        mesh=doc['meshes'][names.index(name)];need(not mesh.get('weights') and not mesh.get('extensions'),'unsupported mesh weights/extensions')
        prims=[];reports=[];total=0
        for i,p in enumerate(mesh['primitives']):
            need(p.get('mode',4)==4 and 'indices'in p and not p.get('extensions') and not p.get('targets'),'indexed rigid triangles required')
            attrs=p.get('attributes',{});need('POSITION'in attrs and 'TEXCOORD_1'in attrs,'POSITION and UV2 required')
            uv=accessor(original,bin0,attrs['TEXCOORD_1'],'uv'); n=original['accessors'][attrs['POSITION']]['count'];need(len(uv)==n,'vertex/UV count mismatch')
            # Exact source float code; absolutely no quantization tolerance.
            need(all(math.isfinite(x) and math.isfinite(y) and 0<=x<=65535 and x==math.floor(x) for x,y in uv),'noninteger/nonfinite source UV2 layer')
            ids=[v[0] for v in accessor(original,bin0,p['indices'],'index')];need(len(ids)%3==0 and all(0<=v<n for v in ids),'invalid index range')
            groups=[[],[]];assignment=[]
            for k in range(0,len(ids),3):
                tri=ids[k:k+3]; codes={int(uv[v][0]) for v in tri};need(len(codes)==1,'mixed layer triangle');part=int(next(iter(codes))==layer); assignment.append(part);groups[part].extend(tri)
            surfaces=[]
            for part,g in enumerate(groups):
                if not g:continue
                q=copy.deepcopy(p)
                if len(g)!=len(ids):q['indices']=add_indices(g)
                surfaces.append({'part':'glass' if part else 'opaque','output_primitive':len(prims),'triangle_count':len(g)//3,'indices_sha256':sha(struct.pack('<'+'I'*len(g),*g))})
                prims.append(q)
            reconstructed=[];offsets=[0,0]
            for part in assignment:
                start=offsets[part];reconstructed+=groups[part][start:start+3];offsets[part]+=3
            need(reconstructed==ids,'assignment parity')
            reports.append({'source_primitive':i,'layer_codes':sorted({int(v[0]) for v in uv}),'assignment':assignment,'surfaces':surfaces,'source_indices_sha256':sha(struct.pack('<'+'I'*len(ids),*ids))});total+=len(groups[1])//3
        need(total>0,'explicit layer not present')
        mesh['primitives']=prims;receipt[name]={'layer':layer,'source_primitives':reports,'glass_triangles':total}
    doc['buffers'][0]['byteLength']=len(binary)
    out=pack(doc,bytes(binary)); unpack(out)
    return out,{'schema':SCHEMA,'source_sha256':sha(data),'output_sha256':sha(out),'targets':receipt,'binary_prefix_sha256':sha(bin0),'original_binary_bytes':len(bin0),'original_prefix_preserved':bytes(binary[:len(bin0)])==bin0,'old_accessor_count':len(original['accessors']),'old_buffer_view_count':len(original['bufferViews']),'limitation':'Source partition only. No shader material changes, native import/readback or visual validation implied.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('glb',type=Path);p.add_argument('plan',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);a=p.parse_args();need(not a.out.exists() and not a.receipt.exists(),'refusing overwrite');data=a.glb.read_bytes();plan=json.loads(a.plan.read_text());out,report=split(data,plan);a.out.write_bytes(out);a.receipt.write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()

"""Experimental: compact isolated GLB for one explicit, rigid decoration.
Refuse textures/extension/complex hierarchy instead of incomplete remapping.
No modifications of source asset. Keeps raw referenced bufferView bytes exact.
"""
from __future__ import annotations
import argparse,copy,json
from pathlib import Path
from split_glb import unpack,pack,need,sha,declarations,integer

def extract(data,plan,name):
    doc,binary=unpack(data);names=[m.get('name') for m in doc['meshes']]
    need(len(names)==len(set(names)),'duplicate mesh names')
    rules=declarations(plan,names);need(name in rules,'target not declared')
    need(not doc.get('extensionsUsed') and not doc.get('extensionsRequired'),'extensions unsupported')
    ix=names.index(name);mesh=copy.deepcopy(doc['meshes'][ix]);need(not mesh.get('weights') and not mesh.get('extensions'),'morph/extension unsupported')
    candidates=[(i,n) for i,n in enumerate(doc['nodes']) if n.get('mesh')==ix]
    need(len(candidates)==1,'target must have exactly one authored node')
    ni,node=candidates[0];node=copy.deepcopy(node)
    active=doc['scenes'][doc.get('scene',0)];need(ni in active.get('nodes',[]) and not node.get('children') and 'skin' not in node and not node.get('extensions'),'target must be unskinned root leaf')
    need(not any(ni in n.get('children',[]) for n in doc['nodes']),'parent hierarchy unsupported');node['mesh']=0
    out={'asset':copy.deepcopy(doc['asset']),'scene':0,'scenes':[{'nodes':[0]}],'nodes':[node],'meshes':[mesh],'materials':[],'accessors':[],'bufferViews':[],'buffers':[{'byteLength':0}]}
    buf=bytearray();mapped_v={};mapped_a={};mapped_m={};audit=[]
    def view(vi):
        if vi in mapped_v:return mapped_v[vi]
        v=copy.deepcopy(doc['bufferViews'][vi]);need(v.get('buffer')==0 and not v.get('extensions'),'compressed/external view')
        start=v.get('byteOffset',0);length=v.get('byteLength');need(integer(start) and integer(length) and start+length<=doc['buffers'][0]['byteLength'],'view bounds')
        raw=binary[start:start+length];buf.extend(b'\0'*(-len(buf)%4));v['byteOffset']=len(buf);buf.extend(raw);k=len(out['bufferViews']);out['bufferViews'].append(v);mapped_v[vi]=k;audit.append({'source_view':vi,'isolated_view':k,'sha256':sha(raw),'bytes':length});return k
    def acc(i):
        if i in mapped_a:return mapped_a[i]
        a=copy.deepcopy(doc['accessors'][i]);need(not a.get('sparse') and not a.get('extensions') and 'bufferView'in a,'unsupported accessor');a['bufferView']=view(a['bufferView']);k=len(out['accessors']);out['accessors'].append(a);mapped_a[i]=k;return k
    def mat(i):
        if i in mapped_m:return mapped_m[i]
        m=copy.deepcopy(doc['materials'][i]);need(not m.get('extensions') and not any('texture' in key.lower() for key in m) and not any('texture' in key.lower() for key in m.get('pbrMetallicRoughness',{})),'textured/extension material unsupported')
        k=len(out['materials']);out['materials'].append(m);mapped_m[i]=k;return k
    for p in mesh['primitives']:
        need(p.get('mode',4)==4 and 'indices'in p and not p.get('extensions') and not p.get('targets'),'rigid indexed triangles required')
        p['attributes']={k:acc(v) for k,v in p['attributes'].items()};p['indices']=acc(p['indices'])
        if 'material'in p:p['material']=mat(p['material'])
    out['buffers'][0]['byteLength']=len(buf);result=pack(out,bytes(buf));vdoc,vbuf=unpack(result)
    for r in audit:
        v=vdoc['bufferViews'][r['isolated_view']];need(sha(vbuf[v['byteOffset']:v['byteOffset']+v['byteLength']])==r['sha256'],'raw isolated view parity')
    return result,{'schema':'local-glass-bank/1','source_sha256':sha(data),'output_sha256':sha(result),'mesh_name':name,'layer':rules[name],'view_proofs':audit,'source_accessor_map':mapped_a,'source_material_map':mapped_m,'original_node':doc['nodes'][ni],'isolated_node':node,'limitation':'Only one root rigid node, untextured material without extensions. Future actual GLB with textures or nested nodes refuses, not reconstituted.'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('glb',type=Path);p.add_argument('plan',type=Path);p.add_argument('mesh');p.add_argument('--out',type=Path,required=True);p.add_argument('--receipt',type=Path,required=True);a=p.parse_args();need(not a.out.exists() and not a.receipt.exists(),'refusing overwrite');result,r=extract(a.glb.read_bytes(),json.loads(a.plan.read_text()),a.mesh);a.out.write_bytes(result);a.receipt.write_text(json.dumps(r,indent=2)+'\n')
if __name__=='__main__':main()

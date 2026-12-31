import json,struct,pathlib,copy,sys
p=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);data=p.read_bytes();assert data[:4]==b'AIR1';n=struct.unpack('<I',data[4:8])[0];h=json.loads(data[8:8+n]);payload=data[8+n:]
def save(name,head,body=payload):
 header=json.dumps(head,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode();(out/name).write_bytes(b'AIR1'+struct.pack('<I',len(header))+header+body)
(out/'truncated.air').write_bytes(data[:-1]);mut=bytearray(payload);mut[len(mut)//2]^=1;save('corruption.air',h,mut)
a=copy.deepcopy(h);a['aliases'][next(iter(a['aliases']))]='0'*64;save('invalid_alias.air',a)
a=copy.deepcopy(h);keys=list(a['entries']);a['entries'][keys[1]]['offset']=a['entries'][keys[0]]['offset'];save('overlap_offsets.air',a)
a=copy.deepcopy(h);a['entries'][keys[0]]['raw_bytes']=32_000_000;save('oversize.air',a)
(out/'wrong_magic.air').write_bytes(b'BAD!'+data[4:])

# Witness only. Mounted manifest SHA must come from trusted game catalogue.
# No ResourceLoader/air decode called by this validator; reject before any numerical build.
extends RefCounted
static func refuse(reason:String)->Dictionary:return {"ok":false,"reason":reason}
static func key_valid(v:Variant)->bool:
 if not v is String or v.length()>96 or v.is_empty():return false
 for c in v:
  if not c in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_":return false
 return true
static func sha_valid(v:Variant)->bool:
 if not v is String or v.length()!=64:return false
 for c in v:
  if not c in "0123456789abcdef":return false
 return true
static func check(m:Variant,identity:Dictionary,files:Dictionary)->Dictionary:
 if not m is Dictionary:return refuse("manifest_type")
 if m.get("format")!="aincrad.hybrid-banque/1" or m.get("key")!=identity.get("key") or m.get("engine_contract")!=identity.get("engine_contract") or m.get("plan_sha256")!=identity.get("plan_sha256") or m.get("glb_sha256")!=identity.get("glb_sha256"):return refuse("identity")
 for n in ["expected","native_lots","air_lots"]:
  if not m.get(n) is Array or not m[n].size() in range(1,513):return refuse("lots_type")
  var seen={}
  for k in m[n]:
   if not key_valid(k) or seen.has(k):return refuse("lot_invalid")
   seen[k]=true
 var union={}
 for n in ["native_lots","air_lots"]:
  for k in m[n]:
   if union.has(k):return refuse("duplicate")
   union[k]=true
 if union.size()!=m.expected.size() or not union.has_all(m.expected):return refuse("coverage")
 for n in ["air","native","plan"]:
  var record=files.get(n)
  if not record is Dictionary or not sha_valid(record.get("sha256")) or not sha_valid(m.get(n+"_sha256")) or record.sha256!=m[n+"_sha256"]:return refuse("hash_"+n)
  var size=record.get("bytes",-1);var declared=m.get(n+"_bytes",-2)
  if not size is int or not declared is int or size!=declared or size<1 or size>64*1024*1024:return refuse("size_"+n)
 return {"ok":true}

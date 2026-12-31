# Experimental pure bank union. Caller must verify manifest asset hashes and engine identity.
# No filesystem or implicit fallback; native renderer uses returned dictionary only on explicit ok.
class_name ExactBankUnion
extends RefCounted
static func join(expected:Array,blocks:Array)->Dictionary:
 var count={}
 for n in expected:
  if not n is String or n.is_empty() or count.has(n):return {"ok":false,"reason":"expected_invalid"}
  count[n]=true
 if count.is_empty():return {"ok":false,"reason":"empty"}
 var bank={}
 for block in blocks:
  if not block is Dictionary:return {"ok":false,"reason":"block_invalid"}
  for n in block:
   if not count.has(n):return {"ok":false,"reason":"unexpected"}
   if bank.has(n):return {"ok":false,"reason":"duplicate"}
   if not block[n] is Mesh:return {"ok":false,"reason":"not_mesh"}
   bank[n]=block[n]
 if bank.size()!=count.size():return {"ok":false,"reason":"missing"}
 return {"ok":true,"bank":bank}

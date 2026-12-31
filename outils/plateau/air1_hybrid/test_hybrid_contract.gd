extends SceneTree
const Contract=preload("res://hybrid_contract.gd")
func _initialize():call_deferred("run")
func record(path:String)->Dictionary:
 var f=FileAccess.open(path,FileAccess.READ);assert(f!=null);return {"sha256":FileAccess.get_sha256(path),"bytes":f.get_length()}
func run():
 var m=JSON.parse_string(FileAccess.get_file_as_string("res://contract.json"));m.format="aincrad.hybrid-banque/1";var files={"air":record("res://partial.air"),"native":record("res://native-block.scn"),"plan":record("res://reference-plan.json")}
 for n in files:m[n+"_bytes"]=files[n].bytes
 var id={"key":m.key,"engine_contract":m.engine_contract,"plan_sha256":m.plan_sha256,"glb_sha256":m.glb_sha256};assert(Contract.check(m,id,files).ok)
 var a=m.duplicate(true);a.engine_contract.platform="invalid";assert(Contract.check(a,id,files).reason=="identity")
 a=m.duplicate(true);a.native_lots.append(a.air_lots[0]);assert(Contract.check(a,id,files).reason=="duplicate")
 a=m.duplicate(true);a.expected.pop_back();assert(Contract.check(a,id,files).reason=="coverage")
 a=m.duplicate(true);a.expected.append("../bad");assert(Contract.check(a,id,files).reason=="lot_invalid")
 a=m.duplicate(true);a.air_bytes+=1;assert(Contract.check(a,id,files).reason=="size_air")
 a=m.duplicate(true);a.native_sha256="1".repeat(64);assert(Contract.check(a,id,files).reason=="hash_native")
 a=m.duplicate(true);a.plan_sha256="3".repeat(64);assert(Contract.check(a,id,files).reason=="identity")
 a=m.duplicate(true);a.air_lots=[];assert(Contract.check(a,id,files).reason=="lots_type")
 print("HYBRID_CONTRACT 9/9 PASS before ResourceLoader");quit()

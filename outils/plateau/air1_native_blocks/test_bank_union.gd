extends SceneTree
const Union=preload("res://mesh_bank_union.gd")
func _initialize():call_deferred("run")
func collect(n:Node,b:Dictionary):
 if n is MeshInstance3D:b[String(n.name)]=n.mesh
 for c in n.get_children():collect(c,b)
func bank(path:String)->Dictionary:
 var r=load(path).instantiate();var b={};collect(r,b);r.free();return b
func run():
 var a=bank("res://detail.scn");var b=bank("res://rest.scn");var expected=a.keys()+b.keys();assert(expected.size()==33);var r=Union.join(expected,[a,b]);assert(r.ok and r.bank.size()==33)
 assert(Union.join(expected,[a]).reason=="missing");assert(Union.join(expected,[a,b,a]).reason=="duplicate")
 assert(Union.join(expected+expected,[a,b]).reason=="expected_invalid")
 var e=a.duplicate();e["unexpected"]=a[a.keys()[0]];assert(Union.join(expected,[e,b]).reason=="unexpected")
 e=a.duplicate();e[e.keys()[0]]=false;assert(Union.join(expected,[e,b]).reason=="not_mesh")
 assert(Union.join(expected,[false]).reason=="block_invalid");assert(Union.join([],[a,b]).reason=="empty")
 print("UNION 8/8 pass; all 33 native mesh lots covered exactly once");quit()

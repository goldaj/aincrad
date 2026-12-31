extends SceneTree
func _initialize():call_deferred("run")
func run():
 var p:PackedScene=load("res://reference.glb");var ref=p.instantiate();var c=JSON.parse_string(FileAccess.get_file_as_string("res://contract.json"));var r=Node3D.new();r.name="ExactHybridBlock";var count=0
 for n in ref.find_children("*","MeshInstance3D",true,false):
  if String(n.name) not in c.native_lots:continue
  var m=MeshInstance3D.new();m.name=n.name;m.mesh=n.mesh.duplicate(true);m.transform=n.transform;r.add_child(m);m.owner=r;count+=1
 assert(count==c.native_lots.size());var sc=PackedScene.new();assert(sc.pack(r)==OK);assert(ResourceSaver.save(sc,"res://native-block.scn",ResourceSaver.FLAG_COMPRESS)==OK);r.free();ref.free();print("BLOCK ",FileAccess.get_sha256("res://native-block.scn"));quit()

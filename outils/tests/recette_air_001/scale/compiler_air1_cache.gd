extends SceneTree
# Offline proof only. Native cache is derived, disposable, and never replaces an editable source.
const Recette=preload("res://plateau/recette_compacte_001.gd")
func _initialize()->void:call_deferred("run")
func collect(n:Node,b:Dictionary)->void:
 if n is MeshInstance3D:b[String(n.name)]=n.mesh
 for c in n.get_children():collect(c,b)
func identical(a:Mesh,b:Mesh)->bool:
 if a.get_surface_count()!=b.get_surface_count() or a.get_aabb()!=b.get_aabb():return false
 for i in a.get_surface_count():
  if a.surface_get_primitive_type(i)!=b.surface_get_primitive_type(i):return false
  var x:Array=a.surface_get_arrays(i);var y:Array=b.surface_get_arrays(i)
  for j in x.size():
   if x[j]!=y[j]:return false
 return true
func run()->void:
 var k:String=""
 for arg in OS.get_cmdline_user_args():
  if arg.begins_with("--key="):k=arg.substr(6)
 if k not in ["e00003","e00004","e00016"]:quit(1);return
 var manifest:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://art/air1-panel.json"));var e:Dictionary=manifest.entries[k]
 var source:="res://art/"+str(e.file);var plan_file:="res://monde/interieurs_001_additions/"+k+".json"
 if FileAccess.get_sha256(source)!=e.sha256 or FileAccess.get_sha256(plan_file)!=e.plan_sha256:quit(2);return
 var output:="res://cache/"+k+".scn"
 if FileAccess.file_exists(output):printerr("REFUSE_OVERWRITE");quit(3);return
 var start:=Time.get_ticks_usec()
 var d:=Recette.load_stream(source)
 if d.is_empty() or FileAccess.get_sha256(source)!=e.sha256 or d.plan_fields!=JSON.parse_string(FileAccess.get_file_as_string(plan_file)):quit(4);return
 var decode_ms:=float(Time.get_ticks_usec()-start)/1000.
 var node:=Node3D.new();node.name="AirBank"
 for name in d.bank:
  var n:=MeshInstance3D.new();n.name=name;n.mesh=d.bank[name]
  node.add_child(n);n.owner=node
 var scene:=PackedScene.new();scene.pack(node)
 start=Time.get_ticks_usec()
 var status:=ResourceSaver.save(scene,output,ResourceSaver.FLAG_COMPRESS)
 var save_ms:=float(Time.get_ticks_usec()-start)/1000.
 if status!=OK:node.free();quit(5);return
 start=Time.get_ticks_usec()
 var reloaded:PackedScene=ResourceLoader.load(output,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE)
 var n2:=reloaded.instantiate();var r:Dictionary={};collect(n2,r)
 var load_ms:=float(Time.get_ticks_usec()-start)/1000.
 var errors:Array=[]
 for name in d.bank:
  if not r.has(name) or not identical(d.bank[name],r[name]):errors.append(name)
 for name in r:
  if not d.bank.has(name):errors.append("unexpected:"+name)
 var triangles:=0
 var shape_faces:=0
 for name in r:
  for i in r[name].get_surface_count():
   var ar:Array=r[name].surface_get_arrays(i)
   triangles+=int((ar[Mesh.ARRAY_INDEX].size() if ar[Mesh.ARRAY_INDEX]!=null else ar[Mesh.ARRAY_VERTEX].size())/3)
  if String(name).begins_with("Appuis"):
   var s1:ConcavePolygonShape3D=d.bank[name].create_trimesh_shape()
   var s2:ConcavePolygonShape3D=r[name].create_trimesh_shape()
   if s1.get_faces()!=s2.get_faces():errors.append("appuis:"+name)
   shape_faces+=s2.get_faces().size()/3
 n2.free();node.free()
 var f:=FileAccess.open(output,FileAccess.READ);var size:=f.get_length();f.close()
 print("CACHE_BENCH ",JSON.stringify({"key":k,"decode_ms":decode_ms,"save_ms":save_ms,"load_ms":load_ms,"lots":r.size(),"triangles":triangles,"shape_faces":shape_faces,"errors":errors,"source_sha256":e.sha256,"plan_sha256":e.plan_sha256,"cache_sha256":FileAccess.get_sha256(output),"cache_bytes":size,"engine":Engine.get_version_info().string}))
 quit(0 if errors.is_empty() and r.size()==e.lots else 6)

extends Node
const Recette=preload("res://plateau/recette_compacte_001.gd")
var KEY=""
var SRC:String
var GLB:String
var PLAN:String
var META:String
var SCN:String
var TMP:String
var MTMP:String
var e:Dictionary
var p:Dictionary
var count:=0
var failed:=0
var reason:=""
func must(v:bool,msg:String)->void:
 count+=1
 if not v:failed+=1;printerr("FAIL ",msg)
func collect(n:Node,b:Dictionary)->void:
 if n is MeshInstance3D:b[String(n.name)]=n.mesh
 for c in n.get_children():collect(c,b)
func read_bank(path:String)->Dictionary:
 var b:Dictionary={}
 if not ResourceLoader.exists(path,"PackedScene"):return b
 var sc:PackedScene=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE)
 if sc==null:return b
 var n:=sc.instantiate();collect(n,b);n.free()
 return b
func identical(a:Mesh,b:Mesh)->bool:
 if a.get_surface_count()!=b.get_surface_count() or a.get_aabb()!=b.get_aabb():return false
 for i in a.get_surface_count():
  if a.surface_get_primitive_type(i)!=b.surface_get_primitive_type(i):return false
  var x:Array=a.surface_get_arrays(i);var y:Array=b.surface_get_arrays(i)
  for j in x.size():
   if x[j]!=y[j]:return false
 return true
func identity()->Dictionary:
 var v:=Engine.get_version_info()
 return {"key":KEY,"recipe_sha256":e.sha256,"plan_sha256":e.plan_sha256,"glb_sha256":e.glb_sha256,"engine_build":v.hash,"engine_version":v.string,"platform":OS.get_name(),"schema":"aincrad.export-cache-witness/1"}
func validate_bank(b:Dictionary)->bool:
 return b.size()==e.lots and b.has_all(p.get("series",{}).keys()) and b.keys().any(func(n):return String(n).begins_with("Appuis"))
func valid_meta()->bool:
 if not FileAccess.file_exists(META) or not FileAccess.file_exists(SCN):reason="missing";return false
 var x:Variant=JSON.parse_string(FileAccess.get_file_as_string(META))
 if not x is Dictionary or x.get("identity")!=identity():reason="identity";return false
 if x.get("cache_sha256")!=FileAccess.get_sha256(SCN):reason="corruption";return false
 return true
func write_json(path:String,object:Dictionary)->void:
 var f:=FileAccess.open(path,FileAccess.WRITE);f.store_string(JSON.stringify(object));f.flush();f.close()
func compile_cache()->Dictionary:
 # Sequential bench only. Preserve existing/corrupt files and stale partials.
 if FileAccess.file_exists(SCN) or FileAccess.file_exists(META) or FileAccess.file_exists(TMP) or FileAccess.file_exists(MTMP):
  reason="existing-or-partial";return {}
 var d:=Recette.load_stream(SRC)
 if d.is_empty() or d.plan_fields!=p or FileAccess.get_sha256(SRC)!=e.sha256:reason="recipe";return {}
 var n:=Node3D.new();n.name="AirBank"
 for k in d.bank:
  var m:=MeshInstance3D.new();m.name=k;m.mesh=d.bank[k];n.add_child(m);m.owner=n
 var sc:=PackedScene.new();sc.pack(n)
 var status:=ResourceSaver.save(sc,TMP,ResourceSaver.FLAG_COMPRESS)
 n.free()
 if status!=OK:reason="save";return {}
 var r:=read_bank(TMP)
 if not validate_bank(r) or not validate_bank(d.bank):reason="readback";return {}
 for k in d.bank:
  if not r.has(k) or not identical(d.bank[k],r[k]):reason="geometry";return {}
  if k.begins_with("Appuis") and d.bank[k].create_trimesh_shape().get_faces()!=r[k].create_trimesh_shape().get_faces():reason="appuis";return {}
 var hash:=FileAccess.get_sha256(TMP)
 write_json(MTMP,{"identity":identity(),"cache_sha256":hash})
 if DirAccess.rename_absolute(ProjectSettings.globalize_path(TMP),ProjectSettings.globalize_path(SCN))!=OK:reason="rename";return {}
 if DirAccess.rename_absolute(ProjectSettings.globalize_path(MTMP),ProjectSettings.globalize_path(META))!=OK:reason="meta";return {}
 must(valid_meta(),"cold metadata exact")
 return r
func _ready()->void:
 var expect:=""
 for arg in OS.get_cmdline_user_args():
  if arg.begins_with("--key="):KEY=arg.substr(6)
 if KEY not in ["e00003","e00004","e00016","e00404"]:get_tree().quit(4);return
 SRC="res://art/"+KEY+".air"
 GLB="res://art/"+KEY+".glb"
 PLAN="res://monde/interieurs_001_additions/"+KEY+".json"
 META="user://cache/"+KEY+".json"
 SCN="user://cache/"+KEY+".scn"
 TMP="user://cache/"+KEY+".pending.scn"
 MTMP="user://cache/"+KEY+".pending.json"
 for arg in OS.get_cmdline_user_args():
  if arg.begins_with("--expect="):expect=arg.substr(9)
 var x:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://art/air1-panel.json"));e=x.entries[KEY]
 p=JSON.parse_string(FileAccess.get_file_as_string(PLAN))
 must(FileAccess.get_sha256(SRC)==e.sha256,"PCK AIR exact")
 must(FileAccess.get_sha256(PLAN)==e.plan_sha256,"PCK plan exact")
 must(ResourceLoader.exists(GLB,"PackedScene"),"preimported GLB exists")
 must(not FileAccess.file_exists(GLB),"raw GLB absent from pack")
 must(not FileAccess.file_exists("res://cache/"+KEY+".scn"),"no baked cache in pack")
 must(not FileAccess.file_exists("res://.godot/editor/project_metadata.cfg"),"no editor in pack")
 must(DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path("user://cache"))==OK,"writable user cache")
 var t:=Time.get_ticks_usec();var mode:="";var b:Dictionary={}
 if valid_meta():
  b=read_bank(SCN);mode="warm"
 elif not FileAccess.file_exists(SCN) and not FileAccess.file_exists(META) and not FileAccess.file_exists(TMP) and not FileAccess.file_exists(MTMP):
  b=compile_cache();mode="cold"
 if b.is_empty():
  b=read_bank(GLB);mode="fallback"
 must(validate_bank(b),"provider lot and series")
 must(mode==expect,"expected provider "+expect+" got "+mode)
 var tri:=0;var col:=0;var meshes:=0
 for n in b:
  var mesh:Mesh=b[n]
  for i in mesh.get_surface_count():
   var ar:Array=mesh.surface_get_arrays(i)
   tri+=int((ar[Mesh.ARRAY_INDEX].size() if ar[Mesh.ARRAY_INDEX]!=null else ar[Mesh.ARRAY_VERTEX].size())/3)
  if String(n).begins_with("Appuis"):col+=mesh.create_trimesh_shape().get_faces().size()/3
  else:meshes+=p.get("series",{}).get(n,[[0,0,0,0]]).size()
 must(tri=={"e00003":109386,"e00004":101134,"e00016":257856,"e00404":50587}[KEY],"triangle count")
 must(col=={"e00003":1550,"e00004":1598,"e00016":3812,"e00404":1850}[KEY],"Appuis triangles")
 must(meshes=={"e00003":48,"e00004":52,"e00016":120,"e00404":48}[KEY],"runtime instances")
 if mode!="fallback":must(valid_meta(),"derived cache hash and build")
 print("EXPORT_BENCH ",JSON.stringify({"mode":mode,"reason":reason,"checks":count,"failed":failed,"lots":b.size(),"triangles":tri,"appuis_triangles":col,"instances":meshes,"elapsed_ms":float(Time.get_ticks_usec()-t)/1000.,"engine":identity(),"raw_glb_present":FileAccess.file_exists(GLB),"preimported_glb_present":ResourceLoader.exists(GLB,"PackedScene")}))
 get_tree().quit(0 if failed==0 else 1)

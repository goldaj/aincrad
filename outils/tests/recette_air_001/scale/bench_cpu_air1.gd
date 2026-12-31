extends SceneTree
# Microhost, no rendering or real player input. Measure provider and common assembly separately.
const AIR=preload("res://plateau/air1_interieurs_001.gd")
var plans:Dictionary={}
var glb_bank:Dictionary={}
var glb_cache:=""
var cache_manifest:Dictionary={}
var air=AIR.new()
func _initialize()->void:
 call_deferred("run")
func collect_nodes(n:Node,b:Dictionary)->void:
 if n is MeshInstance3D:
  b[String(n.name)]=n.mesh
 for c in n.get_children():collect_nodes(c,b)
func collect_glb(k:String,mode:String)->Dictionary:
 var path:="res://art/"+k+".glb" if mode=="glb" else "res://cache/"+k+".scn"
 if mode=="cache":
  var e:Dictionary=cache_manifest[k]
  if e.engine!=Engine.get_version_info().string or FileAccess.get_sha256(path)!=e.cache_sha256 or FileAccess.get_sha256("res://monde/interieurs_001_additions/"+k+".json")!=e.plan_sha256:
   printerr("CACHE_IDENTITY_FAILURE");return {}
 if k==glb_cache:return glb_bank
 glb_bank={};glb_cache=""
 # CACHE_MODE_IGNORE controls imported scene reuse; the current bank is the only explicit strong reference.
 var sc:PackedScene=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE)
 var n:Node=sc.instantiate();collect_nodes(n,glb_bank);n.free();glb_cache=k
 return glb_bank
func vec(a:Array)->Vector3:
 return Vector3(float(a[0]),float(a[1]),float(a[2]))
func assemble(b:Dictionary,d:Dictionary)->Array:
 var node=Node3D.new();root.add_child(node)
 var nm=0;var nc=0
 for n in b:
  var mesh:Mesh=b[n]
  if n.begins_with("Appuis"):
   var s:=mesh.create_trimesh_shape();s.backface_collision=true
   var body:=StaticBody3D.new();var shape:=CollisionShape3D.new();shape.shape=s
   node.add_child(body);body.add_child(shape);nc+=1
  else:
   for p in d.get("series",{}).get(n,[[0.,0.,0.,0.]]):
    var m:=MeshInstance3D.new();m.mesh=mesh
    node.add_child(m);m.transform=Transform3D(Basis(Vector3.UP,-float(p[3])),vec(p.slice(0,3)));nm+=1
 return [node,nm,nc]
func mem()->float:
 return float(Performance.get_monitor(Performance.MEMORY_STATIC))/1048576.
func run()->void:
 var mode="";var keys:Array=[]
 for a in OS.get_cmdline_user_args():
  if a.begins_with("--mode="):mode=a.substr(7)
  if a.begins_with("--keys="):keys=Array(a.substr(7).split(","))
 assert(mode in ["glb","air","cache"] and not keys.is_empty())
 for k in ["e00003","e00004","e00016"]:
  plans[k]=JSON.parse_string(FileAccess.get_file_as_string("res://monde/interieurs_001_additions/"+k+".json"))
 if mode=="cache":cache_manifest=JSON.parse_string(FileAccess.get_file_as_string("res://cache/cache-manifest.json"))
 if mode=="air":air.configurer("res://art/air1-panel.json",plans)
 var seq:Array=[];var baseline:=mem();var prev:=""
 for k in keys:
  var d:Dictionary=plans[k]
  var t:=Time.get_ticks_usec()
  var b:Dictionary
  if mode=="air":
   if not air.preparer(k,d):
    printerr("AIR_FAILURE ",air.erreur);quit(1);return
   b=air.banque(k,d)
  else:b=collect_glb(k,mode)
  var provider_ms:=float(Time.get_ticks_usec()-t)/1000.
  var captured_mem:=mem()
  t=Time.get_ticks_usec()
  var a:=assemble(b,d)
  var assembly_ms:=float(Time.get_ticks_usec()-t)/1000.
  var live_mem:=mem();var lot_count:=b.size()
  var meshes:int=a[1];var colliders:int=a[2]
  var expected:int={"e00003":30,"e00004":32,"e00016":121}[k]
  if lot_count!=expected or colliders<1 or meshes<1:
   printerr("STRUCTURE_FAILURE ",k," ",lot_count," ",colliders," ",meshes);quit(2);return
  t=Time.get_ticks_usec()
  a[0].free();a.clear();b={}
  var teardown_ms:=float(Time.get_ticks_usec()-t)/1000.
  await process_frame
  seq.append({"key":k,"warm":prev==k,"provider_ms":provider_ms,"assembly_ms":assembly_ms,"teardown_ms":teardown_ms,"lots":lot_count,"instances":meshes,"appuis":colliders,"provider_mem_mib":captured_mem,"live_mem_mib":live_mem,"released_mem_mib":mem()})
  prev=k
 if mode=="air":air.vider_cache()
 glb_bank={};glb_cache=""
 await process_frame
 print("CPU_BENCH ",JSON.stringify({"mode":mode,"baseline_mib":baseline,"final_mib":mem(),"steps":seq}))
 quit()

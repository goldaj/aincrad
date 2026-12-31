extends SceneTree
func _initialize()->void:call_deferred("run")
func collect(n:Node,b:Dictionary)->void:
 if n is MeshInstance3D:b[String(n.name)]=n.mesh
 for c in n.get_children():collect(c,b)
func run()->void:
 var args=OS.get_cmdline_user_args();var t:=Time.get_ticks_usec();assert(ProjectSettings.load_resource_pack(args[0],false));var mount_ms=(Time.get_ticks_usec()-t)/1000.0
 var keys=args[1].split(",");var rows=[]
 for k in keys:
  var path="res://art/"+k+".glb";t=Time.get_ticks_usec();var sc:PackedScene=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE);assert(sc!=null)
  var inst=sc.instantiate();var b:Dictionary={};collect(inst,b);var ms=(Time.get_ticks_usec()-t)/1000.0;var tris:=0;var appuis:=0
  for n in b:
   var m:Mesh=b[n];for i in m.get_surface_count():
    var a=m.surface_get_arrays(i);var nt:int=a[Mesh.ARRAY_INDEX].size()/3 if a[Mesh.ARRAY_INDEX]!=null else a[Mesh.ARRAY_VERTEX].size()/3;tris+=nt;if n.begins_with("Appuis"):appuis+=nt
  var cfg=ConfigFile.new();assert(cfg.load(path+".import")==OK);var native_path=cfg.get_value("remap","path");var hs=FileAccess.get_sha256(native_path);assert(not hs.is_empty())
  rows.append({"native_sha256":hs,"key":k,"load_ms":ms,"lots":b.size(),"triangles":tris,"appuis_triangles":appuis});inst.free();b.clear();sc=null;await process_frame
 print("PANEL_LOAD ",JSON.stringify({"mount_ms":mount_ms,"rows":rows,"memory_mib":float(OS.get_static_memory_usage())/1048576.0}));quit()

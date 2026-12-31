extends SceneTree
func _initialize():call_deferred("run")
func collect(n:Node,b:Dictionary):
 if n is MeshInstance3D:b[String(n.name)]={"mesh":n.mesh,"transform":n.transform}
 for c in n.get_children():collect(c,b)
func bank(path:String)->Dictionary:
 var sc=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE);assert(sc!=null,path)
 var a=sc.instantiate();var b={};collect(a,b);a.free();return b
func verify(a:Dictionary,b:Dictionary)->Dictionary:
 assert(a.size()==b.size());var surfaces=0;var tris=0;var appuis=0;var shadows=0;var lods=0
 for n in a:
  assert(b.has(n) and a[n].transform==b[n].transform,n)
  var x:Mesh=a[n].mesh;var y:Mesh=b[n].mesh;assert(x.get_surface_count()==y.get_surface_count() and x.get_aabb()==y.get_aabb(),n)
  if x is ArrayMesh:
   assert((x.shadow_mesh==null)==(y.shadow_mesh==null),n)
   if x.shadow_mesh!=null:
    assert(x.shadow_mesh.get_surface_count()==y.shadow_mesh.get_surface_count());shadows+=1
    for i in x.shadow_mesh.get_surface_count():assert(x.shadow_mesh.surface_get_arrays(i)==y.shadow_mesh.surface_get_arrays(i),n)
  for i in x.get_surface_count():
   assert(x.surface_get_format(i)==y.surface_get_format(i) and x.surface_get_primitive_type(i)==y.surface_get_primitive_type(i),n)
   var xa=x.surface_get_arrays(i);var ya=y.surface_get_arrays(i);assert(xa==ya,n);surfaces+=1
   var xm=x.surface_get_material(i);var ym=y.surface_get_material(i);assert((xm==null)==(ym==null))
   if xm!=null:assert(xm.get_class()==ym.get_class() and xm.resource_name==ym.resource_name)
   if x.has_method("surface_get_lods"):
    assert(x.call("surface_get_lods",i)==y.call("surface_get_lods",i));lods+=1
   tris+=int((xa[Mesh.ARRAY_INDEX].size() if xa[Mesh.ARRAY_INDEX]!=null else xa[Mesh.ARRAY_VERTEX].size())/3)
  if n.begins_with("Appuis"):
   var xx=x.create_trimesh_shape();var yy=y.create_trimesh_shape();assert(xx.get_faces()==yy.get_faces(),n);appuis+=xx.get_faces().size()/3
 return {"lots":a.size(),"surfaces":surfaces,"triangles":tris,"appuis_triangles":appuis,"shadow_meshes":shadows,"lod_surfaces":lods}
func run():
 var args=OS.get_cmdline_user_args();var mode=args[0];var man:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://block-manifest.json"));var ref="res://art/e00433.glb";var path="user://e00433.scn";var reason="";var start=Time.get_ticks_usec()
 if mode=="cold":
  assert(not FileAccess.file_exists(path));var z=FileAccess.get_file_as_bytes(args[1]);assert(FileAccess.get_sha256(args[1])==man.variants[0].sha256)
  var bytes=z.decompress(int(man.source_bytes),FileAccess.COMPRESSION_ZSTD);assert(bytes.size()==int(man.source_bytes));var f=FileAccess.open(path+".tmp",FileAccess.WRITE);f.store_buffer(bytes);f=null
  assert(FileAccess.get_sha256(path+".tmp")==man.source_sha256);assert(DirAccess.rename_absolute(ProjectSettings.globalize_path(path+".tmp"),ProjectSettings.globalize_path(path))==OK)
 elif mode=="warm":assert(FileAccess.get_sha256(path)==man.source_sha256)
 elif mode=="fallback":assert(FileAccess.get_sha256(path)!=man.source_sha256);path=ref;reason="cache_hash"
 else:assert(false)
 var prepare=float(Time.get_ticks_usec()-start)/1000.;start=Time.get_ticks_usec();var restored=bank(path);var load_ms=float(Time.get_ticks_usec()-start)/1000.;var original=bank(ref);var r=verify(original,restored);r.merge({"mode":mode,"prepare_ms":prepare,"load_ms":load_ms,"reason":reason,"memory_mib":float(OS.get_static_memory_usage())/1048576.0,"byte_hash_exact":mode!="fallback"});print("NATIVE_BLOCK ",JSON.stringify(r));quit()

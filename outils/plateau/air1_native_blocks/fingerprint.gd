extends SceneTree
func _initialize():call_deferred("run")
func collect(n:Node,b:Dictionary):
 if n is MeshInstance3D:b[String(n.name)]={"mesh":n.mesh,"transform":n.transform}
 for c in n.get_children():collect(c,b)
func digest(v:Variant)->String:
 var h=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(var_to_bytes(v));return h.finish().hex_encode()
func fingerprint(path:String)->Dictionary:
 var a:PackedScene=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE);assert(a!=null);var r=a.instantiate();var b={};collect(r,b);r.free();var out={}
 for n in b:
  var x:Mesh=b[n].mesh;var s=[];var shadow=[]
  for i in x.get_surface_count():
   var m:Material=x.surface_get_material(i);s.append({"arrays":digest(x.surface_get_arrays(i)),"format":x.surface_get_format(i),"primitive":x.surface_get_primitive_type(i),"material":null if m==null else [m.get_class(),m.resource_name]})
  if x is ArrayMesh and x.shadow_mesh!=null:
   for i in x.shadow_mesh.get_surface_count():shadow.append(digest(x.shadow_mesh.surface_get_arrays(i)))
  out[n]={"surfaces":s,"shadow":shadow,"aabb":digest(x.get_aabb()),"transform":digest(b[n].transform),"appuis":digest(x.create_trimesh_shape().get_faces()) if n.begins_with("Appuis") else ""}
 return out
func run():
 var args=OS.get_cmdline_user_args();var b={};var deps={}
 for p in args:
  deps[p]=ResourceLoader.get_dependencies(p);var f=fingerprint(p);for k in f:assert(not b.has(k));b[k]=f[k]
 print("FINGERPRINT ",JSON.stringify({"mesh":b,"dependencies":deps}));quit()

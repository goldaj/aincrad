extends SceneTree
func _initialize():call_deferred("run")
func digest(v:Variant)->String:
 var h=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(var_to_bytes(v));return h.finish().hex_encode()
func material_fingerprint(m:Material,depth=0)->Dictionary:
 assert(depth<5);var p={}
 for item in m.get_property_list():
  if int(item.usage)&PROPERTY_USAGE_STORAGE==0:continue
  var k:String=item.name;var v=m.get(k)
  if v==null:p[k]=null
  elif v is Texture2D:
   var im=v.get_image();assert(im!=null and not im.is_empty());p[k]={"type":v.get_class(),"width":im.get_width(),"height":im.get_height(),"format":im.get_format(),"mipmaps":im.has_mipmaps(),"bytes":digest(im.get_data())}
  elif v is Material:p[k]=material_fingerprint(v,depth+1)
  else:assert(not v is Object and not v is RID,k);p[k]=digest(v)
 return {"class":m.get_class(),"properties":p}
func collect(n:Node,b:Dictionary):
 if n is MeshInstance3D:
  var x:Mesh=n.mesh;var s=[]
  for i in x.get_surface_count():
   var m=x.surface_get_material(i);s.append(null if m==null else material_fingerprint(m))
  b[String(n.name)]=s
 for c in n.get_children():collect(c,b)
func run():
 var args=OS.get_cmdline_user_args();var all={}
 for p in args:
  var a:PackedScene=ResourceLoader.load(p,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE);assert(a!=null);var r=a.instantiate();collect(r,all);r.free()
 print("MATERIALS ",JSON.stringify(all));quit()

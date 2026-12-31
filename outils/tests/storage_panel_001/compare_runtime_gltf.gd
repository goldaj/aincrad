extends SceneTree
func _initialize()->void:call_deferred("run")
func collect(n:Node,b:Dictionary)->void:
 if n is MeshInstance3D:b[String(n.name)]=n.mesh
 for c in n.get_children():collect(c,b)
func count(b:Dictionary)->Array:
 var faces=0;var verts=0
 for k in b:
  var m:Mesh=b[k]
  for i in m.get_surface_count():
   var a=m.surface_get_arrays(i);verts+=a[Mesh.ARRAY_VERTEX].size();faces+=a[Mesh.ARRAY_INDEX].size()/3 if a[Mesh.ARRAY_INDEX]!=null else a[Mesh.ARRAY_VERTEX].size()/3
 return [verts,faces]
func run()->void:
 var rows:Array=[]
 var keys=DirAccess.get_files_at("res://art")
 for name in keys:
  if not name.ends_with(".glb"):continue
  var path="res://art/"+name
  var t=Time.get_ticks_usec()
  var sc:PackedScene=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE)
  var node=sc.instantiate();var orig:Dictionary={};collect(node,orig);var native_ms=(Time.get_ticks_usec()-t)/1000.0;node.free()
  t=Time.get_ticks_usec();var bytes:=FileAccess.get_file_as_bytes(path);var document:=GLTFDocument.new();var state:=GLTFState.new();var err:=document.append_from_buffer(bytes,"",state,0)
  if err!=OK:rows.append({"key":name,"error":err});continue
  var generated:Node=document.generate_scene(state,30.0,false,false);var raw:Dictionary={};collect(generated,raw);var raw_ms=(Time.get_ticks_usec()-t)/1000.0;generated.free();var raw_names: Array=raw.keys();var orig_names:Array=orig.keys();raw_names.sort();orig_names.sort();var exact=0;var mismatch:Array=[]
  for k in orig:
   if not raw.has(k):continue
   var a:Mesh=orig[k];var b:Mesh=raw[k]
   var equal=a.get_surface_count()==b.get_surface_count()
   var max_delta=0.0
   for i in mini(a.get_surface_count(),b.get_surface_count()):
    var x=a.surface_get_arrays(i);var y=b.surface_get_arrays(i)
    if var_to_bytes(x)!=var_to_bytes(y):equal=false
    if x[Mesh.ARRAY_VERTEX].size()==y[Mesh.ARRAY_VERTEX].size():
     for j in x[Mesh.ARRAY_VERTEX].size():max_delta=maxf(max_delta,x[Mesh.ARRAY_VERTEX][j].distance_to(y[Mesh.ARRAY_VERTEX][j]))
    else:max_delta=-1.0
   if equal:exact+=1
   else:mismatch.append({"lot":k,"max_corresponding_position_delta":max_delta})
  rows.append({"key":name,"native_ms":native_ms,"raw_ms":raw_ms,"native_lots":orig.size(),"raw_lots":raw.size(),"same_names":orig_names==raw_names,"native_counts":count(orig),"raw_counts":count(raw),"exact_arrays_lots":exact,"mismatches":mismatch})
  orig.clear();raw.clear();sc=null;state=null;document=null;await process_frame
 print("RUNTIME_GLTF ",JSON.stringify(rows));quit()

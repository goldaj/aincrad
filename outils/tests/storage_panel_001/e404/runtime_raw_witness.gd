extends SceneTree
func _initialize()->void:call_deferred("run")
func dump_lot(mesh:Mesh,name:String,prefix:String):
 var a:Array=mesh.surface_get_arrays(0);var dir:='res://dumps_'+prefix;DirAccess.make_dir_recursive_absolute(dir)
 var f:=FileAccess.open(dir+'/'+name+'.bin',FileAccess.WRITE)
 var header:Dictionary={}
 var slots:Dictionary={'vertices':Mesh.ARRAY_VERTEX,'normals':Mesh.ARRAY_NORMAL,'uv':Mesh.ARRAY_TEX_UV,'uv2':Mesh.ARRAY_TEX_UV2,'color':Mesh.ARRAY_COLOR,'indices':Mesh.ARRAY_INDEX,'tangent':Mesh.ARRAY_TANGENT}
 var blocks:Array[PackedByteArray]=[]
 for key in slots:
  var ar:Variant=a[slots[key]];var buf:PackedByteArray=PackedByteArray() if ar==null else ar.to_byte_array();header[key]=buf.size();blocks.append(buf)
 var data:=JSON.stringify(header).to_utf8_buffer();f.store_32(data.size());f.store_buffer(data)
 for buf in blocks:f.store_buffer(buf)
 f.close()
func collect(n:Node,b:Dictionary)->void:
 if n is MeshInstance3D:b[String(n.name)]=n.mesh
 for c in n.get_children():collect(c,b)
func run()->void:
 var meta=JSON.parse_string(FileAccess.get_file_as_string("res://reference-compression.json"));var z=FileAccess.get_file_as_bytes("res://reference.zstd");var t=Time.get_ticks_usec()
 var raw=z.decompress(int(meta.bytes),FileAccess.COMPRESSION_ZSTD);var decode_ms=(Time.get_ticks_usec()-t)/1000.0;assert(raw.size()==int(meta.bytes));var ctx:=HashingContext.new();ctx.start(HashingContext.HASH_SHA256);ctx.update(raw);assert(ctx.finish().hex_encode()==meta.sha256)
 t=Time.get_ticks_usec();var doc:=GLTFDocument.new();var st:=GLTFState.new();assert(doc.append_from_buffer(raw,"",st,0)==OK);var s=doc.generate_scene(st,30.0,false,false);var b:Dictionary={};collect(s,b);var ms=(Time.get_ticks_usec()-t)/1000.0;var refpack:PackedScene=load("res://reference.glb");var ref=refpack.instantiate();var orig:Dictionary={};collect(ref,orig)
 var rows=[]
 for k in orig:
  assert(b.has(k));dump_lot(orig[k],k,"runtime_native");dump_lot(b[k],k,"runtime_raw");var m:Mesh=orig[k];var n:Mesh=b[k];var md=m.surface_get_material(0);var nd=n.surface_get_material(0)
  rows.append({"key":k,"original_format":m.surface_get_format(0),"raw_format":n.surface_get_format(0),"reference_shadow":m.shadow_mesh!=null,"raw_shadow":n.shadow_mesh!=null,"aabb_delta":m.get_aabb().position.distance_to(n.get_aabb().position)+m.get_aabb().size.distance_to(n.get_aabb().size),"reference_material_class":md.get_class() if md!=null else "none","raw_material_class":nd.get_class() if nd!=null else "none"})
 print("RAW_ZSTD ",JSON.stringify({"decode_ms":decode_ms,"gltf_ms":ms,"rows":rows}));s.free();ref.free();quit()

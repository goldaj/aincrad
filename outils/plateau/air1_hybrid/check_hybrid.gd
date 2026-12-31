extends SceneTree
const Recipe=preload('res://recette_compacte.gd')
const Union=preload('res://mesh_bank_union.gd')
var recipe:Dictionary;var bank:Dictionary;var scene:Node3D
func _initialize():call_deferred('run')
func v(a:Array)->Vector3:return Vector3(float(a[0]),float(a[1]),float(a[2]))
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
func body(mesh:Mesh,parent:Node3D)->StaticBody3D:
 var b:=StaticBody3D.new();b.name='Appuis';parent.add_child(b);var c:=CollisionShape3D.new();var sh:=mesh.create_trimesh_shape();sh.backface_collision=true;c.shape=sh;b.add_child(c);return b
func assemble(b:Dictionary,plan:Dictionary,parent:Node3D)->Dictionary:
 var map:Dictionary={};var mat:=StandardMaterial3D.new();mat.vertex_color_use_as_albedo=true;mat.roughness=.82
 for key in b:
  if key=='Appuis_0':continue
  var poses:Array=plan.series.get(key,[[0.,0.,0.,0.]])
  for i in poses.size():
   var node:=MeshInstance3D.new();node.name=key+'__'+str(i);node.mesh=b[key];node.material_override=mat;var p:Array=poses[i]
   node.transform=Transform3D(Basis(Vector3.UP,-float(p[3])),v(p.slice(0,3)));parent.add_child(node);node.owner=parent;map[str(node.name)]=node.transform
 return map
func run():
 var start:=Time.get_ticks_usec();var mem0:=OS.get_static_memory_usage();var decode_ms:=0.;var gen_ms:=0.;var mem_decoded:=0;var mem_bank:=0;var mem_released:=0;var unique:=0
 var plan:Dictionary
 if '--stream' in OS.get_cmdline_user_args():
  var contract=JSON.parse_string(FileAccess.get_file_as_string('res://contract.json'))
  assert(contract.engine_contract.build==Engine.get_version_info().hash and contract.engine_contract.platform==OS.get_name())
  assert(FileAccess.get_sha256('res://partial.air')==contract.air_sha256 and FileAccess.get_sha256('res://native-block.scn')==contract.native_sha256 and FileAccess.get_sha256('res://reference-plan.json')==contract.plan_sha256)
  var result:=Recipe.load_stream('res://partial.air');assert(not result.is_empty())
  assert(result.plan_fields==JSON.parse_string(FileAccess.get_file_as_string('res://reference-plan.json')))
  var native:PackedScene=load('res://native-block.scn');assert(native!=null and ResourceLoader.get_dependencies('res://native-block.scn').is_empty());var n=native.instantiate();var nb={}
  for m in n.find_children('*','MeshInstance3D',true,false):nb[String(m.name)]=m.mesh
  n.free();assert(nb.size()==contract.native_lots.size() and nb.has_all(contract.native_lots));assert(result.bank.size()==contract.air_lots.size() and result.bank.has_all(contract.air_lots))
  var u=Union.join(contract.expected,[result.bank,nb]);assert(u.ok)
  bank=u.bank;plan=result.plan_fields;unique=int(result.unique)+nb.size();decode_ms=float(result.decode_ms);gen_ms=float(result.mesh_ms);mem_decoded=-1;mem_bank=OS.get_static_memory_usage();result={};mem_released=OS.get_static_memory_usage()
 else:
  recipe=Recipe.load_recipe('res://e16_complete_recipe.json.gz');if recipe.is_empty():push_error('recipe refused');quit(2);return
  decode_ms=(Time.get_ticks_usec()-start)/1000.;mem_decoded=OS.get_static_memory_usage();var gen_start:=Time.get_ticks_usec();bank=Recipe.build_bank(recipe)
  if bank.size()!=recipe.shape.size():push_error('bank failed');quit(2);return
  unique=bank.size();gen_ms=(Time.get_ticks_usec()-gen_start)/1000.;mem_bank=OS.get_static_memory_usage();plan=recipe.plan_fields;recipe.erase('shape');mem_released=OS.get_static_memory_usage()
 var triangles:=0
 for key in bank:triangles+=bank[key].get_faces().size()/3
 var begin:=Time.get_ticks_usec()
 scene=Node3D.new();scene.name='E00016_Generated';root.add_child(scene);var b:=body(bank['Appuis_0'],scene);b.owner=scene;b.get_child(0).owner=scene;var poses:=assemble(bank,plan,scene)
 var assemble_ms:float=(Time.get_ticks_usec()-begin)/1000.;var total_ms:float=(Time.get_ticks_usec()-start)/1000.
 print('FULL_GENERATE lots=',bank.size(),' tris=',triangles,' unique_meshes=',unique,' visual_instances=',poses.size(),' decode_ms=',decode_ms,' mesh_ms=',gen_ms,' assemble_ms=',assemble_ms,' total_ms=',total_ms,' memory_before=',mem0,' decoded=',mem_decoded,' bank=',mem_bank,' released=',mem_released,' peak=',OS.get_static_memory_peak_usage())
 if '--build-only' in OS.get_cmdline_user_args():
  var warm_start:=Time.get_ticks_usec();var warm:=Node3D.new();root.add_child(warm);var warm_poses:=assemble(bank,plan,warm);assert(warm_poses==poses);print('WARM_REASSEMBLE_MS=',(Time.get_ticks_usec()-warm_start)/1000.);warm.queue_free();quit(0);return
 for name in bank:dump_lot(bank[name],name,'generated')
 var expected:Variant=JSON.parse_string(FileAccess.get_file_as_string('res://reference-plan.json'))
 if plan!=expected:push_error('plan fields mismatch');quit(3);return
 # Independent reference bank from actual GLB, compression disabled for raw-geometry parity.
 var refpack:PackedScene=load('res://reference.glb');var ref:=refpack.instantiate();var refbank:Dictionary={}
 for node in ref.find_children('*','MeshInstance3D',true,false):refbank[str(node.name)]=node.mesh
 if refbank.size()!=bank.size():push_error('ref bank count');quit(3);return
 for key in bank:
  if not refbank.has(key):push_error('lot missing '+key);quit(3);return
  dump_lot(refbank[key],key,'imported')
 var refscene:=Node3D.new();root.add_child(refscene);var refposes:=assemble(refbank,expected,refscene)
 var same:=poses.size()==refposes.size();var max_pose_error:=0.
 for key in poses:
  if not refposes.has(key):same=false;break
  var a:Transform3D=poses[key];var c:Transform3D=refposes[key];max_pose_error=maxf(max_pose_error,maxf(a.origin.distance_to(c.origin),maxf(a.basis.x.distance_to(c.basis.x),a.basis.z.distance_to(c.basis.z))))
 refscene.queue_free();ref.free();if not same or max_pose_error>0.:push_error('pose mismatch');quit(3);return
 print('PLAN_AND_POSES equality=',same,' transforms=',poses.size(),' transform_delta=',max_pose_error)
 # Collision ray comparison: same coordinates, same backface parameter, same world.
 await physics_frame;await physics_frame
 var state:PhysicsDirectSpaceState3D=scene.get_world_3d().direct_space_state;var n:=0;var hits:=0;var misses:=0;var errors:=0;var max_delta:=0.;var points:Array=[]
 for q in plan.stations:points.append(Vector3(float(q[1]),float(q[3]),float(q[2])))
 for a in plan.volees:
  var u:=v(a.slice(0,3));var w:=v(a.slice(3,6))
  for i in range(1,10):points.append(u.lerp(w,i/10.))
 var first:Array=[]
 for p in points:
  var query:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*.35,p-Vector3.UP*.40);var h:=state.intersect_ray(query);first.append(null if h.is_empty() else h.position)
 var shape:ConcavePolygonShape3D=refbank['Appuis_0'].create_trimesh_shape();shape.backface_collision=true;var col:CollisionShape3D=b.get_child(0);col.shape=shape
 await physics_frame;await physics_frame
 for i in points.size():
  var p:Vector3=points[i];var query:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*.35,p-Vector3.UP*.40);var hb:=state.intersect_ray(query);var ha:Variant=first[i];n+=1
  if (ha==null)!=hb.is_empty():errors+=1;continue
  if ha==null:misses+=1;continue
  hits+=1;var delta:float=Vector3(ha).distance_to(Vector3(hb.position));max_delta=maxf(max_delta,delta);if delta>.0001:errors+=1
 print('PHYSICS_RAYS=',n,' paired_hits=',hits,' paired_misses=',misses,' mismatch=',errors,' max_m=',max_delta)
 quit(0 if errors==0 and misses==0 else 4)

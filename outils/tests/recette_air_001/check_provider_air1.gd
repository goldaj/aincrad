extends SceneTree
const AIR=preload("res://plateau/air1_interieurs_001.gd")
const SHADER=preload("res://plateau/interieurs_001_headless.gdshader")
const LIEUX=["fer","douve","vitrail","ferme","boutique","auberge","moulin","grange","ecurie"]
const COUNTS={"e00003":30,"e00004":32,"e00016":121}
const UNIQUES={"e00003":28,"e00004":32,"e00016":87}
var n:=0
var fails:=0
var plans:Dictionary={}
var cfg:Dictionary={}
var manifest:=""
var fixture_dir:=""
func _initialize():call_deferred("run")
func must(v:bool,msg:String)->bool:
 n+=1
 if not v: fails+=1;printerr("FAIL ",msg)
 return v
func clone_manifest(name:String,changes:Dictionary)->String:
 var new:Dictionary=cfg.duplicate(true)
 for k in changes:new.entries[k].merge(changes[k],true)
 var dst:=fixture_dir.path_join(name+".json")
 var file:=FileAccess.open(dst,FileAccess.WRITE);file.store_string(JSON.stringify(new));file.close();return dst
func v(a:Array)->Vector3:return Vector3(float(a[0]),float(a[1]),float(a[2]))
# Identical branch of Interieurs.matiere for these three "boutique" plans.
# Full native game test separately checks exact runtime parameter and sampler binding.
func materiau(d:Dictionary)->ShaderMaterial:
 var mat:=ShaderMaterial.new();mat.shader=SHADER
 mat.set_shader_parameter("lieu",LIEUX.find(d.ambiance))
 mat.set_shader_parameter("origine_piece",v(d.centre));return mat
func scene_for(bank:Dictionary,d:Dictionary)->Dictionary:
 var node:=Node3D.new();root.add_child(node);node.position=v(d.centre)
 var mat:=materiau(d);var poses:Dictionary={};var ok:=true
 for name in bank:
  if name.begins_with("Appuis"):continue
  var pose_list:Array=d.series.get(name,[[0.,0.,0.,0.]])
  for i in pose_list.size():
   var p:Array=pose_list[i];var mesh:=MeshInstance3D.new();mesh.name=name+"__"+str(i);mesh.mesh=bank[name];mesh.material_override=mat;node.add_child(mesh)
   mesh.transform=Transform3D(Basis(Vector3.UP,-float(p[3])),v(p.slice(0,3)))
   poses[str(mesh.name)]=mesh.global_transform
   ok=ok and mesh.material_override==mat and mesh.mesh.surface_get_arrays(0)[Mesh.ARRAY_TEX_UV2]!=null
 must(ok,"all fixture instances bound to the exact shader resource")
 must(mat.shader==SHADER and mat.shader.code.contains("origine_piece"),"same shader resource")
 # Resource binding only. The dummy headless renderer need not reflect shader uniforms.
 return {"scene":node,"poses":poses,"mat":mat}
func ref_bank(cle:String)->Dictionary:
 var packed:PackedScene=load("res://"+cle+".glb");var node:=packed.instantiate();var bank:Dictionary={}
 for child in node.find_children("*","MeshInstance3D",true,false):bank[str(child.name)]=child.mesh
 node.free();return bank
func run():
 for a in OS.get_cmdline_user_args():
  if a.begins_with("--manifest="):manifest=a.trim_prefix("--manifest=")
 cfg=JSON.parse_string(FileAccess.get_file_as_string(manifest));fixture_dir=manifest.get_base_dir()
 for c in COUNTS:
  plans[c]=JSON.parse_string(FileAccess.get_file_as_string("res://monde/interieurs_001_additions/"+c+".json"))
 var a:=AIR.new();a.configurer(manifest,plans)
 must(a.erreur_config.is_empty() and a.entries.size()==3,"manifest three native addresses")
 var previous:="";var previous_id:=0
 for c in ["e00003","e00003","e00004","e00004","e00003","e00016","e00004","e00004"]:
  if not must(a.preparer(c,plans[c]),"gate "+c+" "+a.erreur):continue
  var bank:Dictionary=a.banque(c,plans[c]);must(bank.size()==COUNTS[c] and bank.has_all(plans[c].series.keys()),"all native lots and series "+c)
  must(a.valide(c) and a.cache_sha==cfg.entries[c].sha256,"exact cache ID/hash "+c)
  var valid_count:=0
  for other in COUNTS:
   if a.valide(other):valid_count+=1
  must(valid_count==1 and a.cache_bank.size()==COUNTS[c],"one resident bank "+c)
  var id:int=bank["Appuis_0"].get_instance_id()
  must(bool(a.metrics.warm)==(c==previous),"cold only on replacement "+c)
  if c==previous:must(id==previous_id,"same cached Mesh instance "+c)
  var scene:=scene_for(bank,plans[c]);var node:Node3D=scene.scene
  if c!="e00016":
   var ref:=ref_bank(c);must(ref.keys().size()==bank.keys().size() and ref.has_all(bank.keys()),"same exact native import lot names "+c)
   var rs:=scene_for(ref,plans[c]);must(rs.poses==scene.poses and rs.mat.shader==scene.mat.shader,"same model transforms and shader "+c);rs.scene.free()
  node.free();bank.clear();must(a.cache_bank.size()==COUNTS[c],"caller cannot clear cache")
  print("CACHE ",c," ",JSON.stringify(a.metrics)," static_memory=",OS.get_static_memory_usage());previous=c;previous_id=id
 must(a.constructions==5 and a.reutilisations==3 and a.evictions==4,"exact cold/hot/eviction totals")
 # Same ID, altered plan is never silently accepted nor leaves that bank valid.
 var bad:Dictionary=plans.e00004.duplicate(true);bad.nom+=" INVALIDE"
 must(not a.preparer("e00004",bad) and not a.valide("e00004"),"changed plan fails and evicts that ID")
 var b:=AIR.new();b.configurer(clone_manifest("bad-sha",{"e00004":{"sha256":"0".repeat(64)}}),plans)
 must(b.preparer("e00003",plans.e00003),"other address loads")
 must(not b.preparer("e00004",plans.e00004) and b.valide("e00003") and not b.valide("e00004"),"bad B hash refuses before eviction of good A")
 var c:=AIR.new();c.configurer(clone_manifest("bad-lots",{"e00003":{"lots":31}}),plans)
 must(not c.preparer("e00003",plans.e00003) and not c.valide("e00003"),"manifest lot count corruption rejects")
 var d:=AIR.new();d.configurer(clone_manifest("duplicate",{"e00004":{"file":"e00003.air"}}),plans)
 must(not d.erreur_config.is_empty() and d.entries.is_empty(),"duplicate recipe name refuses manifest")
 # Mutation after prior cache hit, on dedicated copy only.
 var badfile:=fixture_dir.path_join("e00003-mutant.air");var original:=fixture_dir.path_join("e00003.air")
 must(DirAccess.copy_absolute(original,badfile)==OK,"isolated mutation copy")
 var e:=AIR.new();e.configurer(clone_manifest("mutation",{"e00003":{"file":"e00003-mutant.air"}}),plans)
 must(e.preparer("e00003",plans.e00003),"mutant copy starts byte-identical")
 var f:=FileAccess.open(badfile,FileAccess.READ_WRITE);f.seek(f.get_length()-1);var byte:=f.get_8();f.seek(f.get_length()-1);f.store_8(byte^1);f.close()
 must(not e.preparer("e00003",plans.e00003) and not e.valide("e00003") and e.banque("e00003",plans.e00003).is_empty(),"cache hit source corruption evicts and denies")
 print("MULTI_AIR1 ",n," checks, ",fails," failures")
 quit(0 if fails==0 else 1)

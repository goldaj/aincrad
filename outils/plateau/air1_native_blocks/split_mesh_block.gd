extends SceneTree
func _initialize():call_deferred("run")
func collect(n:Node,b:Dictionary):
 if n is MeshInstance3D:b[String(n.name)]={"mesh":n.mesh,"transform":n.transform}
 for c in n.get_children():collect(c,b)
func save_block(b:Dictionary,names:Array,path:String):
 var root=Node3D.new();root.name="ExactMeshBlock"
 for n in names:
  var mi=MeshInstance3D.new();mi.name=n
  mi.mesh=b[n].mesh.duplicate(true);assert(mi.mesh.resource_path.is_empty());mi.transform=b[n].transform
  root.add_child(mi);mi.owner=root
 var packed=PackedScene.new();assert(packed.pack(root)==OK);root.free();assert(ResourceSaver.save(packed,path,ResourceSaver.FLAG_COMPRESS)==OK)
func run():
 var scene:PackedScene=load("res://art/e00433.glb");var root=scene.instantiate();var bank={};collect(root,bank);root.free();var names=bank.keys();names.sort();var selected=[];var rest=[]
 # High-detail candidate group only. No claim that all remaining lots are AIR1 supported.
 for n in names:
  if n in ["SerieVitrineCuivre_0","SerieBuffetCuivre_0","SerieComptoirCuivre_0","SerieEtabliDinandier_0","SerieReserveCuivre_0","SeriePanneauRepousse_0","SerieTablePolissage_0","SerieLitDinanderie_0","SerieChevetDinanderie_0","SerieTableRepasDinanderie_0","SerieVaisselierFoyer_0","SerieBancRepos_0"]:selected.append(n)
  else:rest.append(n)
 save_block(bank,selected,"user://detail.scn");save_block(bank,rest,"user://rest.scn");var result={};for n in ["detail","rest"]:
  var path="user://"+n+".scn";var r=ResourceLoader.load(path,"PackedScene",ResourceLoader.CACHE_MODE_IGNORE);assert(r!=null);var a=r.instantiate();var b={};collect(a,b);a.free();result[n]={"bytes":FileAccess.get_file_as_bytes(path).size(),"sha256":FileAccess.get_sha256(path),"names":b.keys()};for key in b:
   assert(b[key].transform==bank[key].transform);var x=b[key].mesh;var y=bank[key].mesh;assert(x.get_surface_count()==y.get_surface_count() and x.get_aabb()==y.get_aabb());for i in x.get_surface_count():assert(x.surface_get_arrays(i)==y.surface_get_arrays(i));assert(x.surface_get_format(i)==y.surface_get_format(i));assert(x.surface_get_material(i).resource_name==y.surface_get_material(i).resource_name)
 print("SPLIT_BLOCK ",JSON.stringify(result));quit()

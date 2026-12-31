extends SceneTree
func _initialize()->void:call_deferred("run")
func run()->void:
 var out:=OS.get_cmdline_user_args()[0]
 var pck:=PCKPacker.new();var t:=Time.get_ticks_usec()
 assert(pck.pck_start(out)==OK)
 var count:=0
 for n in DirAccess.get_files_at("res://art"):
  if not n.ends_with(".glb.import"):continue
  var cfg:=ConfigFile.new();assert(cfg.load("res://art/"+n)==OK)
  var path:String=cfg.get_value("remap","path")
  assert(path.begins_with("res://.godot/imported/"))
  assert(pck.add_file("res://art/"+n,ProjectSettings.globalize_path("res://art/"+n))==OK)
  assert(pck.add_file(path,ProjectSettings.globalize_path(path))==OK)
  count+=1
 assert(count==12);assert(pck.flush()==OK)
 print("PACK_NATIVE ",JSON.stringify({"count":count,"seconds":float(Time.get_ticks_usec()-t)/1000000.0}));quit()

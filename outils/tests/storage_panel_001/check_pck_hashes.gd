extends SceneTree
func _initialize()->void:call_deferred("run")
func run()->void:
 var expected:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://expected.json"));var p=OS.get_cmdline_user_args()[0]
 assert(ProjectSettings.load_resource_pack(p,false));var n=0
 for path in expected:
  assert(FileAccess.get_sha256(path)==expected[path]);n+=1
 print("PCK_NATIVE_HASHES ",n,"/",expected.size());quit()

extends SceneTree
## Future graphic probe only, not a headless test. Run in an isolated graphic session.
## Creates no input actions and uses no audio. Viewport images are a review aid.
func _initialize():
    call_deferred("capture")
func capture() -> void:
    if DisplayServer.get_name() == "headless":
        printerr("Headless/dummy renderer refused: no valid graphic proof")
        quit(3);return
    var args:=OS.get_cmdline_user_args()
    if args.size()!=1 or not args[0].begins_with("--out="):
        printerr("Specify fresh output directory --out=/absolute/path")
        quit(2);return
    var dest:=args[0].trim_prefix("--out=")
    if not dest.is_absolute_path() or DirAccess.dir_exists_absolute(dest) or FileAccess.file_exists(dest):
        printerr("fresh absolute destination required");quit(2);return
    if DirAccess.make_dir_recursive_absolute(dest)!=OK:quit(2);return
    var vp:=SubViewport.new();vp.size=Vector2i(640,360);vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS;vp.own_world_3d=true;root.add_child(vp)
    var result:={"schema":"local-glass-ab-captures/1","renderer":RenderingServer.get_current_rendering_method(),"display":DisplayServer.get_name(),"size":[640,360],"advisory_only":true,"captures":{}}
    var pixels:={}
    for mode in ["A","B"]:
        var scene:PackedScene=load("res://preview_"+String(mode)+".tscn")
        var instance:=scene.instantiate();vp.add_child(instance)
        for i in range(4):await RenderingServer.frame_post_draw
        var im:=vp.get_texture().get_image()
        if im==null or im.is_empty() or im.get_size()!=Vector2i(640,360):
            printerr("invalid graphic readback");quit(1);return
        var path:=dest.path_join(String(mode)+".png")
        if im.save_png(path)!=OK:quit(1);return
        var samples:={}
        var points:={"left_upper":Vector2i(275,137),"left_lower":Vector2i(275,223),"glass_upper":Vector2i(365,137),"glass_lower":Vector2i(365,223)}
        for label in points:
            var c:Color=im.get_pixelv(points[label]);samples[label]=[c.r,c.g,c.b,c.a]
        pixels[mode]=samples
        result.captures[mode]={"sha256":FileAccess.get_sha256(path),"samples":samples}
        vp.remove_child(instance);instance.free()
    result["limitation"]="Sample comparison and images need independent review; this fixture is not the native game shader or real decor."
    var f:=FileAccess.open(dest.path_join("receipt.json"),FileAccess.WRITE)
    if f==null:quit(1);return
    f.store_string(JSON.stringify(result,"  ")+"\n");f.close()
    print(JSON.stringify(result));quit()

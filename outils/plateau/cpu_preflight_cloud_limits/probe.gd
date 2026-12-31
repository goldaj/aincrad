extends SceneTree
func _initialize():call_deferred("run")
func run():
 var node:=MeshInstance3D.new();node.mesh=BoxMesh.new();root.add_child(node)
 var cam:=Camera3D.new();cam.position=Vector3(0,0,3);root.add_child(cam);cam.current=true
 var light:=DirectionalLight3D.new();root.add_child(light)
 await process_frame
 await process_frame
 var t:=root.get_texture()
 var im:Image=t.get_image() if t!=null else null
 print("RENDER_PROBE ",JSON.stringify({"display":DisplayServer.get_name(),"rendering_method":RenderingServer.get_current_rendering_method(),"adapter":RenderingServer.get_video_adapter_name(),"image_null":im==null,"image_empty":im==null or im.is_empty()}))
 quit()

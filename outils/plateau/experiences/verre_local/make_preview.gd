extends SceneTree
const PART = preload("res://glass_partition.gd")
## Synthetic target: two independently colored tiles behind glass, not a game asset.
func material(color: Color) -> StandardMaterial3D:
    var m := StandardMaterial3D.new()
    m.albedo_color=color
    m.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED
    return m
func box(parent: Node3D, name: String, pos: Vector3, size: Vector3, color: Color) -> void:
    var n := MeshInstance3D.new()
    n.name=name
    var mesh := BoxMesh.new()
    mesh.size=size
    mesh.material=material(color)
    n.mesh=mesh
    parent.add_child(n); n.owner=parent; n.position=pos
func make_mesh() -> ArrayMesh:
    var a := ArrayMesh.new()
    a.resource_name="SerieOpticalFixture_0"
    var ar := []; ar.resize(Mesh.ARRAY_MAX)
    ar[Mesh.ARRAY_VERTEX] = PackedVector3Array([Vector3(-1,-1,0),Vector3(-1,1,0),Vector3(0,1,0),Vector3(0,-1,0),Vector3(0,-1,0),Vector3(0,1,0),Vector3(1,1,0),Vector3(1,-1,0)])
    var ns := PackedVector3Array(); var uv := PackedVector2Array();var u2:=PackedVector2Array();var colors:=PackedColorArray()
    for i in range(8):
        ns.append(Vector3.BACK); uv.append(Vector2(float(i%4)/3.0,float(i%2)));u2.append(Vector2(2 if i<4 else 6,0));colors.append(Color(0.8,0.8,0.8,1))
    ar[Mesh.ARRAY_NORMAL]=ns;ar[Mesh.ARRAY_TEX_UV]=uv;ar[Mesh.ARRAY_TEX_UV2]=u2;ar[Mesh.ARRAY_COLOR]=colors
    ar[Mesh.ARRAY_INDEX]=PackedInt32Array([0,1,2,4,5,6,0,2,3,4,6,7])
    a.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar)
    a.surface_set_material(0,material(Color(0.22,0.31,0.43)))
    return a
func _initialize() -> void:
    for mode in ["A","B"]:
        var root := Node3D.new(); root.name="Proof"
        var m := make_mesh()
        var r := PART.apply(m,"SerieOpticalFixture_0",{"schema":"local-glass-split/1","scope":"local-decoration","mesh_name":"SerieOpticalFixture_0","layer":6},mode)
        if not r.ok:
            printerr(r);quit(1);return
        var instance := MeshInstance3D.new();instance.name="OpticalFixture";instance.mesh=r.mesh; root.add_child(instance);instance.owner=root
        box(root,"BehindOpaque",Vector3(-.5,0,-.22),Vector3(.86,1.8,.07),Color(1.0,0.15,0.1))
        box(root,"BehindGlassUpper",Vector3(.5,.46,-.22),Vector3(.86,.85,.07),Color(0.1,0.88,0.2))
        box(root,"BehindGlassLower",Vector3(.5,-.46,-.22),Vector3(.86,.85,.07),Color(0.85,0.15,0.65))
        var cam:=Camera3D.new();cam.name="Camera";root.add_child(cam);cam.owner=root;cam.position=Vector3(0,0,3.8);cam.current=true;cam.fov=55
        var light:=DirectionalLight3D.new();root.add_child(light);light.owner=root;light.rotation_degrees=Vector3(-30,20,0)
        var scene:=PackedScene.new();scene.pack(root)
        var path: String = "res://preview_"+mode+".tscn"
        var code:=ResourceSaver.save(scene,path)
        if code!=OK:
            printerr(code);quit(1);return
        var loaded: PackedScene = load(path)
        var verify:=loaded.instantiate()
        var v:MeshInstance3D=verify.get_node("OpticalFixture")
        if v.mesh.get_surface_count()!=2 or verify.get_node("BehindGlassUpper").position.z>=0 or verify.get_node("BehindGlassLower").position.z>=0:
            printerr("fixture verification failed");quit(1);return
        print("fixture ",mode," surfaces=",v.mesh.get_surface_count()," background nodes at z=-.22, camera +3.8; not rendered")
        verify.free();root.free()
    quit()

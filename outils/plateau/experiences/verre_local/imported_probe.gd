extends SceneTree
const PART = preload("res://glass_partition.gd")
func scan(n: Node) -> void:
    if n is MeshInstance3D and n.mesh is ArrayMesh:
        var name: String = n.mesh.resource_name
        if "Vestiaire" in name:
            var m:ArrayMesh=n.mesh
            var a: Array = m.surface_get_arrays(0)
            var d := {}
            for u in a[Mesh.ARRAY_TEX_UV2]: d[u.x] = d.get(u.x,0)+1
            print("imported UV2 values ",d)
            var p := PART.apply(m,name,{"schema":"local-glass-split/1","scope":"local-decoration","mesh_name":name,"layer":6},"B")
            print("imported witness ",name," node ",n.name," format ",m.surface_get_format(0)," result ",p.ok," reason ",p.get("error","exact"))
            if p.ok:
                for q in p.surfaces: print("triangles opaque=",q.opaque_triangles," glass=",q.glass_triangles)
    for c in n.get_children(): scan(c)
func _initialize():
    var a:=OS.get_cmdline_user_args()
    var d:=GLTFDocument.new();var s:=GLTFState.new()
    var code:=d.append_from_file(a[0],s,64)
    if code != OK: printerr(code);quit(1);return
    var root:=d.generate_scene(s);scan(root);root.free();quit()

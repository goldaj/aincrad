extends SceneTree
const PART = preload("res://glass_partition.gd")
var checks := 0
var failures := 0
func check(condition: bool, label: String) -> void:
    checks += 1
    if not condition:
        failures += 1
        printerr("FAIL ",label)
func synthetic(layer: float = 6.0, mixed: bool = false, missing: bool = false, lod: bool = false, angled: bool = false) -> ArrayMesh:
    var a := ArrayMesh.new()
    var arrays := []
    arrays.resize(Mesh.ARRAY_MAX)
    arrays[Mesh.ARRAY_VERTEX] = PackedVector3Array([Vector3(-1,-1,0),Vector3(-1,1,0),Vector3(0,1,0),Vector3(0,-1,0),Vector3(0,-1,0),Vector3(0,1,0),Vector3(1,1,0),Vector3(1,-1,0)])
    arrays[Mesh.ARRAY_NORMAL] = PackedVector3Array([Vector3.BACK,Vector3.BACK,Vector3.BACK,Vector3.BACK,Vector3.BACK,Vector3.BACK,Vector3.BACK,Vector3.BACK])
    if angled:
        var ns := PackedVector3Array()
        for i in range(8): ns.append(Vector3(0.1+0.07*i, 0.2-0.01*i,1.0).normalized())
        arrays[Mesh.ARRAY_NORMAL] = ns
    var tangents := PackedFloat32Array()
    var colors := PackedColorArray()
    var uv := PackedVector2Array()
    var uv2 := PackedVector2Array()
    var custom := PackedFloat32Array()
    for i in range(8):
        tangents.append_array(PackedFloat32Array([1,0,0,1]))
        colors.append(Color(0.2+0.07*i,0.5,0.7,1))
        uv.append(Vector2(float(i)/7.0, float(i%2)))
        uv2.append(Vector2(2.0 if i<4 or (mixed and i==7) else layer, float(i%2)))
        custom.append_array(PackedFloat32Array([i*0.25,1.0-i*0.05,0.25,0.5]))
    arrays[Mesh.ARRAY_TANGENT] = tangents
    arrays[Mesh.ARRAY_COLOR] = colors
    arrays[Mesh.ARRAY_TEX_UV] = uv
    if not missing: arrays[Mesh.ARRAY_TEX_UV2] = uv2
    arrays[Mesh.ARRAY_CUSTOM0] = custom
    arrays[Mesh.ARRAY_INDEX] = PackedInt32Array([0,1,2,4,5,6,0,2,3,4,6,7])
    a.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arrays,[],{1.0: PackedInt32Array([0,1,2])} if lod else {},Mesh.ARRAY_CUSTOM_RGBA_FLOAT << Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT)
    var mat := StandardMaterial3D.new()
    mat.albedo_color = Color(0.4,0.3,0.2)
    a.surface_set_material(0,mat)
    a.surface_set_name(0,"source")
    a.resource_name = "SerieGlassDecoration_0"
    return a
func _initialize() -> void:
    var mesh := synthetic()
    var source := mesh.surface_get_arrays(0)
    var mat := mesh.surface_get_material(0)
    var req := {"schema":"local-glass-split/1","scope":"local-decoration","mesh_name":"SerieGlassDecoration_0","layer":6}
    var no := PART.apply(mesh,"Window",null)
    check(no.ok and no.mesh==mesh and not no.split,"no opt-in resource identity")
    var old_plan := {"series":{"SerieGlassDecoration_0":[[0,0,0,0]]}}
    var old_json := JSON.stringify(old_plan)
    var old_contract := PART.declarations(old_plan,["SerieGlassDecoration_0"])
    check(old_contract.ok and old_contract.targets.is_empty() and JSON.stringify(old_plan)==old_json,"old plan byte stable")
    var new_plan := old_plan.duplicate(true)
    new_plan.verre_local = [req]
    var new_json := JSON.stringify(new_plan)
    var decl := PART.declarations(new_plan,["SerieGlassDecoration_0"])
    check(decl.ok and decl.targets["SerieGlassDecoration_0"]==req and JSON.stringify(new_plan)==new_json,"exact plan declaration no mutation")
    var window_req := req.duplicate(); window_req.mesh_name = "SerieCroisee_0"
    check(not PART.declarations({"series":{"SerieCroisee_0":[[0,0,0,0]]},"verre_local":[window_req]},["SerieCroisee_0"]).ok,"windows excluded even explicit")
    check(not PART.declarations({"series":{},"verre_local":[req]},["SerieGlassDecoration_0"]).ok,"not plan series")
    check(not PART.declarations({"series":old_plan.series,"verre_local":[req,req]},["SerieGlassDecoration_0"]).ok,"duplicate declaration")
    check(not PART.declarations(new_plan,[]).ok,"missing exact asset")
    var a := PART.apply(mesh,"SerieGlassDecoration_0",req,"A")
    var b := PART.apply(mesh,"SerieGlassDecoration_0",req,"B")
    print("A ",a.get("error","ok")," B ",b.get("error","ok"))
    check(a.ok,"A split")
    check(b.ok,"B split")
    if a.ok and b.ok:
        check(a.mesh.get_surface_count()==2 and b.mesh.get_surface_count()==2,"surface counts")
        var expected := [PackedInt32Array([0,1,2,0,2,3]),PackedInt32Array([4,5,6,4,6,7])]
        for s in range(2):
            var aa: Array = a.mesh.surface_get_arrays(s)
            var bb: Array = b.mesh.surface_get_arrays(s)
            for i in range(Mesh.ARRAY_MAX):
                if i != Mesh.ARRAY_INDEX: check(aa[i]==source[i] and bb[i]==source[i],"channel %s surface %s"%[i,s])
            check(aa[Mesh.ARRAY_INDEX]==expected[s] and bb[Mesh.ARRAY_INDEX]==expected[s],"index stream %s"%s)
            check(a.mesh.surface_get_material(s)==mat,"A retains opaque material %s"%s)
        check(b.mesh.surface_get_material(0)==mat,"B opaque identity")
        check(b.mesh.surface_get_material(1) is ShaderMaterial,"B only glass shader")
        check(a.surfaces[0].assignment==PackedByteArray([0,1,0,1]),"reversible triangle assignment")
        var node := MeshInstance3D.new()
        var pose := Transform3D(Basis(Vector3.UP,0.65),Vector3(2,-1,4))
        node.transform=pose
        node.mesh=mesh
        node.mesh=b.mesh
        check(node.transform==pose,"pose unchanged")
        node.free()
    check(mesh.get_surface_count()==1 and mesh.surface_get_arrays(0)==source and mesh.surface_get_material(0)==mat,"source unchanged")
    check(not PART.apply(mesh,"Window",req).ok,"no implicit window match")
    check(not PART.apply(mesh,"SerieGlassDecoration_0",{"schema":"local-glass-split/1","scope":"local-decoration","mesh_name":"SerieGlassDecoration_0","layer":7}).ok,"missing layer refused")
    check(not PART.apply(synthetic(6,true),"SerieGlassDecoration_0",req).ok,"mixed triangle refused")
    check(not PART.apply(synthetic(6.25),"SerieGlassDecoration_0",req).ok,"noninteger triangle refused")
    check(not PART.apply(synthetic(6,false,true),"SerieGlassDecoration_0",req).ok,"missing UV2 refused")
    check(not PART.apply(synthetic(6,false,false,true),"SerieGlassDecoration_0",req).ok,"LOD refused rather than lost")
    var curved := synthetic(6,false,false,false,true)
    var curved_result := PART.apply(curved,"SerieGlassDecoration_0",req)
    print("NONAXIS ",curved_result.get("error","exact"))
    check(curved_result.ok or curved_result.get("error")=="round-trip changed array or indices","non-axis arrays exact or explicit fail-closed")
    if curved_result.ok:
        check(PART._same_attributes(curved.surface_get_arrays(0),curved_result.mesh.surface_get_arrays(0)),"non-axis source preserved")
    var multis := synthetic()
    var second_arrays := synthetic().surface_get_arrays(0)
    multis.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,second_arrays,[],{},Mesh.ARRAY_CUSTOM_RGBA_FLOAT << Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT)
    var multi_out := PART.apply(multis,"SerieGlassDecoration_0",req,"B")
    check(multi_out.ok and multi_out.mesh.get_surface_count()==4 and multi_out.surfaces.size()==2,"multi-surface partition")
    if multi_out.ok:
        check(multi_out.mesh.surface_get_arrays(2)[Mesh.ARRAY_INDEX]==PackedInt32Array([0,1,2,0,2,3]),"multi-surface index stable")
    check(not PART.apply(mesh,"SerieGlassDecoration_0",req,"C").ok,"unknown mode refused")
    check(not PART.apply(mesh,"SerieGlassDecoration_0",{"schema":"local-glass-split/1","scope":"local-decoration","mesh_name":"SerieGlassDecoration_0","layer":6.0}).ok,"float layer refused")
    print("RESULT ",checks," checks, ",failures," failures")
    quit(1 if failures else 0)

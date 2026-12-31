extends SceneTree
const PART = preload("res://glass_partition.gd")
func find_node(n: Node, name: String) -> MeshInstance3D:
    if n is MeshInstance3D and n.name == name: return n
    for c in n.get_children():
        var r:=find_node(c,name)
        if r!=null:return r
    return null
func load_glb(path: String, flags: int = 0) -> Node:
    var s:=GLTFState.new();var d:=GLTFDocument.new()
    var code:=d.append_from_file(path,s,flags)
    if code != OK:return null
    return d.generate_scene(s)
func vertex_key(ar: Array, i:int) -> String:
    var v: Array = []
    for k in [Mesh.ARRAY_VERTEX,Mesh.ARRAY_NORMAL,Mesh.ARRAY_COLOR,Mesh.ARRAY_TEX_UV,Mesh.ARRAY_TEX_UV2]:
        if ar[k]!=null:v.append(ar[k][i])
    if ar[Mesh.ARRAY_TANGENT]!=null:
        v.append(ar[Mesh.ARRAY_TANGENT].slice(i*4,i*4+4))
    return var_to_bytes(v).hex_encode()
func triangles(ar: Array) -> Dictionary:
    var out:={}; var ids:PackedInt32Array=ar[Mesh.ARRAY_INDEX]
    for j in range(0,ids.size(),3):
        var a:=vertex_key(ar,ids[j]);var b:=vertex_key(ar,ids[j+1]);var c:=vertex_key(ar,ids[j+2]);var variants:=[a+b+c,b+c+a,c+a+b];variants.sort(); var k:String=variants[0];out[k]=out.get(k,0)+1
    return out
func byte_counts(mesh:ArrayMesh)->Dictionary:
    var result:={}
    for surface in mesh._get_surfaces():
        for k in surface:
            if surface[k] is PackedByteArray:result[k]=result.get(k,0)+surface[k].size()
    return result
func _initialize():
    var args:=OS.get_cmdline_user_args()
    var name:=args[2]
    for flag in [0,64]:
        var start:=Time.get_ticks_usec();var a:=load_glb(args[0],flag);var elapsed_a:=Time.get_ticks_usec()-start;start=Time.get_ticks_usec();var b:=load_glb(args[1],flag);var elapsed_b:=Time.get_ticks_usec()-start
        if a==null or b==null:printerr("failed GLTF import");quit(1);return
        var x:=find_node(a,name);var y:=find_node(b,name)
        if x==null or y==null:printerr("missing target");quit(1);return
        var m:ArrayMesh=x.mesh;var n:ArrayMesh=y.mesh
        print("import times us ",elapsed_a,"/",elapsed_b," serialized buffers bytes ",byte_counts(m),"/",byte_counts(n))
        var source:Array=m.surface_get_arrays(0); print("flags ",flag," formats ",m.surface_get_format(0)," source surfaces ",m.get_surface_count()," split ",n.get_surface_count()," transforms equal ",x.transform==y.transform)
        var before:=triangles(source); var after:={}
        for i in range(n.get_surface_count()):
            var arrays:Array=n.surface_get_arrays(i);var diff:=[]
            for k in range(Mesh.ARRAY_MAX):
                if k!=Mesh.ARRAY_INDEX and source[k]!=arrays[k]:diff.append(k)
            var ts:=triangles(arrays)
            for k in ts:after[k]=after.get(k,0)+ts[k]
            var codes:={}
            for j in arrays[Mesh.ARRAY_INDEX]:
                var c=arrays[Mesh.ARRAY_TEX_UV2][j].x;codes[c]=codes.get(c,0)+1
            print("surface ",i," vertex ",arrays[Mesh.ARRAY_VERTEX].size()," source ",source[Mesh.ARRAY_VERTEX].size()," array diff ",diff," used uv codes ",codes," triangle count ",arrays[Mesh.ARRAY_INDEX].size()/3)
        var unmatched_before:=0;var unmatched_after:=0
        for k in before:unmatched_before+=maxi(0,before[k]-after.get(k,0))
        for k in after:unmatched_after+=maxi(0,after[k]-before.get(k,0))
        print("oriented triangle all-attribute multiset exact ",unmatched_before==0 and unmatched_after==0," unmatched before/after ",unmatched_before,"/",unmatched_after)
        a.free();b.free()
    quit()

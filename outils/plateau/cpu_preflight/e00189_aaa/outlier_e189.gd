extends SceneTree

var plan: Dictionary
var cameras: Dictionary
var container: Node3D
var lot_count: int = 0
var instances: int = 0
var tri_count: int = 0

func _initialize():
    call_deferred("_run")

func _run():
    plan = JSON.parse_string(FileAccess.get_file_as_string("res://candidate.json"))
    cameras = JSON.parse_string(FileAccess.get_file_as_string("res://cameras.json"))
    assert(cameras.size() > 0)
    var world_scene = load("res://candidate.glb").instantiate()
    container = Node3D.new()
    root.add_child(container)
    var stack = [world_scene]
    var names = {}
    while not stack.is_empty():
        var node = stack.pop_back()
        stack.append_array(node.get_children())
        if not node is MeshInstance3D:
            continue
        var n: String = node.name
        if n.begins_with("Appuis"):
            continue
        lot_count += 1
        names[n] = true
        var mesh: Mesh = node.mesh
        var shape = mesh.create_trimesh_shape()
        shape.backface_collision = true
        var poses = plan.get("series", {}).get(n, [[0.,0.,0.,0.]])
        for i in range(poses.size()):
            var p = poses[i]
            var body = StaticBody3D.new()
            body.name = n + "__" + str(i)
            container.add_child(body)
            body.transform = Transform3D(Basis(Vector3.UP, -float(p[3])), Vector3(p[0],p[1],p[2]))
            var collision = CollisionShape3D.new()
            body.add_child(collision)
            collision.shape = shape
            instances += 1
            tri_count += shape.get_faces().size() / 3
    world_scene.free()
    for n in plan.get("series", {}):
        if not names.has(n):
            push_error("missing mesh " + n)
            quit(2)
            return
    await physics_frame
    await physics_frame
    var space = root.world_3d.direct_space_state
    var results = []
    var witness = []
    for name in cameras:
        var p = cameras[name]
        var eye = Vector3(p[0],p[1],p[2])
        var target = Vector3(p[3],p[4],p[5])
        var basis = Basis.looking_at((target-eye).normalized(), Vector3.UP)
        var vh = tan(deg_to_rad(p[6])/2)
        var hh = vh*16.0/9.0
        var rays = []
        for dy in [-.8,-.4,0.,.4,.8]:
            for dx in [-.8,-.4,0.,.4,.8]:
                var direction = basis * Vector3(dx*hh,dy*vh,-1).normalized()
                var query = PhysicsRayQueryParameters3D.create(eye,eye+200*direction)
                var hit = space.intersect_ray(query)
                if name == "detail-lit-bas" and dx == 0.0 and dy in [-0.8,-0.4]:
                    witness=[]
                    var body = container.get_node("CouchettesRelevesTroisOccupants_0__0")
                    var faces = body.get_child(0).shape.get_faces()
                    for i in range(0, faces.size(), 3):
                        var v = Geometry3D.ray_intersects_triangle(eye, direction, body.transform * faces[i],body.transform * faces[i+1],body.transform * faces[i+2])
                        if v != null:
                            witness.append({"distance":eye.distance_to(v), "triangle":i/3, "vertices":[str(body.transform*faces[i]),str(body.transform*faces[i+1]),str(body.transform*faces[i+2])], "position":str(v)})
                    print("outlier ",eye," ",direction," ",hit," triangle ray hits ",witness)
                rays.append({"sample":[dx,dy],"mesh":null if hit.is_empty() else str(hit.collider.name),"distance_m":null if hit.is_empty() else eye.distance_to(hit.position)})
        results.append({"name":name,"plan_pose":p,"rays":rays})
    var f = FileAccess.open("res://native-rays.json", FileAccess.WRITE)
    f.store_string(JSON.stringify({"views":results,"lots":lot_count,"instances":instances,"triangles":tri_count,"engine":Engine.get_version_info(),"device":"headless physics only","glb_sha256":FileAccess.get_sha256("res://candidate.glb"),"plan_sha256":FileAccess.get_sha256("res://candidate.json")}, "  "))
    f.close()
    quit(0)

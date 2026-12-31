extends RefCounted
## Rigid local indexed mesh only. Experimental: no visual validation implied.
## Full vertex arrays are duplicated per output surface, original indices preserved exactly.
const SHADER = preload("res://glass_local.gdshader")
const SCHEMA = "local-glass-split/1"

static func _error(message: String) -> Dictionary:
    return {"ok": false, "error": message}

static func _same_attributes(before: Array, after: Array) -> bool:
    for i in range(Mesh.ARRAY_MAX):
        if i != Mesh.ARRAY_INDEX and before[i] != after[i]:
            return false
    return true

## Validate authored opt-in once, before mutation. The plan producer must classify
## furniture; architectural series names are explicitly refused, not inferred glass.
static func declarations(plan: Dictionary, actual_mesh_names: Array) -> Dictionary:
    if not plan.has("verre_local"):
        return {"ok": true, "targets": {}}
    if not plan.verre_local is Array or not plan.get("series") is Dictionary:
        return _error("invalid plan-local declaration")
    var targets := {}
    for request in plan.verre_local:
        if not request is Dictionary or request.size() != 4 or request.get("schema") != SCHEMA or request.get("scope") != "local-decoration" or not request.get("mesh_name") is String or not request.get("layer") is int:
            return _error("invalid declaration")
        var name: String = request.mesh_name
        var lower := name.to_lower()
        if not lower.begins_with("serie") or "croisee" in lower or "croisée" in lower or "fenetre" in lower or "fenêtre" in lower or "window" in lower or "huis" in lower or "appuis" in lower:
            return _error("architectural/non-series target refused")
        if name not in actual_mesh_names or not plan.series.has(name) or targets.has(name):
            return _error("unknown or duplicate target")
        if request.layer < 0 or request.layer > 65535:
            return _error("layer outside integer domain")
        targets[name] = request.duplicate(true)
    return {"ok": true, "targets": targets}

static func apply(mesh: ArrayMesh, mesh_name: String, request: Variant, mode: String = "A") -> Dictionary:
    # No field means no work; same Resource identity, no material mutation.
    if request == null:
        return {"ok": true, "mesh": mesh, "split": false, "reason": "no opt-in"}
    if mesh == null or not request is Dictionary:
        return _error("invalid mesh or request")
    if request.size() != 4 or request.get("scope") != "local-decoration" or request.get("schema") != SCHEMA or not request.get("mesh_name") is String or not request.get("layer") is int:
        return _error("invalid explicit schema")
    if mesh_name != request.mesh_name or mesh_name.is_empty():
        return _error("exact mesh name mismatch")
    # Must also have passed declarations(plan, names) in a real adapter.
    if mode != "A" and mode != "B":
        return _error("unknown A/B mode")
    if request.layer < 0 or request.layer > 65535:
        return _error("layer outside integer domain")
    if mesh.get_blend_shape_count() != 0 or mesh.get_surface_count() == 0:
        return _error("blend shapes/empty mesh unsupported")
    var result := ArrayMesh.new()
    result.resource_name = mesh.resource_name
    result.custom_aabb = mesh.custom_aabb
    var glass_material := ShaderMaterial.new()
    glass_material.shader = SHADER
    var receipt: Array = []
    var total_glass := 0
    if not mesh.has_method("_get_surfaces"):
        return _error("native surface metadata API unavailable")
    var raw_surfaces: Array = mesh._get_surfaces()
    if raw_surfaces.size() != mesh.get_surface_count():
        return _error("cannot inspect native surface metadata")
    for s in range(mesh.get_surface_count()):
        if mesh.surface_get_primitive_type(s) != Mesh.PRIMITIVE_TRIANGLES or not raw_surfaces[s].get("lods", {}).is_empty():
            return _error("non-triangle or LOD surface unsupported")
        var source: Array = mesh.surface_get_arrays(s)
        if source[Mesh.ARRAY_VERTEX] == null or source[Mesh.ARRAY_TEX_UV2] == null or source[Mesh.ARRAY_INDEX] == null:
            return _error("vertex/UV2/index required")
        if source[Mesh.ARRAY_BONES] != null or source[Mesh.ARRAY_WEIGHTS] != null:
            return _error("skinned surface unsupported")
        var indices: PackedInt32Array = source[Mesh.ARRAY_INDEX]
        var positions: PackedVector3Array = source[Mesh.ARRAY_VERTEX]
        var uv2: PackedVector2Array = source[Mesh.ARRAY_TEX_UV2]
        if indices.is_empty() or indices.size() % 3 != 0 or uv2.size() != positions.size():
            return _error("invalid array layout")
        var opaque := PackedInt32Array()
        var glass := PackedInt32Array()
        var assignment := PackedByteArray()
        for t in range(0, indices.size(), 3):
            var code := -1
            for i in range(3):
                var v := indices[t+i]
                if v < 0 or v >= positions.size():
                    return _error("index outside vertex range")
                var x := uv2[v].x
                if not is_finite(x) or x < 0.0 or x > 65535.0 or x != floor(x):
                    return _error("noninteger layer")
                if i == 0:
                    code = int(x)
                elif code != int(x):
                    return _error("mixed layer triangle")
            var is_glass: bool = code == request.layer
            assignment.append(1 if is_glass else 0)
            if is_glass:
                for i in range(3): glass.append(indices[t+i])
            else:
                for i in range(3): opaque.append(indices[t+i])
        total_glass += glass.size() / 3
        var material := mesh.surface_get_material(s)
        var format: int = mesh.surface_get_format(s)
        # Preserve native channel flags and verify readback. No compaction or reconstructed normals.
        for part in [0,1]:
            var selected: PackedInt32Array = opaque if part == 0 else glass
            if selected.is_empty(): continue
            var arrays := source.duplicate()
            arrays[Mesh.ARRAY_INDEX] = selected
            result.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays, [], {}, format)
            var j := result.get_surface_count()-1
            if j < 0 or not _same_attributes(source, result.surface_get_arrays(j)) or result.surface_get_arrays(j)[Mesh.ARRAY_INDEX] != selected:
                return _error("round-trip changed array or indices")
            result.surface_set_name(j, mesh.surface_get_name(s) + ("_opaque" if part == 0 else "_glass"))
            result.surface_set_material(j, glass_material if mode == "B" and part == 1 else material)
        receipt.append({"surface": s, "opaque_triangles": opaque.size()/3, "glass_triangles": glass.size()/3, "assignment": assignment})
    if total_glass == 0:
        return _error("explicit layer not present")
    return {"ok": true, "mesh": result, "split": true, "mode": mode, "surfaces": receipt}

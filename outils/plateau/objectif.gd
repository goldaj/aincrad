extends RefCounted
## Objectif à décentrement pour la visite d'architecture sur PC.
## L'œil reste où l'on marche. Le rayon au centre vise toujours le même point.

static func cadrer(camera: Camera3D, champ: float, maintien: float) -> void:
	var direction := -camera.global_basis.z.normalized()
	var visee := asin(clampf(direction.y, -1.0, 1.0))
	var cap := atan2(-direction.x, -direction.z)
	var decalage := visee * maintien
	camera.keep_aspect = Camera3D.KEEP_HEIGHT
	camera.set_perspective(champ, camera.near, camera.far)
	if absf(decalage) < .00001:
		return
	camera.global_rotation = Vector3(visee - decalage, cap, 0)
	var hauteur := 2. * camera.near * tan(deg_to_rad(champ) * .5)
	var centre := camera.near * tan(decalage)
	camera.set_frustum(hauteur, Vector2(0, centre), camera.near, camera.far)

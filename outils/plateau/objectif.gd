extends RefCounted
## Objectif à décentrement pour la visite d'architecture sur PC.
## L'œil reste où l'on marche. Le rayon au centre vise toujours le même point.

static func cadrer(camera: Camera3D, champ: float, maintien: float, roulis := 0.) -> void:
	var direction := -camera.global_basis.z.normalized()
	var visee := asin(clampf(direction.y, -1.0, 1.0))
	var cap := atan2(-direction.x, -direction.z)
	var decalage := visee * maintien
	camera.keep_aspect = Camera3D.KEEP_HEIGHT
	camera.set_perspective(champ, camera.near, camera.far)
	var angle := deg_to_rad(roulis)
	if absf(decalage) < .00001:
		if absf(angle) > .00001: camera.rotate_object_local(Vector3.BACK,angle)
		return
	camera.global_rotation = Vector3(visee - decalage, cap, 0)
	var hauteur := 2. * camera.near * tan(deg_to_rad(champ) * .5)
	var centre := camera.near * tan(decalage)
	# Décaler aussi la fenêtre du capteur après rotation afin de garder la visée centrée.
	if absf(angle) > .00001: camera.rotate_object_local(Vector3.BACK, angle)
	camera.set_frustum(hauteur, Vector2(sin(angle),cos(angle))*centre, camera.near, camera.far)

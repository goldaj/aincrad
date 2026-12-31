extends RefCounted
## Cadrage documentaire d'une façade : ne déplace jamais le joueur ou la rue.
const MASQUE:=7
const MARGE:=.52
const RAYON:=.26
const RECUL_MAX:=8.15

static func rayon(espace:PhysicsDirectSpaceState3D,a:Vector3,b:Vector3,exclus:Array[RID]) -> Dictionary:
	if a.distance_squared_to(b)<.00001: return {}
	var q:=PhysicsRayQueryParameters3D.create(a,b,MASQUE,exclus)
	q.hit_from_inside=true
	return espace.intersect_ray(q)

static func sphere_libre(espace:PhysicsDirectSpaceState3D,point:Vector3,exclus:Array[RID]) -> bool:
	var q:=PhysicsShapeQueryParameters3D.new()
	var sphere:=SphereShape3D.new()
	sphere.radius=RAYON
	q.shape=sphere
	q.transform=Transform3D(Basis.IDENTITY,point)
	q.collision_mask=MASQUE
	q.exclude=exclus
	return espace.intersect_shape(q,1).is_empty()

static func calculer(espace:PhysicsDirectSpaceState3D,oeil:Vector3,dehors:Vector3,recul_seuil:float,exclus:Array[RID],largeur:=5.0) -> Dictionary:
	# Recul mesuré depuis l'oeil réellement atteint par le joueur; la caméra
	# conserve au moins .52 m de marge au mur opposé (sphère .26 m).
	var recul:=RECUL_MAX
	var bout:=oeil+dehors*recul+Vector3.UP*.43
	var limite:=rayon(espace,oeil,bout,exclus)
	if not limite.is_empty():
		recul=maxf(0.,oeil.distance_to(limite.position)-MARGE)
	var nb:=ceili(recul/.35)+1
	for pas in nb:
		var distance:=maxf(0.,recul-pas*.35)
		var position:=oeil+dehors*distance+Vector3.UP*(.43*distance/RECUL_MAX)
		if not sphere_libre(espace,position,exclus) or not rayon(espace,oeil,position,exclus).is_empty(): continue
		# Viser un point à .24 m devant l'aplomb du seuil, jamais derrière la porte.
		# Si une avancée obstrue la vue haute, rabaisser jusqu'au regard du joueur.
		var profondeur:=maxf(.0,recul_seuil-.24)
		var hauteur:=minf(2.7,(distance+recul_seuil)*.29)
		for cote in [hauteur,hauteur*.5,.0]:
			var cible:Vector3=oeil-dehors*profondeur+Vector3.UP*float(cote)
			if not rayon(espace,position,cible,exclus).is_empty(): continue
			# Grande perspective dans une rue étroite, mais sans fisheye.
			var fov:=clampf(rad_to_deg(2.*atan2(largeur*.5,maxf(1.,position.distance_to(cible))))*1.65,60.,91.)
			return {"ok":true,"position":position,"cible":cible,"recul":distance,"fov":fov}
	return {"ok":false,"position":oeil,"cible":oeil-dehors,"recul":0.,"fov":75.}

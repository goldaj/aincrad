extends SceneTree
## Éprouver le recul réel avec mur opposé, avancée, exclusion et espace dégagé.
const Cadrage:=preload("cadrage_facade_001.gd")
var n:=0
var erreurs:=0
var monde:=Node3D.new()
func _initialize() -> void: call_deferred("_lancer")
func controle(ok:bool,msg:String) -> void:
	n+=1
	if not ok:
		erreurs+=1
		printerr(msg)
func mur(centre:Vector3,taille:Vector3,couche:=2) -> StaticBody3D:
	var b:=StaticBody3D.new()
	b.position=centre
	b.collision_layer=couche
	var c:=CollisionShape3D.new()
	var boite:=BoxShape3D.new()
	boite.size=taille
	c.shape=boite
	b.add_child(c)
	monde.add_child(b)
	return b
func attendre() -> void:
	for i in 4: await physics_frame
func _lancer() -> void:
	root.add_child(monde)
	mur(Vector3(0,-.3,5),Vector3(20,.5,20),1)
	mur(Vector3(0,2,-.3),Vector3(20,5,.5))
	await attendre()
	var ds:=monde.get_world_3d().direct_space_state
	var oeil:=Vector3(0,1.8,1.2)
	var dehors:=Vector3.BACK
	var exclus:Array[RID]=[]
	var q:=Cadrage.calculer(ds,oeil,dehors,1.2,exclus,9.)
	controle(q.ok and absf(q.recul-8.15)<.001,"recul historique en place dégagée")
	controle(Cadrage.rayon(ds,q.position,q.cible,exclus).is_empty(),"vue libre place")
	var oppose:=mur(Vector3(0,2,4.0),Vector3(20,5,.5))
	await attendre()
	q=Cadrage.calculer(ds,oeil,dehors,1.2,exclus,9.)
	controle(q.ok and q.recul<2.1 and q.position.z<3.36,"mur opposé limite le recul avec marge")
	controle(Cadrage.sphere_libre(ds,q.position,exclus),"caméra hors collision")
	controle(Cadrage.rayon(ds,q.position,q.cible,exclus).is_empty(),"visée non occultée malgré ruelle")
	controle(q.fov>=60. and q.fov<=91.,"FOV admissible en ruelle")
	var obstacle:=mur(Vector3(0,3.8,.8),Vector3(20,1.,.25))
	await attendre()
	q=Cadrage.calculer(ds,oeil,dehors,1.2,exclus,9.)
	controle(q.ok and Cadrage.rayon(ds,q.position,q.cible,exclus).is_empty(),"avancée: visée adaptée")
	obstacle.queue_free()
	oppose.queue_free()
	await attendre()
	var bloque:=mur(oeil,Vector3(1.,1.,1.))
	await attendre()
	q=Cadrage.calculer(ds,oeil,dehors,1.2,exclus)
	controle(not q.ok,"un œil enfermé ne produit pas une preuve")
	exclus.append(bloque.get_rid())
	q=Cadrage.calculer(ds,oeil,dehors,1.2,exclus)
	controle(q.ok and absf(q.recul-8.15)<.001,"exclusion de la capsule observateur")
	print("Façades 001 : ",n," contrôles, ",erreurs," écarts")
	quit(1 if erreurs else 0)

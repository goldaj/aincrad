extends "res://plateau/ensembles.gd"
## Décors de seuil du 001. Les maillages des pièces couvertes restent hors de ce module.

const Salles:=preload("res://plateau/interieurs_001.gd")
var sites:Dictionary={}
var rive:ShaderMaterial
var saison:=.0
var derniere_vue:=Vector3.INF
var dernier_pied:=Vector3.INF

func initialiser(paysage:Node3D) -> void:
	name="Seuils001"
	monde=paysage
	dossier="res://art/seuils_001/"
	var catalogue:Dictionary=monde._json("interieurs_001")
	for cle:String in catalogue.lieux:
		var plan:Dictionary=catalogue.lieux[cle]
		if not plan.has("porche"): continue
		var point:=Vector3(plan.seuil[0],0.,plan.seuil[1])
		sites[cle]={"origine":point,"angle":atan2(plan.dehors[0],plan.dehors[1]),"rayon":float(plan.porche)}

func regler(options:Dictionary) -> void:
	horizon=options.horizon
	detail=Portees.detail(options)
	saison=options.soir
	if rive: rive.set_shader_parameter("soir",saison)
	derniere_vue=Vector3.INF

func _poser(cle:String,lieu:Dictionary) -> void:
	var pose:=Node3D.new()
	pose.name=cle
	var origine:Vector3=lieu.origine
	origine.y=monde.altitude(origine)
	pose.transform=Transform3D(Basis(Vector3.UP,lieu.angle),origine)
	add_child(pose)
	if cle=="palais":
		rive=ShaderMaterial.new()
		rive.shader=Salles.MATIERE
		rive.set_shader_parameter("bruit",monde.ambiance.bruit)
		rive.set_shader_parameter("porche",true)
		rive.set_shader_parameter("soir",saison)
		for s in [-1,1]:
			var veilleuse:=OmniLight3D.new()
			veilleuse.light_color=Color("74cbff")
			veilleuse.omni_range=7.6
			veilleuse.light_energy=2.51
			veilleuse.position=Vector3(s*5.61,2.77,1.392)
			veilleuse.distance_fade_enabled=true
			veilleuse.distance_fade_begin=34.
			veilleuse.distance_fade_length=19.
			pose.add_child(veilleuse)
	for nom:String in banques[cle]:
		var mesh:Mesh=banques[cle][nom]
		if nom.begins_with("Appuis"):
			var corps_fixe:=StaticBody3D.new()
			corps_fixe.collision_layer=2
			corps_fixe.collision_mask=0
			var forme:=CollisionShape3D.new()
			var volume:=mesh.create_trimesh_shape()
			volume.backface_collision=true
			forme.shape=volume
			corps_fixe.add_child(forme)
			pose.add_child(corps_fixe)
			corps[cle]=corps_fixe
		else:
			var decor:=MeshInstance3D.new()
			decor.name=nom
			decor.mesh=mesh
			decor.material_override=rive if cle=="palais" else monde.enduit
			decor.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			pose.add_child(decor)
	objets[cle]=pose
	entrees+=1
	banques.erase(cle)

func _retirer(cle:String) -> void:
	if corps.has(cle):
		corps[cle].collision_layer=0
		corps.erase(cle)
	if cle=="palais": rive=null
	var cadre:Node3D=objets[cle]
	cadre.hide()
	cadre.queue_free()
	objets.erase(cle)
	sorties+=1

func suivre(oeil:Vector3,pied:Vector3,force:=false) -> void:
	if not force and attentes.is_empty() and oeil.distance_squared_to(derniere_vue)<9. and pied.distance_squared_to(dernier_pied)<9.: return
	derniere_vue=oeil
	dernier_pied=pied
	for cle:String in sites:
		var site:Dictionary=sites[cle]
		var point:Vector3=site.origine
		var r:float=site.rayon
		var limite:=minf(horizon,maxf(247.+r,detail))
		var proche:=Vector2(point.x-pied.x,point.z-pied.z).length()<=r+35.
		var en_vue:=point.distance_to(oeil)<=limite+(42. if objets.has(cle) else .0)
		if proche or en_vue:
			if objets.has(cle): continue
			_charger(cle,force or proche)
			if banques.has(cle): _poser(cle,site)
		elif objets.has(cle):
			_retirer(cle)
		elif attentes.has(cle):
			_charger(cle,false)
			banques.erase(cle)

func suspendre() -> void:
	for cle:String in objets.keys(): _retirer(cle)
	terminer_lectures(attentes)
	banques.clear()
	derniere_vue=Vector3.INF
	dernier_pied=Vector3.INF

func bilan() -> Dictionary:
	return {"actifs":objets.size(),"appuis":corps.size(),"entrees":entrees,"sorties":sorties,"attentes":attentes.size(),"erreurs":erreurs}

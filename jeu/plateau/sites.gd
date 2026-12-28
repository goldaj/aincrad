extends "res://plateau/ensembles.gd"
## Les mêmes assises gardent la collision lors des passages d'une version à
## l'autre. Le marcheur garde la sienne même si l'œil survole un autre site.
const Matieres = preload("res://rendu/matieres.gd")
const RETRAIT := 116.
var liste: Array[Dictionary] = []
var strates := ShaderMaterial.new()

func _pierre() -> void:
	strates.shader=preload("res://plateau/dalhari.gdshader")
	strates.set_shader_parameter("bruit",monde.ambiance.bruit)
	for parametre in Matieres.PLANS.values():
		strates.set_shader_parameter(parametre,monde.terre.get_shader_parameter(parametre))

func regler(o: Dictionary) -> void:
	horizon=float(o.horizon)
	detail=Portees.etendre([59.,87.,139.,208.,274.][Portees.niveau(o)],o)
	strates.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(o)))
	strates.set_shader_parameter("limite",horizon)
	strates.set_shader_parameter("qualite",Portees.niveau(o))
	strates.set_shader_parameter("soleil",monde.ambiance.soleil.global_basis.z)
	strates.set_shader_parameter("soir",o.soir)
	strates.set_shader_parameter("vent",o.vent)
	regard=Vector2.INF

func _appui(d: Dictionary) -> void:
	_charger("silhouettes",true)
	if not banques.has("silhouettes") or not banques.silhouettes.has(d.id):
		_erreur(d.id)
		return
	var b:=Node3D.new()
	b.name="Assise_"+d.id
	b.position=d.position
	for couche: int in [2,4,1]:
		var cle:=str(d.id) if couche==2 else ("Pas_" if couche==4 else "Sol_")+str(d.id)
		if not banques.silhouettes.has(cle): continue
		var mesh: Mesh=banques.silhouettes[cle]
		var f:=mesh.create_trimesh_shape()
		f.backface_collision=true
		var forme:=CollisionShape3D.new()
		forme.shape=f
		var mur:=StaticBody3D.new()
		mur.collision_layer=couche
		mur.collision_mask=0
		mur.add_child(forme)
		b.add_child(mur)
	_completer_appui(d,b)
	add_child(b)
	corps[d.id]=b
	apports+=1

func _completer_appui(_d: Dictionary, _b: Node3D) -> void:
	pass

func _habiller(_d: Dictionary, _objet: MeshInstance3D) -> void:
	pass

func _distance_appui(_d: Dictionary, _pied: Vector3, distance: float) -> float:
	return distance

func suivre(oeil: Vector3, pied: Vector3, force:=false) -> void:
	var vue:=Vector2(oeil.x,oeil.z)
	var sol:=Vector2(pied.x,pied.z)
	if not force and attentes.is_empty() and regard.distance_squared_to(vue)<64. and marche.distance_squared_to(sol)<64.:
		return
	regard=vue
	marche=sol
	var demandes:={}
	for nom: String in attentes.keys():
		_charger(nom,false)
	for d in liste:
		var id:=str(d.id)
		var besoin:float=_distance_appui(d,pied,sol.distance_to(d.centre)-d.rayon)
		if besoin<227.:
			if not corps.has(id): _appui(d)
		elif besoin>292. and corps.has(id):
			for mur: StaticBody3D in corps[id].get_children(): mur.collision_layer=0
			corps[id].queue_free()
			corps.erase(id)
			restitutions+=1
		var distance:float=vue.distance_to(d.centre)-d.rayon
		if besoin<412. or distance<=horizon+RETRAIT:
			demandes.silhouettes=true
			_charger("silhouettes",force and distance<horizon)
		if distance>horizon+RETRAIT:
			if objets.has(id):
				objets[id].queue_free()
				objets.erase(id)
				sorties+=1
			continue
		var pres:=distance<detail+12.
		if distance<detail+RETRAIT:
			demandes[d.banque]=true
			_charger(d.banque,force and pres)
		if distance>horizon+12. and not objets.has(id): continue
		var cle:=str(d.banque) if pres and banques.has(d.banque) else "silhouettes"
		if not banques.has(cle) or not banques.has("silhouettes"): continue
		if not banques[cle].has(id):
			_erreur(id)
			return
		if not objets.has(id):
			var instance:=MeshInstance3D.new()
			instance.name=id
			instance.position=d.position
			instance.material_override=strates
			instance.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			add_child(instance)
			objets[id]=instance
			_habiller(d,instance)
			entrees+=1
		var obj:MeshInstance3D=objets[id]
		var maille:Mesh=banques[cle][id]
		if obj.mesh!=maille: obj.mesh=maille
		obj.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if pres else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for cle in banques.keys():
		if not demandes.has(cle): banques.erase(cle)

func bilan() -> Dictionary:
	return {"visibles":objets.size(),"appuis":corps.size(),"banques":banques.size(),
			"attentes":attentes.size(),"entrees":entrees,"sorties":sorties,"erreurs":erreurs,
			"apports":apports,"restitutions":restitutions}

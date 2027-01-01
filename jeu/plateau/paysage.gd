@abstract
extends "res://plateau/secteurs_mailles.gd"
## Les étages fournissent leurs poses, leurs ambiances et leurs usages locaux.
## Seuls les secteurs visibles et les appuis proches sont matérialisés.

var quartiers:=preload("res://plateau/vestiges.gd").new()
var parent:Node
var joueur:CharacterBody3D
var enduit:ShaderMaterial
var caps:ShaderMaterial
var feuillage:=ShaderMaterial.new()
var damier:=ShaderMaterial.new()
var chutes:=ShaderMaterial.new()
var halo:=ShaderMaterial.new()
var decor:Dictionary
var volumes:Dictionary={}

@abstract func preparer(d:Dictionary) -> bool
@abstract func construire(p:Node) -> void
@abstract func abrite(q:Vector3) -> bool
@abstract func lieu(q:Vector3) -> String
@abstract func proche(p:Vector3) -> int

func sol(q:Vector3) -> String:
	return "terre" if lieu(q).is_empty() else "pierre"

func _sous_voute(_q:Vector3) -> bool:
	return false

func _horizon(_cle:String,_pied:Vector3,limite:float) -> float:
	return limite

func _lointain(_cle:String) -> bool:
	return false

func _ouvrir(d:Dictionary,nom:String,signature:String,nombre:int,rayon:float,sol_local:Shader) -> bool:
	if d.get("format","")!="aincrad."+nom+"/1": return false
	if d.poses.size()!=nombre or d.stations.size()!=d.poses.size(): return false
	plan=d
	plan.sous_roche=plan.get("sous_roche",[]).map(func(id): return int(id))
	flux=FileAccess.open("res://monde/"+nom+".bin",FileAccess.READ)
	if not flux or flux.get_buffer(4).get_string_from_ascii()!=signature: return false
	if flux.get_32()!=int(plan.taille) or flux.get_32()!=int(plan.cote) or flux.get_32()!=int(rayon): return false
	terre.shader=sol_local
	eau.shader=preload("res://plateau/onde_karluin.gdshader")
	chutes.shader=preload("res://plateau/cascade_stachion.gdshader")
	damier.shader=preload("res://plateau/stachion_place.gdshader")
	halo.shader=preload("res://plateau/stachion_place_halo.gdshader")
	feuillage.shader=preload("res://plateau/ramure_karluin.gdshader")
	feuillage.set_shader_parameter("feuillage",preload("res://art/feuillage.png"))
	feuillage.set_shader_parameter("ramures",preload("res://art/ramures.png"))
	plafond.shader=preload("res://plateau/plafond.gdshader")
	return true

func _rive() -> void:
	pass

func _installer(p:Node,nom_etage:String,axe:Vector2,lisiere:=true) -> void:
	parent=p
	salle=p.salle
	couche=p.COUCHE
	joueur=p.joueur
	capture=DisplayServer.get_name()!="headless"
	if capture: _rive()
	enduit=p.monde.enduit.duplicate(false)
	enduit.set_shader_parameter("ancrage_sur_001",false)
	for mat:ShaderMaterial in [terre,enduit,plafond,chutes,eau]:
		mat.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	for nom:String in p.MAT.PLANS.values():
		for mat:ShaderMaterial in [terre,enduit]:
			mat.set_shader_parameter(nom,p.monde.terre.get_shader_parameter(nom))
	caps=enduit.duplicate(false)
	var grille:=PlaneMesh.new()
	grille.size=Vector2.ONE*(float(plan.rayon)*2.+406.)
	grille.subdivide_depth=255
	grille.subdivide_width=255
	var dalle:=_volume(salle,grille,plafond)
	dalle.position=Vector3.UP*113.
	dalle.extra_cull_margin=16.
	dalle.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	plafond.set_shader_parameter("centre_plateau",Vector2.ZERO)
	plafond.set_shader_parameter("rayon_plafond",float(plan.rayon)-40.)
	plafond.set_shader_parameter("axe_tour",axe)
	soleil=DirectionalLight3D.new()
	salle.add_child(soleil)
	climat=p.monde.ambiance.environnement.duplicate()
	joueur.camera.environment=climat
	joueur.mobile.environment=climat
	var fiches:Dictionary=p.monde._json("quartiers_"+nom_etage)
	decor=quartiers.installer(p,fiches,_matiere)
	if lisiere and not quartiers.annexer("res://monde/lisiere_"+nom_etage+".bin"):
		push_error(nom_etage+" · lisière illisible")
	for chantier:Dictionary in fiches.chantiers.values():
		for banque:String in chantier.get("appuis",[]): quartiers.appuis[banque]=true
	plan.lumieres=decor.lumieres

func regler(p:Node,opt:Dictionary) -> void:
	var source:DirectionalLight3D=p.monde.ambiance.soleil
	var azimut:=Vector3(-.562,.811,.463).normalized().lerp(Vector3(-.961,.129,.15).normalized(),float(opt.soir)).normalized()
	soleil.look_at(soleil.global_position-azimut)
	var ciel:Environment=p.monde.ambiance.environnement
	var original:Sky=ciel.sky
	if original and original.sky_material is ShaderMaterial:
		var ciel_local:Sky=original.duplicate()
		var lumieres:ShaderMaterial=original.sky_material.duplicate()
		lumieres.set_shader_parameter("soleil",soleil.global_basis.z)
		lumieres.set_shader_parameter("soir",opt.soir)
		ciel_local.sky_material=lumieres
		climat.sky=ciel_local
	soleil.light_color=source.light_color.lerp(Color("ffdfaf"),.233*(1.-opt.soir))
	soleil.light_energy=source.light_energy*lerpf(1.019,.894,opt.soir)
	soleil.shadow_enabled=source.shadow_enabled
	soleil.directional_shadow_max_distance=source.directional_shadow_max_distance
	soleil.shadow_bias=source.shadow_bias
	soleil.shadow_normal_bias=source.shadow_normal_bias
	portee=opt.horizon
	detail=Portees.etendre(86.+19.*Portees.niveau(opt),opt)
	for mat:ShaderMaterial in [terre,enduit,plafond,feuillage,damier,halo,chutes,eau,caps]:
		mat.set_shader_parameter("soir",opt.soir)
		mat.set_shader_parameter("soleil",soleil.global_basis.z)
		mat.set_shader_parameter("vent",opt.vent)
		mat.set_shader_parameter("qualite",Portees.niveau(opt))
		mat.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(opt)))
		mat.set_shader_parameter("limite",portee)
	caps.set_shader_parameter("limite",maxf(portee,1340.))
	quartiers.regler(opt)
	climat.ambient_light_color=ciel.ambient_light_color.lerp(Color("c1d9ff"),.225)
	climat.ambient_light_energy=ciel.ambient_light_energy*.98
	climat.fog_light_color=ciel.fog_light_color.lerp(Color("accde3").lerp(Color("b0929b"),opt.soir),.34)
	climat.fog_light_energy=ciel.fog_light_energy*.91
	vue=Vector3.INF

func _matiere(nom:String) -> ShaderMaterial:
	if nom.begins_with("Canop"): return feuillage
	if nom.begins_with("DamierStachion"): return damier
	if nom.begins_with("HaloStachion"): return halo
	if nom.begins_with("Source"): return chutes
	return enduit

func _quartiers(oeil:Vector3,pied:Vector3) -> void:
	var attente:=[]
	for cle:String in decor.lots:
		var b:Array=decor.lots[cle]
		var rect:=Rect2(b[0],b[1],b[2]-b[0],b[3]-b[1])
		var distance:=INF
		for point in [Vector2(oeil.x,oeil.z),Vector2(pied.x,pied.z)]:
			distance=minf(distance,point.distance_to(point.clamp(rect.position,rect.end)))
		var limite:=portee if capture else 45.
		limite=_horizon(cle,pied,limite)
		if distance>limite+28.:
			if volumes.has(cle):
				var objet:Node3D=volumes[cle]
				salle.remove_child(objet)
				objet.queue_free()
				volumes.erase(cle)
				parent.banques.erase(cle)
		elif not volumes.has(cle):
			parent._preparer(cle)
			attente.append(cle)
	for cle:String in attente:
		parent._charger(cle,true)
		if not parent.banques.has(cle): continue
		var bati:=Node3D.new()
		bati.name=cle
		salle.add_child(bati)
		volumes[cle]=bati
		var fixe:=StaticBody3D.new()
		fixe.collision_layer=couche
		fixe.collision_mask=0
		bati.add_child(fixe)
		for nom:String in parent.banques[cle]:
			var mesh:Mesh=parent.banques[cle][nom]
			if nom.begins_with("Appuis"):
				var forme:=CollisionShape3D.new()
				var f:=mesh.create_trimesh_shape()
				f.backface_collision=true
				forme.shape=f
				fixe.add_child(forme)
			elif capture:
				var visible:=_volume(bati,mesh,caps if _lointain(cle) else _matiere(nom))
				visible.name=nom
				if nom.begins_with("Halo") or nom.begins_with("Source") or nom.begins_with("BainLexio"):
					visible.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	if capture:
		for groupe:Node3D in volumes.values():
			for m in groupe.get_children():
				if m is GeometryInstance3D:
					var limite:=minf(portee,detail) if m.name.begins_with("Proche") else portee
					if _lointain(groupe.name):
						limite=maxf(limite,1250.)
					m.visibility_range_end=Portees.fin_visible(limite+m.get_aabb().size.length()*.5)

func suivre(oeil:Vector3,pied:Vector3,force:=false) -> void:
	plan.sous_voute=_sous_voute(oeil)
	if force or vue.distance_squared_to(oeil)>=100. or marche.distance_squared_to(pied)>=100.:
		_quartiers(oeil,pied)
		quartiers.suivre(oeil,pied)
		_secteurs(oeil,pied,force)

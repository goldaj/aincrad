extends "res://plateau/secteurs_mailles.gd"
## Premier secteur du sixième plateau. L'axe du passage est distinct
## de la limite du disque et des axes de la ville en damier.
const SEUIL=701
const PARVIS=707
const RAYON=4800.
const PIED_TOUR=Vector3(3342.09287,13.,2706.71029)
const AXE_TOUR=Vector3(.7939257,0.,.6080147)
const PORTE=Vector3(3150.,7.04,-3500.)
const SORTIE=Vector3(-.89442719,0.,.44721360)
const CARTE=preload("res://interface/carte_stachion.gd")
var passages_bas:=preload("res://plateau/galeries_stachion.gd").new()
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

static func destination(id:int) -> bool:
	return id>=SEUIL and id<SEUIL+CARTE.NOMBRE

static func position(d:Dictionary,id:int) -> Vector3:
	var t:Array=d.poses[id-SEUIL]
	return Vector3(t[0],t[1]+.065,t[2])

static func direction(d:Dictionary,id:int) -> float:
	var t:Array=d.poses[id-SEUIL]
	return atan2(t[0]-t[3],t[2]-t[4])

func proche(p:Vector3) -> int:
	var pied:=PIED_TOUR-p
	if absf(pied.y)<.46 and absf(pied.dot(AXE_TOUR.cross(Vector3.UP)))<1.6 and pied.dot(AXE_TOUR)>-.31 and pied.dot(AXE_TOUR)<2.55:
		return PARVIS
	var q:=p-PORTE
	var d:=q.dot(SORTIE)
	if absf(q.y)<.46 and absf(q.dot(SORTIE.cross(Vector3.UP)))<1.7 and d>.41 and d<2.1:
		return SEUIL
	return -1

func sous_goskai(q:Vector3) -> bool:
	return q.y<-.5 and Vector2(q.x-35.,q.z-3230.).length()<276.

func abrite(q:Vector3) -> bool:
	if sous_goskai(q) or passages_bas.voie(q)>=0: return true
	if dans_auberge(q): return true
	if absf(q.x-805.)<13.7 and absf(q.z+2880.)<9.3 and q.y<18.6: return true
	if absf(q.x-707.)<12.5 and absf(q.z+2760.)<3. and q.y>7.5: return true
	var a:=q-PORTE
	return absf(a.dot(SORTIE))<3.6 and absf(a.dot(SORTIE.cross(Vector3.UP)))<6.4 and a.y<5.4

static func dans_auberge(q:Vector3) -> bool:
	return absf(q.x-2420.)<11.95 and absf(q.z+2438.)<8.08 and q.y>=14.9 and q.y<22.6

func lieu(q:Vector3) -> String:
	if sous_goskai(q): return "Goskai"
	var galerie:=passages_bas.voie(q)
	if galerie>=0: return plan.titres[galerie]
	var galey:=Vector2(q.x+2570.,q.z+3680.)
	if absf(galey.x)<7. and absf(galey.y-180.)<=35.: return "Pont de Galey"
	if galey.length()<143.:
		if q.y<29.: return "Bains de Galey"
		if q.y>56.: return "Crête de Galey"
		return "Château de Galey"
	if Vector2(q.x+1880.,q.z+1570.).length()<215.: return "Collines aux cactus"
	if Vector2(q.x-3360.,q.z-2720.).length()<68.: return "Tour du désert"
	if Vector2(q.x+1460.,q.z+2670.).length()<113.: return "Aralo"
	if Vector2(q.x+3710.,q.z+2210.).length()<69.: return "Les strates sonores"
	if Vector2(q.x-3211.,q.z-1702.).length()<16.: return "Source du désert"
	if Vector2(q.x-3240.,q.z-1720.).length()<110.: return "Village du désert"
	if Vector2(q.x-3970.,q.z-440.).length()<148.: return "Arches de gypse"
	if Vector2(q.x-3100.,q.z-1210.).length()<320.: return "Désert oriental"
	if Vector2(q.x-2240.,q.z+2510.).length()<37.: return "Auberge blanche"
	if Vector2(q.x-2200.,q.z+2220.).length()<73.: return "Les paliers du sud"
	if Vector2(q.x+350.,q.z+320.).length()<53.: return "Grève blanche"
	if Vector2(q.x,q.z).length()<597. and q.y>-.5: return "Lac de Talpha"
	if Vector2(q.x+4180.,q.z-1170.).length()<113.: return "Passerelle des hérons"
	if q.x< -1980. and q.z> -1090. and q.z<2040.: return "Marais de l’ouest"
	if dans_auberge(q):
		if q.y>18.8 and q.x>2427.37 and q.z>-2434.3: return "Chambre 201"
		return "Auberge de l’Est"
	if Vector2(q.x-2200.,q.z+2675.).length()<57.: return "Résidence haute"
	if Vector2(q.x-560.,q.z+4440.).length()<56.: return "Pilier du nord"
	if Vector2(q.x-536.,q.z+4330.).length()<76.: return "Cascade de Suribus"
	if Vector2(q.x-3390.,q.z+1440.).length()<44.: return "Les abris de la lisière"
	if absf(q.x-805.)<14. and absf(q.z+2880.)<9.6: return "Auberge des balcons"
	if absf(q.x-707.)<13. and absf(q.z+2760.)<3.6: return "Pont habité"
	if Vector2(q.x-735.,q.z+2720.).length()<239.: return "Suribus"
	if q.distance_to(PORTE)<28.: return "Pavillon de la Pluie"
	if maxf(absf(q.x-2200.),absf(q.z+2420.))<339.: return "Stachion"
	return ""

func sol(q:Vector3) -> String:
	return "terre" if lieu(q).is_empty() else "pierre"

func preparer(d:Dictionary) -> bool:
	if d.get("format","")!="aincrad.stachion/1": return false
	if d.poses.size()!=CARTE.NOMBRE or d.stations.size()!=d.poses.size(): return false
	plan=d
	plan.sous_roche=plan.sous_roche.map(func(id): return int(id))
	passages_bas.indexer(plan.voutes)
	flux=FileAccess.open("res://monde/stachion.bin",FileAccess.READ)
	if not flux or flux.get_buffer(4).get_string_from_ascii()!="ST6N": return false
	if flux.get_32()!=int(plan.taille) or flux.get_32()!=int(plan.cote) or flux.get_32()!=int(RAYON): return false
	terre.shader=preload("res://plateau/sol_stachion.gdshader")
	eau.shader=preload("res://plateau/onde_karluin.gdshader")
	chutes.shader=preload("res://plateau/cascade_stachion.gdshader")
	damier.shader=preload("res://plateau/stachion_place.gdshader")
	halo.shader=preload("res://plateau/stachion_place_halo.gdshader")
	feuillage.shader=preload("res://plateau/ramure_karluin.gdshader")
	feuillage.set_shader_parameter("feuillage",preload("res://art/feuillage.png"))
	feuillage.set_shader_parameter("ramures",preload("res://art/ramures.png"))
	plafond.shader=preload("res://plateau/plafond.gdshader")
	return true

func construire(p:Node) -> void:
	parent=p
	salle=p.salle
	couche=p.COUCHE
	joueur=p.joueur
	capture=DisplayServer.get_name()!="headless"
	if capture:
		var carte_rive:=FileAccess.get_file_as_bytes("res://monde/talpha.bin")
		if carte_rive.size()==512*512:
			var image:=Image.create_from_data(512,512,false,Image.FORMAT_R8,carte_rive)
			image.generate_mipmaps()
			eau.set_shader_parameter("rive",ImageTexture.create_from_image(image))
			eau.set_shader_parameter("bassin",Vector3(0.,0.,1536.))
		else: push_error("Rives de Talpha illisibles")
	enduit=p.monde.enduit.duplicate(false)
	for mat:ShaderMaterial in [terre,enduit,plafond,chutes,eau]:
		mat.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	for nom:String in p.MAT.PLANS.values():
		for mat:ShaderMaterial in [terre,enduit]:
			mat.set_shader_parameter(nom,p.monde.terre.get_shader_parameter(nom))
	caps=enduit.duplicate(false)
	var grille:=PlaneMesh.new()
	grille.size=Vector2.ONE*10006.
	grille.subdivide_depth=255
	grille.subdivide_width=255
	var dalle:=_volume(salle,grille,plafond)
	dalle.position=Vector3.UP*113.
	dalle.extra_cull_margin=16.
	dalle.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	plafond.set_shader_parameter("centre_plateau",Vector2.ZERO)
	plafond.set_shader_parameter("rayon_plafond",4760.)
	plafond.set_shader_parameter("axe_tour",Vector2(3360.,2720.))
	soleil=DirectionalLight3D.new()
	salle.add_child(soleil)
	climat=p.monde.ambiance.environnement.duplicate()
	joueur.camera.environment=climat
	joueur.mobile.environment=climat
	var fiches:Dictionary=p.monde._json("quartiers_stachion")
	decor=quartiers.installer(p,fiches,_matiere)
	if not quartiers.annexer("res://monde/lisiere_stachion.bin"):
		push_error("006 · lisière illisible")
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
		var ciel_006:Sky=original.duplicate()
		var lumieres:ShaderMaterial=original.sky_material.duplicate()
		lumieres.set_shader_parameter("soleil",soleil.global_basis.z)
		lumieres.set_shader_parameter("soir",opt.soir)
		ciel_006.sky_material=lumieres
		climat.sky=ciel_006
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
	if nom.begins_with("SourceStachion"): return chutes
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
		if capture and cle.begins_with("talpha_cap_"):
			limite=maxf(limite,1250.)
		if cle.begins_with("galey_") and Vector2(pied.x+2570.,pied.z+3680.).length()<250.:
			limite=maxf(limite,390.)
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
				var visible:=_volume(bati,mesh,caps if cle.begins_with("talpha_cap_") else _matiere(nom))
				visible.name=nom
				if nom.begins_with("HaloStachion") or nom.begins_with("SourceStachion"):
					visible.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	if capture:
		for groupe:Node3D in volumes.values():
			for m in groupe.get_children():
				if m is GeometryInstance3D:
					var limite:=minf(portee,detail) if m.name.begins_with("Proche") else portee
					if groupe.name.begins_with("talpha_cap_"):
						limite=maxf(limite,1250.)
					m.visibility_range_end=Portees.fin_visible(limite+m.get_aabb().size.length()*.5)

func suivre(oeil:Vector3,pied:Vector3,force:=false) -> void:
	plan.sous_voute=sous_goskai(oeil) or passages_bas.voie(oeil)>=0
	if force or vue.distance_squared_to(oeil)>=100. or marche.distance_squared_to(pied)>=100.:
		_quartiers(oeil,pied)
		quartiers.suivre(oeil,pied)
		_secteurs(oeil,pied,force)

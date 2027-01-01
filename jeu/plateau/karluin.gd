extends "res://plateau/secteurs_hauts.gd"
## Les galeries du 005 occupent le même repère que le sol de la ville.
## Le chemin de ronde et la porte haute n'écrasent pas le dédale inférieur.
const SEUIL=601
const Treuil=preload("res://plateau/treuil_005.gd")
var transport:Treuil
const PARVIS=618
const HAUT=620
const RAYON=4840.
const PORTE=Vector3(-183.4776,58.,4513.3085)
const NORD_EST=Vector3(.7245,0.,-.68927)
const TOUR=Vector3(3150.,17.,-3500.)
static var DERNIER:int=SEUIL+preload("res://interface/carte_karluin.gd").nombre()-1
var quartiers:=preload("res://plateau/vestiges.gd").new()
var dessous:=preload("res://plateau/vestiges.gd").new()
var parent:Node
var joueur:CharacterBody3D
var enduit:ShaderMaterial
var quartz:=ShaderMaterial.new()
var stratus:=ShaderMaterial.new()
var vapeur:=ShaderMaterial.new()
var granit:=ShaderMaterial.new()
var nuages:MeshInstance3D
var feuillage:=ShaderMaterial.new()
var decor:Dictionary
var volumes:Dictionary={}
var soleil_normal:=1.
var ambiante:=1.
var abri:=0.
var ombres_locales:=false
var sources_feu:Dictionary={}
var conduits:Dictionary={}
var enterres:Dictionary={}
var reflet:Color

static func destination(id:int) -> bool:
	return id>=SEUIL and id<=DERNIER

static func position(d:Dictionary,id:int) -> Vector3:
	var t:Array=d.poses[id-SEUIL]
	return Vector3(t[0],t[1]+.065,t[2])

static func direction(d:Dictionary,id:int) -> float:
	var t:Array=d.poses[id-SEUIL]
	return atan2(t[0]-t[3],t[2]-t[4])

func proche(p:Vector3) -> int:
	var q:=p-PORTE
	if absf(q.y)<.49 and absf(q.dot(NORD_EST.cross(Vector3.UP)))<2.29 and q.dot(NORD_EST)>.0 and q.dot(NORD_EST)<3.63:
		return SEUIL
	if p.distance_to(position(plan,PARVIS))<2.77: return PARVIS
	if p.distance_to(position(plan,HAUT))<2.49: return HAUT
	return -1

func passage_bas(q:Vector3) -> Vector3:
	# C104 et C105 portent sur deux rétrécissements successifs sous le
	# logis. On se tourne avant le premier, on abaisse la tête avant l'autre.
	if q.y<4.6 or q.y>7.29 or absf(q.x-285.)>1.92 or q.z<3171. or q.z>3186.:
		return Vector3.ZERO
	var profil:=smoothstep(-1.32,-.34,minf(3184.-q.z,q.z-3180.))
	var genoux:=smoothstep(-1.56,-.39,minf(3177.-q.z,q.z-3173.))
	if maxf(profil,genoux)<=.0: return Vector3.ZERO
	return Vector3(lerpf(lerpf(.31,.116,profil),.22,genoux),
		lerpf(1.79,.499,genoux),lerpf(1.67,.433,genoux))

func _indexer_galerie(axe:Array,largeur:float) -> void:
	for i in range(1,axe.size()):
		var a:=Vector2(axe[i-1][0],axe[i-1][1])
		var b:=Vector2(axe[i][0],axe[i][1])
		var cadre:=Rect2(a,b-a).abs().grow(largeur)
		var bas:=Vector2i((cadre.position/32.).floor())
		var haut:=Vector2i((cadre.end/32.).floor())
		for x in range(bas.x,haut.x+1):
			for z in range(bas.y,haut.y+1):
				var cle:=Vector2i(x,z)
				if not conduits.has(cle): conduits[cle]=[]
				conduits[cle].append([a,b,largeur*largeur])

func profondeur_locale(q:Vector3) -> float:
	# Cotes locales des couvercles. Les abords du bourg et le fond de
	# la cuvette restent au soleil, même à la cote des premières marches.
	if absf(q.x+240.)<13. and absf(q.z-340.)<15.:
		return 1.-smoothstep(20.,31.8,q.y)
	if q.x>=279. and q.x<=291. and q.z>=3151. and q.z<=3205.:
		return 1.-smoothstep(25.1,32.4,q.y)
	if q.x>1232. and q.x<1293. and q.z>3483. and q.z<3561.:
		return 1.-smoothstep(41.,49.,q.y)
	if absf(q.x+1630.)<33. and q.z> -3881. and q.z< -3826.:
		return 1.-smoothstep(22.1,31.2,q.y)
	if q.y>=17.8: return .0
	if q.y<9. and maxf(absf(q.x),absf(q.z))<160.:
		return (1.-smoothstep(2.1,8.8,q.y))*lerpf(.72,1.,smoothstep(16.,28.,q.length()))
	var p:=Vector2(q.x,q.z)
	for voie:Array in conduits.get(Vector2i((p/32.).floor()),[]):
		if p.distance_squared_to(Geometry2D.get_closest_point_to_segment(p,voie[0],voie[1]))<voie[2]:
			return 1.-smoothstep(10.,17.8,q.y)
	return .0

func abrite(q:Vector3) -> bool:
	if profondeur_locale(q)>.24: return true
	if absf(q.x-145.)<8. and q.z>-89.436 and q.z< -74.439 and q.y<25.406: return true
	if absf(q.x-285.)<10. and absf(q.z-3160.)<8.5 and q.y<37.4: return true
	if absf(q.z-3800.)<11.34:
		if q.x>406. and q.x<417. and q.y<26.54: return true
		if q.x>360.25 and q.x<372.25 and q.y<36.16: return true
		if absf(q.z-3800.)<8.74:
			if q.x>321.15 and q.x<346.99 and q.y<48.47: return true
			if q.x>303.5 and q.x<=321.15 and q.y<38.72: return true
	return false

func lieu(q:Vector3) -> String:
	if q.distance_to(PORTE)<6.: return "Porte de la forteresse"
	var pli:=passage_bas(q)
	if pli!=Vector3.ZERO: return "Sous la dalle" if pli.y<1.78 else "Passage de profil"
	var nom:=""
	var distance:=83.
	for i in plan.stations.size():
		var d:=q.distance_to(position(plan,SEUIL+i))
		if d<distance and absf(q.y-plan.poses[i][1])<10.:
			distance=d
			nom=plan.stations[i][0]
	if not nom.is_empty(): return nom
	if maxf(absf(q.x-640.),absf(q.z-3730.))<377.: return "Karluin"
	if Vector2(q.x,q.z).length()<285.: return "Mananarena"
	if Vector2(q.x+700.,q.z+2650.).length()<172.: return "Shiyaya"
	if Vector2(q.x-3201.28,q.z+3590.22).length()<541.: return "Le grand dédale"
	return "Sous les ruines" if abrite(q) else ""

func sol(q:Vector3) -> String:
	if q.y>43.59 and q.x>321.15 and q.x<346.99 and absf(q.z-3800.)<8.74: return "bois"
	if Vector2(q.x+700.,q.z+2650.).length()<682.: return "terre"
	if Vector2(q.x,q.z).length()<255.: return "bois" if q.length()<15. else "terre"
	return "pierre"

func preparer(d:Dictionary) -> bool:
	if d.get("format","")!="aincrad.karluin/1": return false
	if d.poses.size()!=DERNIER-SEUIL+1 or d.stations.size()!=d.poses.size():
		push_error("005 · carte %d, lieux %d, positions %d"%[DERNIER-SEUIL+1,d.stations.size(),d.poses.size()])
		return false
	plan=d
	plan.sous_roche=plan.sous_roche.map(func(id): return int(id))
	_indexer_galerie(plan.voies[2].slice(0,plan.galerie_005.size()),12.5)
	for salle_laterale:Array in plan.caveaux.values(): _indexer_galerie(salle_laterale.slice(0,4),9.)
	flux=FileAccess.open("res://monde/karluin.bin",FileAccess.READ)
	if not flux or flux.get_buffer(4).get_string_from_ascii()!="KR5N": return false
	if flux.get_32()!=int(plan.taille) or flux.get_32()!=int(plan.cote) or flux.get_32()!=int(RAYON): return false
	terre.shader=preload("res://plateau/dalles_karluin.gdshader")
	eau.shader=preload("res://plateau/onde_karluin.gdshader")
	eau.set_shader_parameter("couches_eau",true)
	vapeur.shader=preload("res://plateau/vapeur_karluin.gdshader")
	vapeur.render_priority=3
	granit.shader=preload("res://plateau/granit_karluin.gdshader")
	quartz.shader=preload("res://plateau/quartz_karluin.gdshader")
	stratus.shader=preload("res://plateau/stratus_karluin.gdshader")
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
	enduit=p.monde.enduit.duplicate(false)
	for mat:ShaderMaterial in [terre,enduit,plafond,eau,quartz,stratus,vapeur,granit]:
		mat.set_shader_parameter("bruit",p.monde.ambiance.bruit)
	if capture:
		var voile:=QuadMesh.new()
		voile.size=Vector2(2.,2.)
		stratus.set_shader_parameter("rayon",RAYON)
		nuages=_volume(salle,voile,stratus)
		nuages.position=Vector3(316.,40.,3800.)
		nuages.extra_cull_margin=412.
		nuages.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		stratus.render_priority=14
	for nom:String in p.MAT.PLANS.values():
		for mat:ShaderMaterial in [terre,enduit]:
			mat.set_shader_parameter(nom,p.monde.terre.get_shader_parameter(nom))
	var grille:=PlaneMesh.new()
	grille.size=Vector2.ONE*10006.
	grille.subdivide_depth=255
	grille.subdivide_width=255
	var dalle:=_volume(salle,grille,plafond)
	dalle.position=Vector3.UP*108.44
	dalle.extra_cull_margin=16.
	dalle.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	plafond.set_shader_parameter("centre_plateau",Vector2.ZERO)
	plafond.set_shader_parameter("rayon_plafond",4800.)
	plafond.set_shader_parameter("axe_tour",Vector2(TOUR.x,TOUR.z))
	soleil=DirectionalLight3D.new()
	salle.add_child(soleil)
	climat=p.monde.ambiance.environnement.duplicate()
	joueur.camera.environment=climat
	joueur.mobile.environment=climat
	var fiches:Dictionary=p.monde._json("quartiers_karluin")
	var voutes:={"chantiers":{}}
	for cle:String in fiches.chantiers.keys():
		var lot:Dictionary=fiches.chantiers[cle]
		if not lot.get("instances_souterraines",false): continue
		voutes.chantiers[cle]=lot
		fiches.chantiers.erase(cle)
		for banque:String in lot.get("appuis",[]): dessous.appuis[banque]=true
	decor=quartiers.installer(p,fiches,_matiere)
	var bas:Dictionary=dessous.installer(p,voutes,_matiere)
	decor.lumieres.append_array(bas.lumieres)
	decor.lots.merge(bas.lots)
	decor.sources.append_array(bas.sources)
	for chantier:Dictionary in fiches.chantiers.values():
		for banque:String in chantier.get("appuis",[]): quartiers.appuis[banque]=true
		for cle:String in chantier.get("enterrés",[]): enterres[cle]=true
	plan.lumieres=decor.lumieres
	for i in plan.lumieres.size():
		var t:Array=plan.lumieres[i]
		if t[6]>1.:
			sources_feu[i]=Vector3(t[0],t[1],t[2])
	for a:Array in decor.sources:
		var son:=AudioStreamPlayer3D.new()
		son.stream=p.jeu.son.fontaine.stream
		son.position=Vector3(a[0],a[1],a[2])
		son.unit_size=a[3]
		son.volume_db=a[4]
		son.max_distance=son.unit_size*7.
		salle.add_child(son)
		if not p.jeu.test: son.play()

func regler(p:Node,opt:Dictionary) -> void:
	var source:DirectionalLight3D=p.monde.ambiance.soleil
	var azimut:=Vector3(-.562,.811,.463).normalized().lerp(Vector3(-.961,.129,.15).normalized(),float(opt.soir)).normalized()
	soleil.look_at(soleil.global_position-azimut)
	var ciel:Environment=p.monde.ambiance.environnement
	var original:Sky=ciel.sky
	if original and original.sky_material is ShaderMaterial:
		var ciel_005:Sky=original.duplicate()
		var lumieres:ShaderMaterial=original.sky_material.duplicate()
		lumieres.set_shader_parameter("soleil",soleil.global_basis.z)
		lumieres.set_shader_parameter("soir",opt.soir)
		stratus.set_shader_parameter("bancs",lumieres.get_shader_parameter("bancs"))
		stratus.set_shader_parameter("soleil",soleil.global_basis.z)
		stratus.set_shader_parameter("soir",opt.soir)
		stratus.set_shader_parameter("pas",[12,16,24,36,52][Portees.niveau(opt)])
		ciel_005.sky_material=lumieres
		climat.sky=ciel_005
	soleil.light_color=source.light_color.lerp(Color("ffdfaf"),.233*(1.-opt.soir))
	soleil_normal=source.light_energy*lerpf(1.019,.894,opt.soir)
	soleil.shadow_enabled=source.shadow_enabled
	soleil.directional_shadow_max_distance=source.directional_shadow_max_distance
	soleil.shadow_bias=source.shadow_bias
	soleil.shadow_normal_bias=source.shadow_normal_bias
	ombres_locales=source.shadow_enabled and opt.ombres>=2
	portee=opt.horizon
	detail=Portees.etendre(86.+19.*Portees.niveau(opt),opt)
	for mat:ShaderMaterial in [terre,enduit,plafond,eau,feuillage]:
		mat.set_shader_parameter("soir",opt.soir)
		mat.set_shader_parameter("soleil",soleil.global_basis.z)
		mat.set_shader_parameter("vent",opt.vent)
		mat.set_shader_parameter("qualite",Portees.niveau(opt))
		mat.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(opt)))
		mat.set_shader_parameter("limite",portee)
	vapeur.set_shader_parameter("soir",opt.soir)
	quartiers.regler(opt)
	dessous.regler(opt)
	dessous.portee=minf(portee,116.)
	climat.ambient_light_color=ciel.ambient_light_color.lerp(Color("a3b8ed"),.321)
	reflet=climat.ambient_light_color
	ambiante=ciel.ambient_light_energy*.929
	climat.fog_light_energy=ciel.fog_light_energy*.841
	climat.adjustment_enabled=true
	climat.adjustment_saturation=1.114
	climat.adjustment_contrast=1.042
	climat.adjustment_brightness=1.012
	brume=ciel.fog_light_color.lerp(Color("a6b6cb").lerp(Color("8881a7"),opt.soir),.431)
	profondeur=ciel.fog_depth_end
	courbe=ciel.fog_depth_curve
	heure=opt.soir
	vue=Vector3.INF
	_lumiere(joueur.position)

func _lumiere(q:Vector3) -> void:
	if nuages:
		var rive:=q.y> -2. and q.y<188. and Vector2(q.x,q.z).length()>RAYON-490.
		nuages.visible=rive or (q.y>21. and q.y<139. and q.x>192. and q.x<502. and absf(q.z-3800.)<166.)
		if nuages.visible: nuages.position=q
	var mine:=1.-smoothstep(230.,491.,Vector2(q.x,q.z).length())
	abri=profondeur_locale(q)
	plan.sous_voute=profondeur_locale(joueur.position)>.24
	# Hors de la grande rue, la place reçoit très peu de lumière en fin
	# de journée (L003). L'ombre s'atténue au-dessus du couronnement.
	var angle:=maxf(absf(q.x-360.),absf(q.z-3540.))
	var ombre:float=heure*(1.-smoothstep(19.,39.,angle))*(1.-smoothstep(3.,16.,absf(q.y-20.)))
	soleil.light_energy=soleil_normal*(1.-abri)*(1.-ombre*.866)
	climat.ambient_light_energy=lerpf(ambiante*(1.-ombre*.524),.31,abri)
	climat.ambient_light_color=reflet.lerp(Color("727acd"),ombre).lerp(Color("688aac"),abri)
	climat.fog_depth_end=lerpf(lerpf(profondeur,minf(profondeur,142.),ombre),61.,abri)
	climat.fog_light_color=brume.lerp(Color("d8b381"),mine*.41).lerp(Color("292c5b"),ombre).lerp(Color("172540"),abri)
	climat.fog_depth_curve=lerpf(courbe,.87,abri)
	if capture and not sources_feu.is_empty():
		var temps:=Time.get_ticks_msec()*.001
		for i:int in parent.lumieres:
			if not sources_feu.has(i): continue
			var feu:OmniLight3D=parent.lumieres[i]
			var origine:Vector3=sources_feu[i]
			var actif:=ombres_locales and q.distance_squared_to(origine)<196.
			if feu.shadow_enabled!=actif: feu.shadow_enabled=actif
			feu.position=origine+Vector3(sin(4.76*temps+i)*.086,sin(7.21*temps+3.*i)*.129,cos(5.17*temps+i)*.11)

func _lire(cle:int) -> Dictionary:
	var fiche:Array=plan.secteurs.get(str(cle),[])
	if fiche.is_empty(): return {}
	flux.seek(int(fiche[0]))
	var bloc:=flux.get_buffer(int(fiche[1])).decompress(int(fiche[2]),FileAccess.COMPRESSION_DEFLATE)
	var n:=int(fiche[3])
	var fin:=20*n+int(fiche[4])*4
	if bloc.size()!=int(fiche[2]) or bloc.size()!=fin+12*n:
		push_error("Secteur de Karluin illisible · "+str(cle))
		return {}
	var objet:=Node3D.new()
	objet.name="Dalles_%d"%cle
	salle.add_child(objet)
	var a:=[]
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=bloc.slice(0,12*n).to_vector3_array()
	a[Mesh.ARRAY_TEX_UV]=bloc.slice(12*n,20*n).to_vector2_array()
	a[Mesh.ARRAY_INDEX]=bloc.slice(20*n,fin).to_int32_array()
	if capture: a[Mesh.ARRAY_NORMAL]=bloc.slice(fin).to_vector3_array()
	var sol:=ArrayMesh.new()
	sol.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	if capture: _volume(objet,sol,terre)
	var d:={"noeud":objet,"corps":null,"sol":sol,"troncs":{}}
	actifs[cle]=d
	lectures+=1
	return d

func _contacts(d:Dictionary,_a:Vector3,_b:Vector3) -> void:
	if d.corps: return
	var corps:=StaticBody3D.new()
	corps.collision_layer=couche
	corps.collision_mask=0
	var relief:=CollisionShape3D.new()
	relief.shape=d.sol.create_trimesh_shape()
	corps.add_child(relief)
	d.noeud.add_child(corps)
	d.corps=corps
	nb_appuis+=1

func _bois(_d:Dictionary,_finesse:int) -> void:
	# La répartition des arbres du bois mort suit les mêmes cellules que
	# les linteaux voisins. Aucune seconde collision dans le sol.
	pass

func _matiere(nom:String) -> ShaderMaterial:
	if nom.begins_with("Canop"): return feuillage
	if nom.begins_with("Nappe"): return eau
	if nom.begins_with("Vapeur"): return vapeur
	if nom.begins_with("Granit"): return granit
	if nom.begins_with("Mineral"): return quartz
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
		# La brume des galeries devient opaque à 61 m. Pas de convoyage
		# des salles enfouies derrière plusieurs parois sous la ville.
		if enterres.has(cle): limite=minf(limite,145.)
		if distance>limite+28.:
			if volumes.has(cle):
				var objet:Node3D=volumes[cle]
				salle.remove_child(objet)
				objet.queue_free()
				volumes.erase(cle)
				parent.banques.erase(cle)
				if cle=="telepherique":
					transport=null
					parent.banques.erase("suspentes")
		elif not volumes.has(cle):
			parent._preparer(cle)
			if cle=="telepherique" and capture: parent._preparer("suspentes")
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
				var visible:=_volume(bati,mesh,_matiere(nom))
				visible.name=nom
				if nom.begins_with("Nappe") or nom.begins_with("Vapeur"):
					visible.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if cle=="telepherique" and capture:
			parent._charger("suspentes",true)
			if not parent.banques.has("suspentes"): continue
			transport=Treuil.new()
			bati.add_child(transport)
			transport.installer(plan.cable_005,parent.banques.suspentes,enduit)
	if capture:
		for groupe:Node3D in volumes.values():
			for m in groupe.get_children():
				if m is GeometryInstance3D:
					var limite:=minf(portee,detail) if m.name.begins_with("Proche") else portee
					m.visibility_range_end=Portees.fin_visible(limite+m.get_aabb().size.length()*.5)

func suivre(oeil:Vector3,pied:Vector3,force:=false) -> void:
	_lumiere(oeil)
	if force or vue.distance_squared_to(oeil)>=100. or marche.distance_squared_to(pied)>=100.:
		_quartiers(oeil,pied)
		quartiers.suivre(oeil,pied)
		dessous.suivre(oeil,pied)
		_secteurs(oeil,pied,force)

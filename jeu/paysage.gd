extends Node3D
## Le même terrain sert aux deux yeux, à la marche, à la carte et à la caméra.

const Panorama = preload("res://rendu/panorama.gd")
const Foyer = preload("res://rendu/foyer.gd")
var foyer: Foyer
var hameau := preload("res://rendu/hameau.gd").new()
var logis := preload("res://rendu/logis.gd").new()
var frondaison := preload("res://rendu/frondaison.gd").new()
var atelier := preload("res://rendu/atelier.gd").new()
const HAMEAU = [preload("res://art/hameau.glb"),preload("res://art/accessoires.glb"),
	preload("res://art/modeles.glb"),preload("res://art/herbier.glb"),preload("res://art/horizons.glb")]
const Matieres = preload("res://rendu/matieres.gd")
const Terroir = preload("res://rendu/terroir.gd")
var terroir:=Terroir.new()
const Prairie = preload("res://rendu/prairie.gd")
const Herbier = preload("res://rendu/herbier.gd")
var couvert:=preload("res://rendu/couvert.gd").new()
var plateau := preload("res://plateau/plateau.gd").new()
var donnees: Dictionary
var ambiance := Panorama.new()
var enduit := ShaderMaterial.new()
var feuilles := ShaderMaterial.new()
var terre := ShaderMaterial.new()
var herbier := Herbier.new()
var relief: Array[MeshInstance3D] = []
var modeles := {}
var statistiques := {}
var niveaux := PackedFloat32Array()
var prairie := Prairie.new()
var masque_gpu: Texture2D
var ornieres: Texture2D
var masque: Image
var grille: int
var pas: int
var demi: int
var largeur: float
var taille: int
var rayon: float
var debut_ms: int

func _json(nom: String) -> Variant:
	return JSON.parse_string(FileAccess.get_file_as_string("res://monde/"+nom+".json"))

func construire() -> void:
	debut_ms = Time.get_ticks_msec()
	hameau.monde=self
	donnees = _json("quartier")
	logis.installer(self,donnees.batis,_json("logis"))
	pas = donnees.pas
	demi = donnees.demi
	grille = int(demi*2.0/pas)+1
	largeur = donnees.etendue
	taille = donnees.masque
	rayon = plateau.RAYON
	niveaux = FileAccess.get_file_as_bytes("res://monde/relief.bin").to_float32_array()
	assert(niveaux.size()==grille*grille)
	terroir.charger(donnees.terroir)
	add_child(ambiance)
	ambiance.construire(donnees,_json("lanternes"))
	statistiques["lanternes"] = ambiance.lanternes.size()
	_matieres()
	_marque("matieres")
	_charger_village()
	if RenderingServer.get_current_rendering_method()=="forward_plus" and DisplayServer.get_name()!="headless":
		get_viewport().use_occlusion_culling=true
		_masquer()
	add_child(atelier)
	atelier.disposer(modeles,_json("pieces"))
	for m in [atelier.massif,atelier.suspensions]: m.set_shader_parameter("bruit",ambiance.bruit)
	statistiques["pieces"]=atelier.compte
	ambiance.hauteurs(modeles,_json("hauts"))
	add_child(frondaison)
	frondaison.assembler(modeles,atelier,ambiance)
	herbier.importer(modeles,ambiance.bruit,terre)
	statistiques["herbier"]=herbier.noms.size()
	add_child(prairie)
	prairie.initialiser(masque_gpu,niveaux,grille,pas,largeur,modeles,donnees.parcelles,ornieres,terroir)
	enduit.set_shader_parameter("terroir",terroir.texture)
	enduit.set_shader_parameter("intervalle",terroir.pas)
	enduit.set_shader_parameter("hauteurs",prairie.hauteurs)
	enduit.set_shader_parameter("pas",pas)
	_marque("batis")
	_sol()
	_marque("relief")
	_collisions()
	_marque("obstacles")
	add_child(couvert)
	if not couvert.ouvrir(self,donnees.couvert): return
	_marque("index")
	# Limiter la voxelisation au relief et au bâti. Les petites pièces, l'eau et
	# les végétaux animés gardent leurs propres ombres et leur éclairage direct.
	for objet in find_children("*","GeometryInstance3D",true,false):
		if objet is MultiMeshInstance3D or objet.name.begins_with("Fleurs_") or ambiance.is_ancestor_of(objet):
			objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED

func _marque(id: String) -> void:
	var maintenant := Time.get_ticks_msec()
	statistiques[id+"_ms"] = maintenant-debut_ms
	debut_ms = maintenant

func _matieres() -> void:
	var brut := FileAccess.get_file_as_bytes("res://monde/sol.bin")
	var tampon := brut.decompress(taille*taille*4, FileAccess.COMPRESSION_DEFLATE)
	assert(tampon.size()==taille*taille*4)
	masque = Image.create_from_data(taille,taille,false,Image.FORMAT_RGBA8,tampon)
	masque.generate_mipmaps()
	enduit.shader = preload("res://rendu/enduit.gdshader")
	enduit.set_shader_parameter("bruit",ambiance.bruit)
	enduit.set_shader_parameter("vitrines",preload("res://art/vitrines.png"))
	enduit.set_shader_parameter("devantures",preload("res://art/devantures.png"))
	_feuillage(false)
	terre.shader = preload("res://rendu/sol.gdshader")
	statistiques["matieres_octets"] = Matieres.monter([terre,enduit,ambiance.lointain])
	terre.set_shader_parameter("bruit",ambiance.bruit)
	masque_gpu=ImageTexture.create_from_image(masque)
	terre.set_shader_parameter("masque",masque_gpu)
	var marques:=FileAccess.get_file_as_bytes("res://monde/passage.bin")
	var traces:=Image.create_from_data(taille,taille,false,Image.FORMAT_RG8,marques.decompress(taille*taille*2,FileAccess.COMPRESSION_DEFLATE))
	traces.generate_mipmaps()
	ornieres=ImageTexture.create_from_image(traces)
	terre.set_shader_parameter("passage",ornieres)
	terre.set_shader_parameter("etendue",largeur)

# Des boîtes plus petites que les murs laissent les avant-toits, les seuils
# et les ouvertures visibles. Les deux vues OpenXR évitent ce calcul CPU.
func _masquer() -> void:
	for batiment in donnees.batis:
		var plan:Array=batiment.plan
		var taille:=Vector3(float(plan[2])-1.354,float(batiment.egout)-.241,
			float(plan[3])-2.*float(batiment.get("retrait",.68))-.114)
		var volume:=BoxOccluder3D.new()
		volume.size=taille
		var bloc:=OccluderInstance3D.new()
		bloc.occluder=volume
		bloc.name="Masque_"+str(batiment.id)
		bloc.position=Vector3(plan[0],float(batiment.sol)+taille.y*.5+.09,plan[1])
		bloc.rotation.y=-float(plan[4])
		get_node("Village").add_child(bloc)

func _charger_village() -> void:
	portee_modeles=-1.
	var village := Node3D.new()
	village.name = "Village"
	for scene in HAMEAU:
		village.add_child(scene.instantiate())
	var batiments := 0
	for element in village.find_children("*","MeshInstance3D",true,false):
		var nom := str(element.name)
		var prototype := nom.begins_with("Modele_")
		if prototype and modeles.has(nom.trim_prefix("Modele_")):
			element.free()
			continue
		# Les variantes MultiMesh ont besoin du matériau sur le maillage. Les
		# façades conservent les surfaces importées, partagées entre instances.
		var m: Mesh = element.mesh.duplicate() if prototype else element.mesh
		for i in m.get_surface_count():
			var original: Material = m.surface_get_material(i)
			var mat := feuilles if original and original.resource_name == "Dentelles" else enduit
			if prototype:
				m.surface_set_material(i,mat)
			else:
				element.set_surface_override_material(i,mat)
		if prototype:
			modeles[nom.trim_prefix("Modele_")] = m
			element.free()
		else:
			if nom.begins_with("Maison_"):
				batiments += 1
			if nom.begins_with("Fleurs_"):
				element.visibility_range_end = 107.0
				element.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
				element.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			if nom.begins_with("Patine_"):
				element.visibility_range_end = 69.0
				element.visibility_range_end_margin = 8.0
			if nom=="Atre":
				foyer=Foyer.new()
				element.add_child(foyer)
				foyer.installer(ambiance.bruit)
			if nom.begins_with("Porche_"):
				element.visibility_range_end = 198.0
				element.visibility_range_end_margin = 9.0
			if nom.begins_with("Seuil_"):
				element.visibility_range_end = 166.0
			element.lod_bias = 3.2 if nom == "Bassin" else 1.53
	statistiques["maisons"] = batiments
	statistiques["modeles"] = modeles.size()
	add_child(village)

func altitude(p: Vector3, sous_les_pieds:=false) -> float:
	if maxf(absf(p.x),absf(p.z))<=terroir.demi:
		return Terroir.hauteur(p,terroir.niveaux,terroir.grille,terroir.demi,terroir.pas)
	return plateau.altitude(p,sous_les_pieds)

func praticable(p: Vector3) -> bool:
	return plateau.praticable(p)

func _exit_tree() -> void:
	logis.terminer_lectures()

func preparer_visite(p: Vector3) -> void:
	plateau.suivre(p,p,true)
	hameau.suivre(p,p,true)
	logis.suivre(p,p)

func surface(p: Vector3) -> Color:
	if Vector2(p.x,p.z).length()>=335.: return plateau.surface(p)
	var i := clampi(int((p.x/largeur+.5)*taille),0,taille-1)
	var j := clampi(int((p.z/largeur+.5)*taille),0,taille-1)
	return masque.get_pixel(i,j)

func semelle(p: Vector3) -> String:
	if not logis.nom(p).is_empty(): return "bois"
	var matiere:String=plateau.ouvrages.matiere(p)
	if not matiere.is_empty(): return matiere
	if p.y>=49.:
		matiere=plateau.hauts.matiere(p)
		if not matiere.is_empty(): return matiere
		matiere=plateau.tables.matiere(p)
		if not matiere.is_empty(): return matiere
	var type:=surface(p)
	return "pierre" if type.r>.36 and type.g>.5 else ("terre" if type.r>.39 else "herbe")

func _sol() -> void:
	add_child(plateau)
	plateau.initialiser(self)
	if plateau.erreurs:
		couvert.erreurs+=1
		return
	_relief_local()
	_appui_local()

func _relief_local() -> void:
	var lot:=Node3D.new()
	lot.name="Terroir"
	add_child(lot)
	terroir.carreaux(lot,terre,niveaux,grille,pas,relief)

func _appui_local() -> void:
	var corps:=StaticBody3D.new()
	corps.name="Marche"
	corps.collision_layer=1
	corps.collision_mask=0
	terroir.appui(corps)
	add_child(corps)

func _forme(corps: StaticBody3D, p: Vector3, forme: Shape3D, angle := 0.0) -> int:
	var i := corps.create_shape_owner(corps)
	corps.shape_owner_add_shape(i,forme)
	corps.shape_owner_set_transform(i,Transform3D(Basis(Vector3.UP,-angle),p))
	return i

func _cylindre(corps: StaticBody3D,p: Vector3,r: float,h: float) -> void:
	var forme := CylinderShape3D.new()
	forme.radius = r
	forme.height = h
	_forme(corps,p,forme)

func _obstacle(nom: String) -> StaticBody3D:
	var corps := StaticBody3D.new()
	corps.name = nom
	corps.collision_layer = 2
	corps.collision_mask = 0
	return corps

func _collisions() -> void:
	var batis := _obstacle("Bati")
	var marches := _obstacle("Perrons")
	marches.collision_layer = 4
	var table: Array = _json("obstacles")
	for q in table:
		var p := Vector3(q[1],q[2],q[3])
		if q.size() == 7:
			_cylindre(batis,p,q[5],q[6])
		else:
			var forme := BoxShape3D.new()
			forme.size = Vector3(q[5],q[6],q[7])
			if q[0].ends_with("-marche"):
				logis.memoriser(marches,q[0],_forme(marches,p,forme,q[4]))
			else:
				logis.memoriser(batis,q[0],_forme(batis,p,forme,q[4]))
	# Le premier test de capsule suit immédiatement la pose G. Monter la
	# forme complète avant l’ajout au monde physique, comme pour le sol.
	add_child(batis)
	add_child(marches)
	statistiques["obstacles"] = table.size()


func _feuillage(fin: bool) -> void:
	var variante := preload("res://rendu/vegetation_fine.gdshader") if fin else preload("res://rendu/vegetation.gdshader")
	if feuilles.shader == variante:
		return
	feuilles.shader = variante
	feuilles.set_shader_parameter("botanique",preload("res://art/botanique.png"))
	feuilles.set_shader_parameter("feuillage",preload("res://art/feuillage.png"))
	feuilles.set_shader_parameter("ramures",preload("res://art/ramures.png"))
	feuilles.set_shader_parameter("campagne",preload("res://art/campagne.png"))

var profil_sol:=2

func _process(_dt: float) -> void:
	var cam:=get_viewport().get_camera_3d()
	if cam:
		ambiance.au_dessus_du_plateau(cam.global_position,plateau.CENTRE)
		hameau.suivre(cam.global_position,plateau.marcheur)
		logis.suivre(cam.global_position,plateau.marcheur)
		if not terroir.patchs.is_empty(): terroir.ajuster(cam.global_position,profil_sol)
		couvert.suivre(cam.global_position,_dt)
		plateau.suivre(cam.global_position,plateau.marcheur)

const Portees = preload("res://rendu/portees.gd")
var portee_modeles := -1.
var seuil_initial := -1.
var objets_limites: Dictionary = {}

func _portee_des_modeles(detail: float) -> void:
	if portee_modeles==detail: return
	if seuil_initial<0.:
		seuil_initial=get_viewport().mesh_lod_threshold
	if objets_limites.is_empty() and has_node("Village"):
		# Les accessoires visibles à distance limitée doivent pouvoir aussi
		# retrouver exactement leur portée au retour au réglage du profil.
		for objet in get_node("Village").find_children("*","MeshInstance3D",true,false):
			if objet.visibility_range_end>0.:
				objets_limites[objet]=objet.visibility_range_end
	portee_modeles=detail
	get_viewport().mesh_lod_threshold=0. if detail>0. else seuil_initial
	for objet: MeshInstance3D in objets_limites:
		var marge:=objet.get_aabb().size.length()*.5+objet.visibility_range_end_margin if detail>0. else 0.
		objet.visibility_range_end=Portees.fin_visible(maxf(objets_limites[objet],detail+marge))
	terroir.portee(detail)

func regler(o: Dictionary) -> void:
	hameau.options=o.duplicate()
	profil_sol=Portees.niveau(o)
	var detail:=Portees.detail(o)
	_portee_des_modeles(detail)
	_feuillage(o.vegetation >= 3 or detail>0.)
	ambiance.regler(o)
	atelier.regler(o)
	frondaison.regler(o,feuilles,ambiance.futaie)
	if foyer: foyer.regler(o)
	if hameau.jardins_actifs(): prairie.regler(o)
	herbier.regler(o,frondaison.BAS[o.vegetation]+detail)
	feuilles.set_shader_parameter("densite_ombre",[.0,.243,.418,.778,1.][o.ombres])
	feuilles.set_shader_parameter("prairie",Prairie.HERBE[o.vegetation])
	feuilles.set_shader_parameter("froment",Prairie.BLE[o.vegetation])
	for mat in [terre,enduit,ambiance.lointain]:
		mat.set_shader_parameter("qualite",4 if detail>0. else profil_sol)
	enduit.set_shader_parameter("soir",o.soir)
	enduit.set_shader_parameter("vent",o.vent)
	feuilles.set_shader_parameter("vent",o.vent)
	feuilles.set_shader_parameter("soir",o.soir)
	terre.set_shader_parameter("soir",o.soir)
	for mat in [terre,enduit,feuilles]:
		mat.set_shader_parameter("limite",float(o.horizon))
		mat.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
		mat.set_shader_parameter("soleil",ambiance.soleil.global_basis.z)
	terre.set_shader_parameter("vent",o.vent)
	var debut:=Time.get_ticks_usec()
	couvert.budget_us=850 if get_viewport().use_xr else 1200
	couvert.regler(o)
	plateau.regler(o)
	var cam:=get_viewport().get_camera_3d()
	hameau.suivre(cam.global_position if cam else plateau.marcheur,plateau.marcheur,true)
	logis.suivre(cam.global_position if cam else plateau.marcheur,plateau.marcheur)
	if not statistiques.has("premier_couvert_ms"):
		statistiques["premier_couvert_ms"]=(Time.get_ticks_usec()-debut)*.001
		statistiques["lots"]=couvert.lots
		statistiques["instances"]=couvert.instances
		statistiques["couvert_initial"]=couvert.bilan()

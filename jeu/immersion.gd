extends Node3D
## OpenXR sur PC. Ni déplacement de tête synthétique, ni rotation de tangage imposée.

signal fait(nom: String, data: Dictionary)
signal regler(cle: String, valeur: Variant)
signal retour_ecran
signal quitter

const ANGLES = [15,30,45,60,90]
const CHOIX = ["Reprendre", "Déplacement", "Rotation", "Main de visée", "Portée", "Qualité",
	"Distance", "Échelle", "Diagnostic", "Recentrer", "Place du village", "Quitter"]
const QUALITE = ["Économie","Léger","Équilibré","Élevé","Ultra"]
const VERT = Color("7affce")
const ROUGE = Color("ff896b")

var interface: XRInterface
var joueur: CharacterBody3D
var origine := XROrigin3D.new()
var casque := XRCamera3D.new()
var gauche := XRController3D.new()
var droite := XRController3D.new()
var anneau := MeshInstance3D.new()
var courbe := MeshInstance3D.new()
var ruban := ImmediateMesh.new()
var balise := StandardMaterial3D.new()
var panneau := Node3D.new()
var texte := Label3D.new()
var legende := Label3D.new()
var voile := MeshInstance3D.new()
var instruction := Label3D.new()
var interface_active := false
var en_menu := false
var simulation := false
var choix := 0
var axe_actif := true
var pivot_libre := true
var viser := false
var valable := false
var destination := Vector3.ZERO
var points := PackedVector3Array()
var attente := 0.0
var options := {}
var initialise := false
var derniere_confiance := -1
var duree_legende := 0.0
var etat_stats := ""
var collision_tete := false
var sauts := 0
var derniere_mesure := ""
var cligne := 0.0
var doit_centrer := false

func creer(marcheur: CharacterBody3D, pref: Dictionary, xr: XRInterface, simule := false) -> void:
	joueur = marcheur
	options = pref
	interface = xr
	simulation = simule
	joueur.add_child(origine)
	origine.name = "OrigineXR"
	origine.world_scale = 1.0
	origine.add_child(casque)
	casque.name = "Tete"
	casque.near = .055
	casque.far = 3000.0
	for main: XRController3D in [gauche,droite]:
		main.tracker = &"left_hand" if main == gauche else &"right_hand"
		main.pose = &"aim"
		origine.add_child(main)
		main.button_pressed.connect(_action.bind(main))
		main.tracking_changed.connect(_suivi_main.bind(main))
	_accessoires()
	_menu()
	if simule:
		casque.position = Vector3(.134,1.67,-.086)
		interface_active = true
		return
	XRServer.primary_interface = interface
	origine.current = true
	casque.current = true
	get_viewport().use_xr = true
	interface_active = true
	for nom in ["session_begun","session_focussed","session_visible","session_synchronized",
			"session_stopping","session_loss_pending","instance_exiting","pose_recentered"]:
		if interface.has_signal(nom):
			interface.connect(nom,_session.bind(nom))
	if interface.has_signal("refresh_rate_changed"):
		interface.connect("refresh_rate_changed",_frequence)
	fait.emit("xr_pret",etat())

func _session(nom: String) -> void:
	fait.emit("xr_session",{"etat":nom})
	if nom in ["session_visible","session_synchronized"]:
		interface_active = false
		_annuler()
		joueur.velocity = Vector3.ZERO
	if nom == "session_focussed":
		interface_active = true
	if nom == "pose_recentered":
		doit_centrer = true
	if nom in ["session_stopping","session_loss_pending","instance_exiting"] and not simulation:
		interface_active = false
		_annuler()
		retour_ecran.emit.call_deferred()

func _frequence(hz: float) -> void:
	fait.emit("xr_frequence",{"hz":hz})

func _suivi_main(etat_: bool, main: XRController3D) -> void:
	fait.emit("xr_suivi", {"main":str(main.tracker),"actif":etat_})
	if not etat_:
		_annuler()

func etat() -> Dictionary:
	var taille := Vector2.ZERO if simulation else interface.get_render_target_size()
	var frequence := 0.0
	if interface is OpenXRInterface:
		frequence = interface.get_display_refresh_rate()
	return {"actif":interface_active, "suivi":derniere_confiance, "menu":en_menu,
		"taille":[int(taille.x),int(taille.y)], "hz":frequence, "echelle_m":origine.world_scale,
		"main_g":gauche.get_has_tracking_data(),"main_d":droite.get_has_tracking_data(),
		"teleportations":sauts,"obstacle_tete":collision_tete}

func _matiere(c: Color, fixe := false) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.cull_mode = BaseMaterial3D.CULL_DISABLED
	m.albedo_color = c
	m.no_depth_test = fixe
	m.disable_fog = true
	return m

func _accessoires() -> void:
	balise = _matiere(VERT)
	var tore := TorusMesh.new()
	tore.ring_segments = 24
	tore.rings = 28
	tore.inner_radius = .224
	tore.outer_radius = .279
	anneau.mesh = tore
	anneau.material_override = balise
	courbe.mesh = ruban
	for n: MeshInstance3D in [anneau,courbe]:
		add_child(n)
		n.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		n.hide()
	var ecran := QuadMesh.new()
	ecran.size = Vector2(1.37,1.37)
	voile.position.z = -.132
	voile.mesh = ecran
	var mat := _matiere(Color.BLACK,true)
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	mat.render_priority = 124
	voile.material_override = mat
	voile.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	casque.add_child(voile)
	voile.hide()

func _etiquette(titre: Label3D, cote: int, y: float, teinte: Color) -> void:
	titre.modulate = teinte
	titre.outline_size = 3
	titre.font_size = cote
	titre.pixel_size = .001
	titre.shaded = false
	titre.position = Vector3(0,y,.006)
	titre.no_depth_test = true
	titre.render_priority = 89
	panneau.add_child(titre)

func _menu() -> void:
	add_child(panneau)
	var plaque := MeshInstance3D.new()
	var forme := QuadMesh.new()
	forme.size = Vector2(1.35,1.16)
	plaque.mesh = forme
	var fond := _matiere(Color("092a31"),true)
	fond.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	fond.render_priority = 85
	plaque.material_override = fond
	plaque.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	panneau.add_child(plaque)
	_etiquette(texte,43,.035,Color("fff3d3"))
	_etiquette(legende,28,-.48,Color("90f5d2"))
	legende.text = "Stick droit    •    A pour valider    •    X pour fermer"
	panneau.hide()
	instruction.font_size = 36
	instruction.pixel_size = .001
	instruction.modulate = Color("ffefd1")
	instruction.outline_size = 8
	instruction.no_depth_test = true
	instruction.render_priority = 79
	add_child(instruction)
	instruction.hide()

func _devant(objet: Node3D, distance: float, hauteur: float) -> void:
	var direction := -casque.global_basis.z
	direction.y = 0.
	if direction.length() < .05:
		direction = -origine.global_basis.z
	direction = direction.normalized()
	objet.global_position = casque.global_position + direction*distance+Vector3.UP*hauteur
	objet.look_at(casque.global_position,Vector3.UP,true)

func informer(titre: String, secondes := 3.2) -> void:
	instruction.text = titre
	duree_legende = secondes
	instruction.visible = not en_menu
	_devant(instruction,1.76,-.218)

func _texte_menu() -> void:
	var valeurs := ["","Glissé" if options.fluidite else "Téléportation","%d°"%options.angle,
		"Gauche" if options.main_gauche else "Droite","%.0f m"%options.distance_vr,
		QUALITE[options.qualite],"%d m"%options.horizon,"%d %%"%options.echelle,
		"Visible" if options.infos else "Masqué","","",""]
	var lignes := PackedStringArray(["H O R U N K A",""])
	for i in CHOIX.size():
		var s: String = CHOIX[i]
		if not valeurs[i].is_empty():
			s += "    ·    "+valeurs[i]
		lignes.append(("›    "+s+"    ‹") if i==choix else s)
	texte.text = "\n".join(lignes)

func menu(actif: bool) -> void:
	en_menu = actif
	panneau.visible = actif
	_annuler()
	joueur.velocity = Vector3.ZERO
	fait.emit("xr_menu",{"ouvert":actif})
	if actif:
		instruction.hide()
		choix = 0
		axe_actif = false
		_devant(panneau,1.62,-.064)
		_texte_menu()
	elif options.infos:
		informer(etat_stats,3600.)

func _action(nom: String, main: XRController3D) -> void:
	if not interface_active:
		return
	if nom == "menu_button" or (nom == "ax_button" and main==gauche):
		menu(not en_menu)
	elif en_menu:
		if nom=="ax_button" and main==droite:
			_modifier(1,true)
		if nom=="by_button" and main==droite:
			menu(false)
	elif nom=="by_button" and main==gauche:
		doit_centrer = true
	elif nom=="by_button" and main==droite:
		regler.emit("fluidite",not options.fluidite)
		informer("Marche au stick" if options.fluidite else "Téléportation seule")
	elif nom=="ax_button" and main==droite:
		informer("Gâchette    téléporter       B    marche\nX    réglages       Y    recentrer",6.)

func _modifier(signe: int, valider := false) -> void:
	match choix:
		0:
			if valider: menu(false)
		1: regler.emit("fluidite",not options.fluidite)
		2: regler.emit("angle",ANGLES[posmod(ANGLES.find(options.angle)+signe,ANGLES.size())])
		3: regler.emit("main_gauche",not options.main_gauche)
		4: regler.emit("distance_vr",clampf(options.distance_vr+signe,3.,15.))
		5: regler.emit("qualite",clampi(options.qualite+signe,0,4))
		6: regler.emit("horizon",clampi(options.horizon+50*signe,120,1800))
		7: regler.emit("echelle",clampi(options.echelle+5*signe,55,160))
		8: regler.emit("infos",not options.infos)
		9:
			if valider:
				doit_centrer = true
				menu(false)
		10:
			if valider:
				joueur.repartir(0)
				doit_centrer = true
				menu(false)
		11:
			if valider: quitter.emit()
	_texte_menu()

func _naviguer(v: Vector2) -> void:
	if v.length()<.32:
		axe_actif = true
	elif axe_actif and v.length()>.67:
		axe_actif = false
		if abs(v.y)>abs(v.x):
			choix = posmod(choix-int(signf(v.y)),CHOIX.size())
			_texte_menu()
		else:
			_modifier(int(signf(v.x)))

func centrer() -> void:
	var direction := casque.global_basis.z
	var a := atan2(direction.x,direction.z)
	origine.rotate_y(joueur.cap-a)
	var d := casque.global_position-joueur.global_position
	origine.global_position -= Vector3(d.x,0.,d.z)
	doit_centrer = false
	fait.emit("xr_centre",{"hauteur":snappedf(casque.position.y,.01)})
	cligne = .119

func tourner(radians: float) -> void:
	var point := casque.global_position
	origine.rotate_y(radians)
	origine.global_position += point-casque.global_position
	cligne = .087
	fait.emit("xr_rotation",{"degres":snappedf(rad_to_deg(radians),.1)})

func suivre() -> bool:
	# La capsule rattrape le casque et l'origine compense le déplacement physique.
	var cible := casque.global_position
	var p := joueur.global_position
	var d := cible-p
	d.y = 0.0
	if d.length() < .001:
		return false
	var bord: float = joueur.paysage.rayon
	if Vector2(cible.x,cible.z).length() > bord:
		return true
	joueur.move_and_collide(d)
	var mouvement := joueur.global_position-p
	origine.global_position -= Vector3(mouvement.x,0,mouvement.z)
	return (d-mouvement).length() > .119

func trajectoire(p: Vector3, dir: Vector3) -> bool:
	points.clear()
	points.append(p)
	var vitesse := dir.normalized()*8.61+Vector3.UP*2.88
	var espace := get_world_3d().direct_space_state
	var precedent := p
	for k in range(1,43):
		var t := k*.043
		var prochain := p+vitesse*t+Vector3.DOWN*4.905*t*t
		var impact := espace.intersect_ray(PhysicsRayQueryParameters3D.create(precedent,prochain,7))
		if not impact.is_empty():
			var arrive: Vector3 = impact.position
			destination = arrive
			points.append(arrive)
			var solide := impact.collider as CollisionObject3D
			if solide and solide.collision_layer == 1 and impact.normal.y>.84:
				return p.distance_to(arrive) <= options.distance_vr and joueur.accessible(arrive+Vector3.UP*.021)
			return false
		points.append(prochain)
		destination = prochain
		if p.distance_to(prochain)>options.distance_vr:
			break
		precedent = prochain
	return false

func _dessiner() -> void:
	balise.albedo_color = VERT if valable else ROUGE
	anneau.visible = valable
	anneau.position = destination+Vector3.UP*.056
	courbe.show()
	ruban.clear_surfaces()
	ruban.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP,balise)
	for i in points.size():
		var p := points[i]
		var tangente := points[mini(i+1,points.size()-1)]-points[maxi(i-1,0)]
		var cote := tangente.cross(casque.global_position-p).normalized()*.009
		ruban.surface_add_vertex(p-cote)
		ruban.surface_add_vertex(p+cote)
	ruban.surface_end()

func transporter() -> bool:
	if not valable or not joueur.accessible(destination+Vector3.UP*.021):
		return false
	joueur.global_position = destination+Vector3.UP*.014
	var d := casque.global_position-joueur.global_position
	origine.global_position -= Vector3(d.x,0.,d.z)
	joueur.velocity = Vector3.ZERO
	joueur.pos_sure = joueur.global_position
	cligne = .127
	sauts += 1
	fait.emit("xr_teleportation",{"p":joueur.coordonnees(joueur.position)})
	_annuler()
	return true

func _annuler() -> void:
	viser = false
	valable = false
	anneau.hide()
	courbe.hide()

func physique(dt: float) -> void:
	if not interface_active:
		return
	if not simulation:
		var confi := int(interface.get_tracking_status())
		if confi != derniere_confiance:
			derniere_confiance = confi
			fait.emit("xr_suivi_casque",{"suivi":confi})
		if confi in [XRInterface.XR_NOT_TRACKING, XRInterface.XR_UNKNOWN_TRACKING]:
			_annuler()
			return
	if not initialise and casque.position.y > .31:
		initialise = true
		centrer()
		informer("Gâchette    téléporter       B    marche\nX    réglages       Y    recentrer",7.5)
	if not initialise:
		return
	if doit_centrer:
		centrer()
	var hauteur := clampf(casque.position.y+.135,.806,2.38)
	if abs(joueur.capsules.height-hauteur)>.037:
		joueur.capsules.height = hauteur
		joueur.volume.position.y = hauteur*.5
	collision_tete = suivre()
	var g := gauche.get_vector2("primary") if gauche.get_has_tracking_data() else Vector2.ZERO
	var d := droite.get_vector2("primary") if droite.get_has_tracking_data() else Vector2.ZERO
	if en_menu:
		_naviguer(d)
		return
	if collision_tete:
		_annuler()
		return
	if abs(d.x) < .31:
		pivot_libre = true
	elif abs(d.x) > .71 and pivot_libre:
		tourner(-deg_to_rad(float(options.angle))*signf(d.x))
		pivot_libre = false
	var main := gauche if options.main_gauche else droite
	if main.get_has_tracking_data():
		var gachette := main.get_float("trigger")
		if gachette > (.31 if viser else .66):
			viser = true
			valable = trajectoire(main.global_position,-main.global_basis.z)
			_dessiner()
		elif viser:
			transporter()
			_annuler()
	else:
		_annuler()
	var direction := Vector3.ZERO
	if options.fluidite and not viser and g.length()>.24:
		var avant := -casque.global_basis.z
		avant.y = 0.
		avant = avant.normalized()
		direction = (avant*g.y + avant.cross(Vector3.UP)*g.x).normalized()*minf(1.,(g.length()-.24)/.76)
	joueur.avancer(direction,options.vitesse_vr,dt)

func afficher(dt: float) -> void:
	cligne = maxf(0.,cligne-dt)
	voile.visible = cligne>0.0 or collision_tete
	if voile.visible:
		var mat := voile.material_override as StandardMaterial3D
		mat.albedo_color = Color(0.012,0.038,0.047,.975 if collision_tete else minf(1.,cligne*12.))
	if duree_legende>0.:
		duree_legende -= dt
	if not en_menu and duree_legende<=0.:
		if options.infos and etat_stats!="":
			if not instruction.visible:
				_devant(instruction,1.83,-.351)
			instruction.visible = true
			instruction.text = etat_stats
		else:
			instruction.hide()

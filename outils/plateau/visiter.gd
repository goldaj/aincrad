extends Node
## Outil de la copie de visite. Inerte dans un démarrage ordinaire.
## Toutes les commandes passent par le joueur et les passages du jeu.
## Seul l'objectif est indépendant du champ de vision choisi par le joueur.

var objectif: GDScript
const Options = preload("res://preferences.gd")

var promenade: Array = []
var debuts: Array[int] = []
var jeu
var cadre: Camera3D
var depart := -1
var indice := -1
var cap := 0.
var inclinaison := 0.
var en_vol := false
var origine := Vector3.ZERO
var ambiance := false
var demande_salle := false


func _ready() -> void:
	var args := OS.get_cmdline_user_args()
	if not "--regards" in args:
		set_process(false)
		queue_free()
		return
	var premier := ""
	for arg in args:
		if arg.begins_with("--regard="):
			premier = arg.get_slice("=",1)
	if not objectif:
		objectif = load("res://objectif.gd")
	if promenade.is_empty():
		promenade = JSON.parse_string(FileAccess.get_file_as_string("res://monde/regards.json"))
	for i in promenade.size():
		if promenade[i].groupe == debuts.size(): debuts.append(i)
		if promenade[i].id == premier: depart = i
	if depart < 0: depart = 0


func _process(_dt: float) -> void:
	if not jeu:
		jeu = get_tree().current_scene
		if not jeu: return
	if jeu.vr or jeu.termine:
		set_process(false)
		return
	if jeu.attente:
		if ambiance: _sortir()
		return
	if depart >= 0 and jeu.demarre:
		var i := depart
		depart = -1
		visiter(i)
		return
	if not ambiance: return
	if jeu.passages.actif() != demande_salle:
		_sortir()
		return
	if not cadre: return
	var j = jeu.joueur
	var p: Vector3 = j.mobile.global_position if j.libre else j.global_position
	if not cadre.current or en_vol != j.libre or absf(cap - j.cap) > .00001 or absf(inclinaison - j.tangage) > .00001:
		_promenade()
	elif Vector2(origine.x,origine.z).distance_to(Vector2(p.x,p.z)) > .013 or absf(origine.y-p.y) > (.013 if en_vol else .236):
		_promenade()


func _unhandled_input(e: InputEvent) -> void:
	if not jeu or jeu.vr or jeu.termine or jeu.attente or depart >= 0: return
	if not e is InputEventKey or not e.pressed or e.echo or e.meta_pressed or e.ctrl_pressed or e.alt_pressed: return
	var suivant := indice
	match e.keycode:
		KEY_F4:
			_sortir()
			jeu.interface.hud.avis("Promenade libre    ·    F5   Retrouver la vue")
			get_viewport().set_input_as_handled()
			return
		KEY_F5:
			pass
		KEY_F7, KEY_F8:
			var sens := 1 if e.keycode == KEY_F8 else -1
			if e.shift_pressed:
				var chapitre := int(promenade[indice].groupe)
				suivant = debuts[posmod(chapitre+sens,debuts.size())]
			else:
				suivant += sens
		KEY_R, KEY_F6:
			_sortir()
			return
		_:
			return
	get_viewport().set_input_as_handled()
	if jeu.passages.bascule < 0:
		visiter(posmod(suivant,promenade.size()))


func _promenade() -> void:
	if not cadre: return
	if cadre.current:
		var camera: Camera3D = jeu.joueur.mobile if jeu.joueur.libre else jeu.joueur.camera
		camera.make_current()
	cadre.queue_free()
	cadre = null


func _sortir() -> void:
	_promenade()
	if ambiance:
		ambiance = false
		jeu.village.regler(jeu.profil.donnees)


func _position(a: Array) -> Vector3:
	return Vector3(a[0],a[1],a[2])


func visiter(i: int) -> void:
	_promenade()
	indice = i
	var v: Dictionary = promenade[i]
	var options: Dictionary = jeu.profil.donnees.duplicate()
	options.soir = v.soir
	options.horizon = int(v.get("horizon",options.horizon))
	ambiance = true
	var salle = jeu.passages
	var j = jeu.joueur
	var centre := Vector3.ZERO
	demande_salle = v.has("passage")
	if salle.actif() and not demande_salle: salle.liberer()
	if demande_salle:
		var niveau := int(v.niveau)
		if salle.entree != int(v.passage) or salle.niveau != niveau or not salle.actif():
			salle.liberer()
			salle.entrer(int(v.passage), niveau)
		if not salle.salle:
			_sortir()
			return
		centre = salle.salle.global_position
		if salle.lampe_allumee != v.lanterne: salle.basculer_lanterne()
	else:
		jeu.village.regler(options)
	var point := centre + _position(v.axe)
	var but := centre + Vector3(v.axe[3],v.axe[4],v.axe[5])
	var direction := point.direction_to(but)
	cap = atan2(-direction.x,-direction.z)
	inclinaison = asin(clampf(direction.y,-1.,1.))
	en_vol = v.mode == "vol"
	var pied: Vector3 = centre + _position(v.appui) - Vector3.UP*j.YEUX
	j.placer(pied,cap,inclinaison,demande_salle)
	if en_vol:
		j.basculer()
		j.mobile.global_position = point
		j.mobile.global_rotation = Vector3(inclinaison,cap,0.)
		j.cap = cap
		j.tangage = inclinaison
	origine = j.mobile.global_position if en_vol else j.global_position
	if not demande_salle:
		jeu.village.couvert.initialiser(point)
		jeu.village.preparer_visite(point)
	else:
		salle.suivre(point,point,true)
	var optique: Camera3D = j.mobile if en_vol else j.camera
	cadre = Camera3D.new()
	cadre.cull_mask = optique.cull_mask
	cadre.environment = optique.environment
	cadre.near = .054
	cadre.far = Options.Portees.plan_lointain(point,jeu.village.plateau.CENTRE,jeu.village.plateau.RAYON)
	add_child(cadre)
	cadre.global_position = point
	cadre.look_at(but)
	objectif.cadrer(cadre,v.champ,v.get("decentrement",0.),v.get("roulis",0.))
	cadre.make_current()
	jeu.interface.hud.guide = null
	jeu.interface.hud.lieu("%02d / %02d   ·   %s"%[i+1,promenade.size(),v.titre])
	jeu.interface.hud.avis("F7 / F8   Vues    •    Maj   Chapitres    •    F5   Recadrer    •    F4   Terminer",5.2)
	print("Visite 001 · ",v.id," · ",v.source)

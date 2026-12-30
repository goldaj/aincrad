extends Node3D

const Paysage = preload("res://paysage.gd")
const Marche = preload("res://marche.gd")
const Immersion = preload("res://immersion.gd")
const Menus = preload("res://interface/menus.gd")
const Preferences = preload("res://preferences.gd")
const Portees = Preferences.Portees
const Diagnostic = preload("res://diagnostic.gd")
const Ambiance = preload("res://ambiance.gd")
const Anomalies = preload("res://anomalies.gd")

var village := Paysage.new()
var joueur := Marche.new()
var passages := preload("res://plateau/passages.gd").new()
var son := Ambiance.new()
var interface := Menus.new()
var journal := Diagnostic.new()
var profil: Preferences
var edition: Preferences
var reprise_graphique := false
var immersion: Immersion
var presentation := Camera3D.new()
var xr: XRInterface
var vr := false
var stereo_test := false
var test := false
var anomalies: Anomalies
var mesure_pc := -1
var attente := true
var demarre := false
var termine := false
var premier_rendu := false
var capture_en_cours := false
var ecriture := Thread.new()
var donnee_capture: Dictionary = {}
var debut_capture_us := 0
var neutre := false
var dernier_lieu := ""
var localisation := 0.
var delai_hud := .0
var redimensionnement := 0
var commande_test: Variant = null
var commande_forcee := false
var alerte_xr := ""
var lieu_demande := -1
var premier_lieu := Marche.DEPART
var position_precedente := Vector3.ZERO
var vitesse_vue := 0.0
var profil_souhaite := "pc"

func _ready() -> void:
	get_tree().auto_accept_quit = false
	var args := OS.get_cmdline_user_args()
	test = "--controle" in args
	if test:
		anomalies=Anomalies.new()
		OS.add_logger(anomalies)
	profil = Preferences.new(test)
	journal.ouvrir(get_viewport(),test)
	if profil.migre:
		journal.ecrire("reprise_commandes",{"depuis":"0.1","profil_initial":"equilibre"})
	if profil.lecture != OK:
		journal.ecrire("preferences_illisibles",{"erreur":error_string(profil.lecture)})
	var cherche_vr := "--vr" in args
	for param in args:
		if param.begins_with("--profil=") and param.trim_prefix("--profil=") in Preferences.PROFILS:
			profil_souhaite = param.trim_prefix("--profil=")
		if param.begins_with("--repere="):
			lieu_demande = clampi(int(param.trim_prefix("--repere="))-1,0,Marche.POINTS.size()-1)
	xr = XRServer.find_interface("OpenXR")
	vr = xr != null and xr.is_initialized()
	stereo_test = test and "--stereo" in args
	if stereo_test and not vr:
		xr = XRServer.find_interface("Native mobile")
		if xr is MobileVRInterface:
			xr.eye_height = 1.67
			xr.iod = 6.4
			xr.oversample = 1.0
			vr = xr.initialize()
	if "--retour" in args:
		alerte_xr = "Session VR terminée. Tu peux reprendre la visite sur écran."
	if cherche_vr or vr:
		if profil_souhaite == "pc":
			profil_souhaite = profil.profil_vr
		if vr:
			profil.charger(profil_souhaite,"--rendu-vr-par-defaut" in args)
		else:
			alerte_xr = "Casque indisponible. Vérifie la liaison au PC et le logiciel OpenXR actif, puis relance la VR. La visite sur écran reste accessible."
			journal.ecrire("xr_indisponible",{"profil":profil_souhaite,"interface":xr!=null,
				"option_openxr":ProjectSettings.get_setting("xr/openxr/enabled")},true)
	if not vr:
		reprise_graphique = profil.reprendre_rendu()
		if reprise_graphique:
			journal.ecrire("reprise_graphique",{"qualite":["economie","leger","equilibre"][profil.donnees.qualite],"motif":"sortie_inattendue"},true)
	if "--defaut" in args:
		profil.defaut()
	if "--leger" in args:
		profil.qualite(0)
		profil.donnees.plein_ecran = false
		profil.donnees.limite = 45
		profil.donnees.infos = true
	if test and not vr:
		for q in Preferences.NOMS.size():
			if "--mesure=%d"%q in args:
				mesure_pc=q
				profil.qualite(q)
				profil.donnees.limite=0
				profil.donnees.vsync=false
				break
	if "--detail" in args:
		profil.donnees.infos = true
		profil.donnees.trace = true
	if not vr:
		get_window().size_changed.connect(_taille_modifiee)
	_proteger_rendu()
	profil.appliquer(get_viewport(),vr,test)
	journal.cible = profil.cible() if not test or vr else 30.0
	journal.trace = profil.donnees.trace
	journal.ecrire("reglages",{"profil":profil.profil,"options":profil.donnees})
	village.name = "Horunka"
	add_child(village)
	village.construire()
	if village.couvert.erreurs>0:
		termine=true
		journal.ecrire("erreur_couvert",{"etage":village.couvert.etage},true)
		journal.fermer()
		if not test and DisplayServer.get_name()!="headless":
			OS.alert("Index du décor illisible. Extrais de nouveau l’exécutable et son fichier PCK dans le même dossier.","Aincrad")
		get_tree().quit(12)
		return
	village.regler(profil.donnees)
	journal.ecrire("construction",village.statistiques,true)
	joueur.name = "Visiteur"
	add_child(joueur)
	joueur.fait.connect(journal.ecrire)
	joueur.conseil.connect(_conseil)
	joueur.pas.connect(son.marcher)
	# Un accès demandé explicitement et les marches du banc conservent leur point.
	if lieu_demande>=0 and not vr: premier_lieu=lieu_demande
	if mesure_pc>=0: premier_lieu=0
	joueur.installer(village,profil.donnees,vr,premier_lieu)
	add_child(son)
	son.regler(profil.donnees.son,true)
	son.installer(village.donnees,village.plateau)
	add_child(presentation)
	presentation.name = "Entree"
	presentation.far = Portees.SANS_LIMITE
	# Le regard d’accueil laisse le portail à droite des boutons. La caméra
	# du marcheur reprend le même appui et l’axe du portail dès l’entrée.
	presentation.fov = 65.
	presentation.global_transform = joueur.camera.global_transform
	presentation.rotate_y(deg_to_rad(15.))
	var calque := CanvasLayer.new()
	add_child(calque)
	calque.add_child(interface)
	interface.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	interface.initialiser(profil,village)
	add_child(passages)
	if not vr:
		passages.installer(self)
		joueur.passages=passages
		interface.passages=passages
	interface.action.connect(_action)
	interface.ajuster.connect(_modifier)
	interface.point.connect(_repere)
	if vr:
		_immersion()
	else:
		interface.avis = alerte_xr
		if reprise_graphique:
			var retour := "Fermeture imprévue. Reprise en %s avec un rendu allégé. Tes commandes sont conservées."%Preferences.NOMS[profil.donnees.qualite]
			interface.avis = retour if alerte_xr.is_empty() else "Casque indisponible. "+retour
		if ("--jouer" in args or lieu_demande>=0) and not cherche_vr and not reprise_graphique:
			_jouer()
		else:
			presentation.current = true
			_menu("accueil")
	journal.reprendre()
	if test:
		var script_test := load("res://controle.gd") as GDScript
		if script_test == null:
			_fermer(11)
			return
		var controle: Node = script_test.new()
		add_child(controle)
		controle.call_deferred("verifier",self,args)

func _immersion() -> void:
	immersion = Immersion.new()
	add_child(immersion)
	immersion.fait.connect(journal.ecrire)
	immersion.regler.connect(_modifier)
	immersion.rendu_valide.connect(_valider)
	immersion.quitter.connect(_fermer)
	immersion.retour_ecran.connect(_retour_vr,CONNECT_ONE_SHOT)
	interface.cacher()
	interface.hide()
	attente = false
	demarre = true
	immersion.creer(joueur,profil.donnees,xr)
	village.couvert.budget_us=850
	if xr is OpenXRInterface:
		var frequence := (xr as OpenXRInterface).get_display_refresh_rate()
		if frequence > 30:
			journal.cible = frequence
	Engine.physics_ticks_per_second = clampi(roundi(journal.cible),60,144)
	journal.ecrire("mode",{"vr":true,"profil":profil.profil,"cible":journal.cible})

func _retour_vr() -> void:
	if not vr or termine: return
	# Les cibles multivues ont deux couches. Ne pas les réutiliser dans un
	# framebuffer mono de même taille. Le prochain processus repart en 2D.
	journal.ecrire("retour_ecran",{},true)
	if not test:
		var args := PackedStringArray()
		if OS.has_feature("editor"):
			args.append_array(PackedStringArray(["--path",ProjectSettings.globalize_path("res://")]))
		args.append_array(PackedStringArray(["--xr-mode","off","--","--retour"]))
		OS.set_restart_on_exit(true,args)
	_fermer()

func _preparer_vr(rendu_par_defaut: bool) -> PackedStringArray:
	if edition!=null: _valider({},rendu_par_defaut)
	else: _sauver()
	var args := PackedStringArray()
	if OS.has_feature("editor"):
		args.append_array(PackedStringArray(["--path",ProjectSettings.globalize_path("res://")]))
	args.append_array(PackedStringArray(["--rendering-method","mobile","--xr-mode","on","--","--vr","--profil="+profil.profil_vr]))
	if rendu_par_defaut: args.append("--rendu-vr-par-defaut")
	return args

func _lancer_vr(rendu_par_defaut := false) -> void:
	if vr or test: return
	var args:=_preparer_vr(rendu_par_defaut)
	journal.ecrire("redemarrage_vr",{"profil":profil.profil_vr,"rendu_par_defaut":rendu_par_defaut},true)
	OS.set_restart_on_exit(true,args)
	_fermer()

func _menu(page: String) -> void:
	if page=="options":
		if edition==null:
			edition=Preferences.new(true)
			edition.donnees=profil.donnees.duplicate()
			edition.profil_vr=profil.profil_vr
			interface.pref=edition
	elif edition!=null:
		_valider({},page=="plan")
	interface.show()
	attente = true
	joueur.velocity = Vector3.ZERO
	joueur.clic_saut = false
	joueur.attente_pose = false
	interface.position_carte = joueur.mobile.global_position if joueur.libre else joueur.position
	interface.angle_carte = joueur.mobile.rotation.y if joueur.libre else joueur.cap
	if page=="plan":
		interface.region=0
		interface.souterrain=passages.site
		interface.promenades=interface.hud.guide!=null
		if interface.promenades:
			interface.famille=interface.hud.guide.groupe
			interface.choix=interface.hud.guide.indice
			interface.retour=interface.hud.guide.inverse
	interface.pause = demarre
	interface.hud.mode_libre = joueur.libre
	if not test:
		Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
	interface.ouvrir(page)
	Engine.max_fps = 30
	journal.ecrire("menu",{"page":page})

func _jouer() -> void:
	if vr: return
	if edition!=null: _valider()
	attente = false
	interface.cacher()
	interface.avis = ""
	if joueur.libre:
		joueur.mobile.current = true
	else:
		joueur.camera.current = true
	if not test:
		Input.mouse_mode = Input.MOUSE_MODE_CAPTURED
	if not demarre:
		interface.hud.lieu(Marche.titre(premier_lieu))
		interface.hud.avis("ZQSD   marcher    •    Maj   courir    •    F   caméra    •    Tab   mini-carte    •    M   carte    •    Échap   menu",6.)
		if passages.SEUILS.has(premier_lieu): _approche(premier_lieu)
	demarre = true
	Engine.max_fps = 30 if test else int(profil.donnees.limite)
	journal.ecrire("reprise",_etat())

func _action(nom: String) -> void:
	match nom:
		"jouer": _jouer()
		"halte":
			_jouer()
			dernier_lieu=""
			passages.halte.reprendre(passages)
		"libre":
			_jouer()
			joueur.basculer()
		"plan","options": _menu(nom)
		"arreter":
			interface.hud.guide=null
			_jouer()
			interface.hud.avis("Fin du suivi    ·    Promenade libre")
		"suivre":
			var piste:RefCounted=interface.selection_trace
			if not piste: return
			var actif:RefCounted=interface.hud.guide
			if actif and actif.groupe==piste.groupe and actif.indice==piste.indice and actif.inverse==piste.inverse:
				_jouer()
				return
			var debut:Vector2=piste.points[0]
			joueur.placer(Vector3(debut.x,.0,debut.y),piste.direction,-.046)
			interface.hud.guide=piste
			_jouer()
			interface.hud.lieu(piste.depart)
			interface.hud.avis("Tab   Mini-carte     •     M   Revoir le tracé ou arrêter le suivi     •     F2   Masquer les indications",5.)
			journal.ecrire("promenade",{"de":piste.depart,"vers":piste.but,"longueur_m":piste.longueur})
		"defaut":
			if edition==null: return
			edition.defaut()
			edition.donnees.echelle=edition.echelle_pour(get_window().size)
			son.regler(edition.donnees.son,not neutre)
			interface.ouvrir("options")
		"retour":
			if edition!=null: _valider()
			else: _sauver()
			if demarre: _jouer()
			else: _menu("accueil")
		"journaux","captures":
			if test: return
			var dossier := ProjectSettings.globalize_path("user://"+nom)
			DirAccess.make_dir_recursive_absolute(dossier)
			OS.shell_open(dossier)
		"vr": _lancer_vr()
		"vr_secours": _lancer_vr(true)
		"quitter": _fermer()

func _repere(index: int) -> void:
	if not vr and passages.Rovia.destination(index):
		_jouer()
		passages.vers_rovia(index)
		dernier_lieu=""
		return
	if not vr and passages.Zumfut.destination(index):
		_jouer()
		passages.vers_zumfut(index)
		dernier_lieu=""
		return
	if not vr and passages.Urbus.POINTS.has(index):
		_jouer()
		passages.vers_urbus(index)
		dernier_lieu=""
		return
	interface.hud.guide=null
	joueur.repartir(index)
	_jouer()
	dernier_lieu = Marche.titre(index)
	interface.hud.lieu(dernier_lieu)
	if not vr and passages.SEUILS.has(index):
		_approche(index)

func _approche(index:int) -> void:
	var porte:Vector2=passages.SEUILS[index][4]
	var dir:=Vector2(joueur.position.x,joueur.position.z)-porte
	joueur.cap=atan2(dir.x,dir.y)
	joueur.camera.rotation.y=joueur.cap
	interface.hud.avis("Avance vers le seuil    ·    E   Entrer    ·    M   Passages",5.2)

func _sauver() -> Error:
	if test: return OK
	var erreur := profil.sauver()
	if erreur != OK:
		journal.ecrire("erreur_preferences",{"erreur":error_string(erreur)})
		interface.hud.erreur = "Échec de l’enregistrement des préférences"
	return erreur

func _proteger_rendu() -> void:
	if vr or test: return
	var code := profil.marquer_rendu()
	if code!=OK: journal.ecrire("erreur_suivi",{"code":error_string(code)},true)

func _valider(rendu_vr: Dictionary = {}, conserver_rendu_pc := false) -> void:
	if edition==null and rendu_vr.is_empty(): return
	var nouveaux := edition.donnees if edition!=null else rendu_vr
	# M et le lancement VR de secours gardent le rendu déjà actif sur PC.
	# Conserver les commandes, le son, le diagnostic et le casque choisi.
	if edition!=null and conserver_rendu_pc:
		for cle in Preferences.RENDU+["soir","plein_ecran","vsync","limite"]:
			nouveaux[cle]=profil.donnees[cle]
	var scene := false
	var ecran := false
	for cle in ["horizon","detail","qualite","ombres","vegetation","soir","vent"]:
		if nouveaux.has(cle) and profil.donnees[cle]!=nouveaux[cle]: scene=true
	for cle in ["echelle","auto_echelle","qualite","aa","plein_ecran","vsync","limite"]:
		if nouveaux.has(cle) and profil.donnees[cle]!=nouveaux[cle]: ecran=true
	profil.donnees.merge(nouveaux,true)
	if edition!=null:
		profil.profil_vr=edition.profil_vr
		edition=null
		interface.pref=profil
		interface.options=profil.donnees
	if scene or ecran:
		_proteger_rendu()
		var taille := interface.taille_prevue()
		journal.ecrire("application_graphique",{"options":profil.donnees,"sortie":[taille.x,taille.y],
			"echantillons_estimes":profil.echantillons(taille)},true)
	if ecran:
		profil.appliquer(get_viewport(),vr,test)
		if not vr:
			journal.cible=30. if test else profil.cible()
			if attente: Engine.max_fps=30
	if scene:
		village.regler(profil.donnees)
		passages.regler()
	if not vr:
		joueur.appliquer(profil.donnees)
		interface._appliquer_hud()
		son.regler(profil.donnees.son,not neutre)
		journal.trace=profil.donnees.trace
	_sauver()

func _modifier(cle: String, valeur: Variant) -> void:
	var choix := edition if edition!=null else profil
	if cle == "qualite":
		choix.qualite(valeur)
	elif cle == "profil_vr":
		choix.profil_vr = valeur
	else:
		if cle == "echelle":
			choix.donnees.auto_echelle = false
		choix.donnees[cle] = valeur
	journal.ecrire("option", {"cle":cle,"valeur":valeur,"apercu":edition!=null})
	if cle == "son": son.regler(valeur,not neutre)
	if edition!=null:
		edition.donnees.echelle=edition.echelle_pour(interface.taille_prevue())
		if cle in ["qualite","profil_vr","auto_echelle","plein_ecran"]:
			interface.ouvrir("options")
		else:
			interface.estimer()
		return
	if cle in ["horizon","detail","qualite","ombres","vegetation","soir","vent"]:
		village.regler(profil.donnees)
		passages.regler()
	if cle in ["echelle","auto_echelle","qualite","aa","plein_ecran","vsync","limite"]:
		profil.appliquer(get_viewport(),vr,test)
		if not vr:
			journal.cible = 30. if test else profil.cible()
			if attente: Engine.max_fps = 30
	if cle in ["vol","fov"]: joueur.appliquer(profil.donnees)
	if cle == "trace": journal.trace = valeur
	interface._appliquer_hud()
	if vr: _sauver()

func _conseil(msg: String) -> void:
	if vr and immersion:
		if not joueur.arrivee:
			immersion.informer(msg)
		else:
			immersion.informer("Limite de la zone de marche")
	else:
		interface.hud.avis(msg)

func _input(e: InputEvent) -> void:
	if mesure_pc>=0 and e is InputEventKey and e.pressed and e.keycode==KEY_ESCAPE:
		_fermer(2)
		return
	if termine or profil==null or (test and not commande_forcee):
		return
	if e is InputEventKey and e.pressed and not e.echo:
		if e.keycode==KEY_F9:
			_capture()
			return
		if e.keycode==KEY_F3:
			_modifier("infos",not interface.options.infos)
			if attente and interface.page=="options":
				interface.ouvrir("options")
			return
		if e.keycode==KEY_ESCAPE:
			if vr:
				immersion.menu(not immersion.en_menu)
			elif not attente:
				_menu("accueil")
			elif interface.page!="accueil" or demarre:
				_action("retour")
			get_viewport().set_input_as_handled()
			return
		if vr: return
		if e.keycode==KEY_ENTER and e.alt_pressed:
			_modifier("plein_ecran",not interface.options.plein_ecran)
			get_viewport().set_input_as_handled()
			return
		if not attente and e.keycode in [KEY_TAB,KEY_V] and not e.alt_pressed and not e.meta_pressed and not e.ctrl_pressed:
			interface.carte_en_jeu(e.keycode==KEY_V,false)
			get_viewport().set_input_as_handled()
			return
		if e.keycode==KEY_TAB and attente and interface.page=="plan":
			interface.onglet_carte(-1 if e.shift_pressed else 1)
			get_viewport().set_input_as_handled()
			return
		if e.keycode==KEY_TAB and attente and interface.page=="options":
			interface._onglet(interface.onglet+(-1 if e.shift_pressed else 1))
			get_viewport().set_input_as_handled()
			return
		if e.keycode==KEY_I and attente and interface.page=="plan":
			interface.basculer_plan()
			get_viewport().set_input_as_handled()
			return
		if e.keycode==KEY_M:
			if attente and interface.page=="plan": _action("retour")
			else: _menu("plan")
			return
		if e.keycode==KEY_F and (not attente or interface.page=="accueil"):
			_action("libre")
			return
		if not attente and e.keycode==KEY_L and passages.actif():
			passages.basculer_lanterne()
			return
		if not attente and e.keycode==KEY_E and not joueur.libre:
			passages.demander()
			return
		if not attente and e.keycode==KEY_R:
			_repere(Marche.DEPART)
			return
		if not attente and e.keycode==KEY_F2:
			interface.visible = not interface.visible
			return
		if not attente and e.keycode==KEY_F6:
			_modifier("soir",0.0 if profil.donnees.soir>.5 else 1.0)
			return
	if vr: return
	if e is InputEventJoypadButton and e.pressed:
		if not attente and e.button_index in [JOY_BUTTON_X,JOY_BUTTON_RIGHT_STICK]:
			interface.carte_en_jeu(e.button_index==JOY_BUTTON_RIGHT_STICK,true)
			get_viewport().set_input_as_handled()
			return
		if attente and interface.page=="plan" and e.button_index==JOY_BUTTON_X:
			interface.basculer_plan()
			get_viewport().set_input_as_handled()
			return
		if attente and interface.page=="plan" and e.button_index in [JOY_BUTTON_LEFT_SHOULDER,JOY_BUTTON_RIGHT_SHOULDER]:
			interface.onglet_carte(-1 if e.button_index==JOY_BUTTON_LEFT_SHOULDER else 1)
			get_viewport().set_input_as_handled()
			return
		if e.button_index==JOY_BUTTON_START or (attente and e.button_index==JOY_BUTTON_B):
			if attente:
				if demarre or interface.page!="accueil":
					_action("retour")
			else: _menu("accueil")
			get_viewport().set_input_as_handled()
			return
		if not attente and e.button_index==JOY_BUTTON_DPAD_UP and passages.actif():
			passages.basculer_lanterne()
			return
		if not attente and e.button_index==JOY_BUTTON_B:
			passages.demander()
			return
		if not attente and e.button_index==JOY_BUTTON_Y:
			joueur.basculer()
			return
		if not attente and e.button_index==JOY_BUTTON_BACK:
			_menu("plan")
			return
	if not attente:
		joueur.commande(e)

func _notification(quoi: int) -> void:
	if quoi==NOTIFICATION_WM_CLOSE_REQUEST:
		_fermer()
	if not is_inside_tree() or not is_node_ready() or termine or test or vr:
		return
	if quoi==NOTIFICATION_APPLICATION_FOCUS_OUT:
		neutre = true
		if not attente:
			_menu("accueil")
		son.regler(profil.donnees.son,false)
		Engine.max_fps = 12
		journal.ecrire("arriere_plan",{},true)
	if quoi==NOTIFICATION_APPLICATION_FOCUS_IN:
		neutre = false
		son.regler(interface.options.son,true)
		Engine.max_fps = 30 if attente else profil.donnees.limite
		journal.ecrire("premier_plan")

# Seule la Window reçoit la notification native de redimensionnement.
# Son signal couvre aussi l’agrandissement et le passage en plein écran.
func _taille_modifiee() -> void:
	if termine or vr or not is_inside_tree(): return
	var s:=get_window().size
	if s.x<=0 or s.y<=0: return
	journal.ecrire("fenetre",{"largeur":s.x,"hauteur":s.y})
	redimensionnement=Time.get_ticks_msec()+300

func _adapter_resolution() -> void:
	redimensionnement = 0
	if vr: return
	if edition!=null:
		edition.donnees.echelle=edition.echelle_pour(interface.taille_prevue())
		if interface.onglet==0: interface.ouvrir("options")
		else: interface.estimer()
	if not profil.donnees.auto_echelle: return
	var initiale: int = profil.donnees.echelle
	profil.resolution(get_viewport(),false)
	if initiale != profil.donnees.echelle:
		journal.ecrire("resolution_auto",{"avant":initiale,"apres":profil.donnees.echelle})


func _physics_process(dt: float) -> void:
	if termine or attente: return
	if not vr and passages.transition(dt): return
	if not passages.actif(): village.logis.portes(joueur.position,dt)
	if vr:
		immersion.physique(dt)
	else:
		joueur.ecran(dt,commande_test if test else null)
	if not passages.actif(): village.prairie.passage(joueur.global_position,joueur.velocity)

func _lieux() -> void:
	var p := joueur.mobile.global_position if joueur.libre else joueur.position
	var mini := 1.0
	if passages.actif():
		var chambre:=passages.lieu(p)
		if chambre!=dernier_lieu:
			dernier_lieu=chambre
			if not chambre.is_empty() and interface.hud.depuis<=0.: interface.hud.lieu(chambre)
		return
	var nom:String=village.logis.nom(p)
	if nom.is_empty(): nom=village.plateau.tables.nom(p)
	if nom.is_empty() and p.y>=49.: nom=village.plateau.hauts.nom(p)
	if nom.is_empty() and p.y-village.altitude(p,true)<24.:
		for lieu in village.donnees.sites:
			var r: float = lieu[4] if lieu.size()>4 else 13.0
			match str(lieu[0]):
				"horunka": r = 9.
				"champs": r = 35.
				"verger","pature":r=27.
				"porte-bois":r=12.
			var d := Vector2(p.x-lieu[2],p.z-lieu[3]).length()/r
			if d<mini:
				nom = lieu[1]
				mini = d
	if nom!=dernier_lieu:
		dernier_lieu = nom
		if not nom.is_empty():
			if interface.hud.depuis<=0.0:
				interface.hud.lieu(nom)
			journal.ecrire("lieu",{"titre":nom,"position":joueur.coordonnees(p)})

func _etat() -> Dictionary:
	var cam := get_viewport().get_camera_3d()
	var pos := cam.global_position if cam else Vector3.ZERO
	var angles := cam.global_rotation_degrees if cam else Vector3.ZERO
	var mode := "Menu" if attente else ("VR" if vr else ("Vol" if joueur.libre else "Marche"))
	var taille := profil.dimensions(get_window().size) if not vr else Vector2i.ZERO
	var etat := {"mode":mode,"profil":profil.profil,"qualite":profil.donnees.qualite,
		"position":joueur.coordonnees(pos),"angles":joueur.coordonnees(angles),
		"pieds":joueur.coordonnees(joueur.position),"vitesse":snappedf(vitesse_vue,.01),
		"distance_m":snappedf(joueur.distance,.01),"sol":joueur.is_on_floor(),
		"chocs":joueur.nbr_collisions,"horizon":profil.donnees.horizon,
		"detail":profil.donnees.detail,"portees":Portees.bilan(profil.donnees),
		"echelle":profil.donnees.echelle,"msaa":profil.donnees.aa,
		"auto_echelle":profil.donnees.auto_echelle,"filtre":get_viewport().scaling_3d_mode,
		"soiree":profil.donnees.soir,"lieu":dernier_lieu,"limite":Engine.max_fps,
		"echelle_vue":get_viewport().scaling_3d_scale,"focus":not neutre,
		"secteurs":village.couvert.bilan(),"rameaux":village.frondaison.nombre,
		"rameaux_hors_champ":village.frondaison.hors_champ,
		"plantes_proches":village.frondaison.semis,"rameaux_us":village.frondaison.dernier_cout_us}
	if test or journal.trace:
		etat["plateau"]=village.plateau.bilan()
		if passages.actif():
			etat["passage"]=passages.site
			etat["plateau"]=passages.plateau()
			etat["niveau_tour"]=passages.niveau
		etat["mixage"]=son.bilan()
	if vr and immersion!=null:
		etat["xr"] = immersion.etat()
	else:
		etat["rendu_estime"]=[taille.x,taille.y]
		etat["echantillons_estimes"]=profil.echantillons(get_window().size)
		etat["modification_en_cours"]=edition!=null
	return etat

func _process(dt: float) -> void:
	if termine: return
	if ecriture.is_started() and not ecriture.is_alive():
		_conclure_capture(ecriture.wait_to_finish())
	if not attente and not vr: joueur.presenter()
	if redimensionnement > 0 and Time.get_ticks_msec() >= redimensionnement:
		_adapter_resolution()
	if not premier_rendu:
		premier_rendu = true
		presentation_des_mesures()
	var cam := get_viewport().get_camera_3d()
	if cam:
		var v := cam.global_position.distance_to(position_precedente)/maxf(.001,dt)
		vitesse_vue = lerpf(vitesse_vue,minf(v,480.0),minf(1.,dt*7.))
		position_precedente = cam.global_position
		if passages.actif(): passages.suivre(position_precedente)
		var abrite:bool=passages.canaux.abrite(position_precedente) if passages.canaux else passages.foret.abrite(position_precedente) if passages.foret else (not passages.vallee and (passages.actif() or not village.logis.nom(position_precedente).is_empty()))
		son.suivre(position_precedente,dt,abrite)
	if journal.image(_etat):
		interface.hud.info = journal.dernier
		if not journal.etat_erreur.is_empty():
			interface.hud.erreur = "Journal local indisponible    ·    "+journal.etat_erreur
		if vr and immersion:
			var info := journal.dernier
			immersion.etat_stats = "%.1f i/s   ·   P95 %.1f ms   ·   GPU %.2f ms"%[info.fps,info.p95_ms,info.rendu_gpu_ms]
			immersion.etat_stats += "\nVue %s   ·   Détail %s"%[Portees.libelle(info.horizon),Portees.indications(info)]
	if vr and immersion:
		immersion.afficher(dt)
	else:
		var hud := interface.hud
		hud.temps -= dt
		hud.depuis -= dt
		hud.mode_libre = joueur.libre
		hud.angle = joueur.cap
		hud.distance = 0. if passages.actif() else village.plateau.RAYON-village.plateau.distance_bord(joueur.position)
		localisation -= dt
		if not attente and localisation<=0.0:
			_lieux()
			localisation = .39
		delai_hud -= dt
		if not attente and hud.guide and not joueur.libre:
			hud.guide.suivre(Vector2(joueur.position.x,joueur.position.z))
			if hud.guide.terme(joueur.position,village):
				var terme:String=hud.guide.but
				hud.guide=null
				hud.lieu(terme)
				hud.avis("Fin du tracé    ·    M   Carte du plateau")
				journal.ecrire("fin_promenade",{"lieu":terme})
		if not attente and interface.mini and interface.mini.is_visible_in_tree():
			if joueur.libre:
				interface.mini.suivre(joueur.mobile.global_position,joueur.mobile.rotation.y,hud.guide)
			else:
				interface.mini.suivre(joueur.position,joueur.cap,hud.guide)
		if hud.boussole or hud.guide or delai_hud<=0.0:
			if hud.technique: hud.courbe = journal.serie
			hud.queue_redraw()
			delai_hud = .066

func presentation_des_mesures() -> void:
	if DisplayServer.get_name()!="headless":
		await RenderingServer.frame_post_draw
	if not termine:
		journal.ecrire("premier_rendu",_etat(),true)

# Seule la copie depuis le GPU doit passer par le thread de rendu.
# Une seule image en vol, même si F9 est maintenu ou pressé en rafale.
func _capture() -> void:
	if capture_en_cours or DisplayServer.get_name()=="headless": return
	capture_en_cours = true
	await RenderingServer.frame_post_draw
	if termine:
		capture_en_cours = false
		return
	var dossier := "user://controle/"+journal.id+"/" if test else "user://captures/"
	var nom := "aincrad_"+Time.get_datetime_string_from_system().replace(":","-")+"_"+str(Time.get_ticks_msec())+".png"
	debut_capture_us = Time.get_ticks_usec()
	var im := get_viewport().get_texture().get_image()
	donnee_capture = _etat()
	donnee_capture.merge({"fichier":nom,"fov":profil.donnees.fov,
		"extraction_ms":(Time.get_ticks_usec()-debut_capture_us)*.001})
	var err := DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(dossier))
	if err!=OK or not im or im.is_empty():
		_conclure_capture(err if err!=OK else ERR_CANT_CREATE)
		return
	donnee_capture["taille_png"] = [im.get_width(),im.get_height()]
	err = ecriture.start(_enregistrer_png.bind(im,dossier+nom),Thread.PRIORITY_LOW)
	if err!=OK: _conclure_capture(im.save_png(dossier+nom))

func _enregistrer_png(im: Image, chemin: String) -> int:
	return im.save_png(chemin)

func _conclure_capture(err: int) -> void:
	donnee_capture["temps_total_ms"] = (Time.get_ticks_usec()-debut_capture_us)*.001
	donnee_capture["erreur"] = error_string(err)
	journal.ecrire("capture",donnee_capture,true)
	capture_en_cours = false
	if not termine and is_inside_tree():
		_conseil("Capture enregistrée    ·    F3   diagnostic" if err==OK else "Capture indisponible")

func _fermer(code := 0) -> void:
	if termine: return
	termine = true
	if profil:
		var sauvegarde:=_sauver()
		var fin:=profil.fin_rendu(sauvegarde)
		if sauvegarde==OK and fin!=OK: journal.ecrire("erreur_suivi",{"code":error_string(fin)})
	if not test:
		Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
	if ecriture.is_started(): _conclure_capture(ecriture.wait_to_finish())
	journal.fermer()
	son.eteindre()
	# Les boucles WAV sont libérées par la table de mixage au fil des tampons.
	# La durée simulée peut s'écouler en une image après une capture lente,
	# ou en quelques ms avec --fixed-fps. Laisser passer du temps réel.
	var delai:=clampi(82+ceili(AudioServer.get_time_to_next_mix()*1000.),100,220)
	var fin_audio:=Time.get_ticks_msec()+delai
	var sans_ecran:=DisplayServer.get_name()=="headless"
	for i in 2: await get_tree().process_frame
	while Time.get_ticks_msec()<fin_audio:
		if sans_ecran: OS.delay_msec(2)
		await get_tree().process_frame
	get_tree().quit(code)

func _exit_tree() -> void:
	termine = true
	if ecriture.is_started(): _conclure_capture(ecriture.wait_to_finish())
	journal.fermer()
	if anomalies!=null: OS.remove_logger(anomalies)
	if DisplayServer.get_name()!="headless":
		# Godot #126038. Après la sortie des enfants, laisser les travaux
		# graphiques déjà en file passer avant la fin des fils du moteur.
		# Attendre que le pool atteigne le repère à priorité basse avant
		# de le récupérer, sinon le fil principal peut l’exécuter lui-même.
		var repere:=WorkerThreadPool.add_task(Time.get_ticks_msec,false,"Fin du rendu")
		if repere>=0:
			var limite:=Time.get_ticks_msec()+10000
			while not WorkerThreadPool.is_task_completed(repere) and Time.get_ticks_msec()<limite:
				OS.delay_msec(1)
			WorkerThreadPool.wait_for_task_completion(repere)

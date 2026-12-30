extends Node3D
## OpenXR sur PC. Ni déplacement de tête synthétique, ni rotation de tangage imposée.

signal fait(nom: String, data: Dictionary)
signal regler(cle: String, valeur: Variant)
signal rendu_valide(modifications: Dictionary)
signal retour_ecran
signal quitter

const Prefs = preload("res://preferences.gd")
const Portees = Prefs.Portees
const Marche = preload("res://marche.gd")
const Guide = preload("res://plateau/guide.gd")
const ANGLES = Prefs.ANGLES
const CHOIX = ["Reprendre", "Déplacement", "Rotation", "Main de visée", "Téléportation", "Qualité",
	"Visibilité", "Plein détail", "Échelle", "Diagnostic", "Recentrer", "Tracés de contrôle", "Cité du Départ", "Destinations", "Quitter"]
const TRACES_ATELIER := 11
const VERT = Color("7affce")
const ROUGE = Color("ff896b")
const BANDEAU = Vector2(.876,.133)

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
var fond_lieu: MeshInstance3D
var interface_active := false
var en_menu := false
var simulation := false
var choix := 0
var destinations := false
var banc_itineraires := false  # Activé uniquement depuis l’outil de contrôle XR.
var promenades := false
var famille := 1
var parcours := 0
var apercu: Guide
var prochaine: Guide
var guide: Guide
var carnet := Node3D.new()
var pages: Array[Label3D] = []
var surbrillance: MeshInstance3D
var boussole := Node3D.new()
var aiguille := MeshInstance3D.new()
var indication := Label3D.new()
var duree_cap := 0.
var region := 0
var ligne := 0
var voyage := -1
var voile_pret := false
var axe_actif := true
var repetition := 0
var delai := 0.
var edition: Prefs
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
	casque.far = Portees.SANS_LIMITE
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
		"teleportations":sauts,"obstacle_tete":collision_tete,"promenade":guide.but if guide else ""}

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

func _etiquette(titre: Label3D, cote: int, y: float, teinte: Color, support: Node3D) -> void:
	titre.modulate = teinte
	titre.outline_size = 3
	titre.font_size = cote
	titre.pixel_size = .001
	titre.shaded = false
	titre.position = Vector3(0,y,.006)
	titre.no_depth_test = true
	titre.render_priority = 89
	support.add_child(titre)

func _fond(taille: Vector2, opacite:=1.) -> MeshInstance3D:
	var plaque:=MeshInstance3D.new()
	var forme:=QuadMesh.new()
	forme.size=taille
	plaque.mesh=forme
	var fond:=_matiere(Color(Color("092a31"),opacite),true)
	fond.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
	fond.render_priority=85
	plaque.material_override=fond
	plaque.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	return plaque

func _boussole() -> void:
	add_child(boussole)
	boussole.add_child(_fond(BANDEAU,.89))
	_etiquette(indication,42,.0,Color("fff3d3"),boussole)
	indication.position.x=.047
	var forme:=ImmediateMesh.new()
	var teinte:=_matiere(Color("90f5d2"),true)
	teinte.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
	teinte.render_priority=88
	forme.surface_begin(Mesh.PRIMITIVE_TRIANGLES)
	for x in [-.025,.025]:
		forme.surface_add_vertex(Vector3(0.,.039,0.))
		forme.surface_add_vertex(Vector3(x,-.027,0.))
		forme.surface_add_vertex(Vector3(0.,-.015,0.))
	forme.surface_end()
	aiguille.mesh=forme
	aiguille.material_override=teinte
	aiguille.position=Vector3(-.38,0.,.006)
	aiguille.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	boussole.add_child(aiguille)
	boussole.hide()

func _suivre_promenade(dt: float) -> void:
	if not guide: return
	if en_menu or collision_tete or not interface_active or joueur.libre:
		boussole.hide()
		return
	var p:=joueur.position
	guide.suivre(Vector2(p.x,p.z))
	if guide.terme(p,joueur.paysage):
		var terme:=guide.but
		guide=null
		boussole.hide()
		duree_cap=0.
		fait.emit("xr_fin_promenade",{"lieu":terme})
		informer(terme+"    ·    Fin du tracé",3.2,true)
		return
	duree_cap=maxf(0.,duree_cap-dt)
	boussole.visible=duree_cap>0. and not viser and not voile.visible
	if not boussole.visible: return
	# Suivre seulement le cap du casque. Le joueur reste libre de regarder
	# au-dessus du repère ou de l'écarter immédiatement avec A.
	_devant(boussole,1.62,-.51)
	var regard:=boussole.global_basis.z
	aiguille.rotation.z=wrapf(guide.direction-atan2(regard.x,regard.z),-PI,PI)
	var message:=guide.indication()
	if indication.text!=message:
		aiguille.visible=guide.denivele==0.
		indication.position.x=.047 if aiguille.visible else 0.
		indication.modulate=Color("fff3d3" if aiguille.visible else "ffda8b")
		indication.text=message
		aiguille.material_override.albedo_color=Color("ffda8b" if guide.ecart>10. else "90f5d2")

func _menu() -> void:
	_boussole()
	add_child(panneau)
	panneau.add_child(_fond(Vector2(1.35,1.16)))
	_etiquette(texte,38,.035,Color("fff3d3"),panneau)
	_etiquette(legende,34,-.48,Color("90f5d2"),panneau)
	_carnet()
	panneau.hide()
	instruction.font_size = 36
	instruction.pixel_size = .001
	instruction.modulate = Color("ffefd1")
	instruction.outline_size = 8
	instruction.no_depth_test = true
	instruction.render_priority = 79
	add_child(instruction)
	fond_lieu=_fond(BANDEAU,.89)
	fond_lieu.position.z=-.004
	fond_lieu.material_override.render_priority=78
	instruction.add_child(fond_lieu)
	fond_lieu.hide()
	instruction.hide()

func _devant(objet: Node3D, distance: float, hauteur: float) -> void:
	var direction := -casque.global_basis.z
	direction.y = 0.
	if direction.length() < .05:
		direction = -origine.global_basis.z
	direction = direction.normalized()
	objet.global_position = casque.global_position + direction*distance+Vector3.UP*hauteur
	objet.look_at(casque.global_position,Vector3.UP,true)

func informer(titre: String, secondes := 3.2, lieu := false) -> void:
	fond_lieu.visible = lieu
	instruction.font_size = 42 if lieu else 36
	instruction.text = titre
	duree_legende = secondes
	instruction.visible = not en_menu
	if lieu: _devant(instruction,1.62,-.51)
	else: _devant(instruction,1.76,-.218)

func _nom_repere(index: int) -> String:
	return "Place d’Horunka" if index==0 else Marche.titre(index)

func _texte_destinations() -> void:
	var groupe: Array=Marche.REGIONS[region]
	var lieux: Array=groupe[1]
	var titre:="‹    %s    ·    %d / %d    ›"%[groupe[0],region+1,Marche.REGIONS.size()]
	var lignes:=PackedStringArray(["D E S T I N A T I O N S",titre,""])
	for i in lieux.size():
		var nom:=_nom_repere(lieux[i])
		lignes.append(_ligne(nom,i==ligne))
	texte.text="\n".join(lignes)
	legende.modulate=Color("90f5d2")
	legende.text="Stick droit    •    Gauche et droite pour changer de région\nHaut et bas pour choisir    •    A voyager    •    B retour"

func _choisir_lieu(v: Vector2) -> void:
	if absf(v.x)>absf(v.y):
		region=posmod(region+int(signf(v.x)),Marche.REGIONS.size())
		ligne=0
	else:
		ligne=posmod(ligne-int(signf(v.y)),Marche.REGIONS[region][1].size())
	_texte_destinations()

func _ligne(nom: String, selection: bool) -> String:
	return "›    "+nom+"    ‹" if selection else nom

func _carnet() -> void:
	panneau.add_child(carnet)
	surbrillance=_fond(Vector2(1.17,.078))
	surbrillance.material_override.albedo_color=Color("164e55")
	surbrillance.material_override.render_priority=86
	surbrillance.position.z=.003
	carnet.add_child(surbrillance)
	# Un titre, les parcours de la famille et un arrêt facultatif.
	var nombre:=0
	for groupe: Array in Guide.CHOIX: nombre=maxi(nombre,groupe.size())
	for i in nombre+2:
		var ligne_texte:=Label3D.new()
		_etiquette(ligne_texte,44,0.,Color("fff3d3"),carnet)
		pages.append(ligne_texte)
	carnet.hide()

func _ligne_parcours(i: int, nom: String, y: float, taille: int, teinte: Color, choisi:=false) -> void:
	var titre:=pages[i]
	titre.visible=true
	titre.text=nom
	titre.position.y=y
	titre.font_size=taille
	titre.modulate=teinte
	if choisi: surbrillance.position.y=y

func _meme_parcours() -> bool:
	return guide!=null and famille==guide.groupe and parcours==guide.indice

func _texte_promenades() -> void:
	texte.hide()
	carnet.show()
	for titre in pages: titre.hide()
	var or_pale:=Color("ffda8b")
	var encre:=Color("fff3d3")
	var eau:=Color("90f5d2")
	if apercu:
		_ligne_parcours(0,"‹    "+("Retour" if apercu.inverse else "Aller")+"    ›",.464,51,or_pale)
		_ligne_parcours(1,"D É P A R T",.303,32,eau)
		_ligne_parcours(2,apercu.depart,.219,56,encre)
		_ligne_parcours(3,"A R R I V É E",.076,32,eau)
		_ligne_parcours(4,apercu.but,-.008,56,encre)
		_ligne_parcours(5,Guide.mesure(apercu.longueur),-.151,46,or_pale)
		var halte:=apercu.a_voir(options.horizon)
		if not halte.is_empty(): _ligne_parcours(7,halte,-.232,35,encre)
		var reprendre:=_meme_parcours() and guide.inverse==apercu.inverse
		var action:="Reprendre ici" if reprendre else "Rejoindre le départ"
		_ligne_parcours(6,"A    "+action,-.325,42,eau,true)
		legende.text="Gauche et droite    •    Inverser le sens      B    •    Retour\nEn chemin, A affiche ou masque la boussole"
	else:
		var titre:="‹    %s    ·    %d / %d    ›"%[Guide.GROUPES[famille],famille+1,Guide.GROUPES.size()]
		_ligne_parcours(0,titre,.464,51,or_pale)
		var chemins:Array=Guide.CHOIX[famille]
		for i in chemins.size():
			var chemin: Array=chemins[i]
			var nom:String=chemin[0]+"    ·    "+chemin[1]
			_ligne_parcours(i+1,nom,.32-.082*i,44,eau if parcours==i else encre,parcours==i)
		if guide:
			_ligne_parcours(chemins.size()+1,"Arrêter le suivi",-.365,40,or_pale,parcours==chemins.size())
		var action:="Arrêter ici" if parcours==chemins.size() else "Choisir le sens"
		legende.text="Gauche et droite    •    Famille       Haut et bas    •    Parcours\nA    "+action+"    •    B    Retour"
	legende.modulate=eau

func _preparer_sens(retour: bool) -> void:
	# L’aperçu reste indépendant du trajet en cours jusqu’à la validation.
	apercu=Guide.new()
	apercu.preparer(joueur.paysage.plateau.reseau,famille,parcours,retour)

func _choisir_promenade(v: Vector2) -> void:
	var horizontal:=absf(v.x)>absf(v.y)
	if apercu:
		if not horizontal: return
		_preparer_sens(not apercu.inverse)
	elif horizontal:
		famille=posmod(famille+int(signf(v.x)),Guide.GROUPES.size())
		parcours=0
	else:
		var nombre:int=Guide.CHOIX[famille].size()+int(guide!=null)
		parcours=posmod(parcours-int(signf(v.y)),nombre)
	_texte_promenades()

func _valider_promenade() -> void:
	axe_actif=false
	if apercu:
		if _meme_parcours() and guide.inverse==apercu.inverse:
			menu(false,false)
			duree_cap=6.
		else:
			_voyager(-1,apercu)
	elif parcours==Guide.CHOIX[famille].size():
		fait.emit("xr_arret_promenade",{"vers":guide.but})
		guide=null
		parcours=0
		menu(false,false)
	else:
		_preparer_sens(_meme_parcours() and guide.inverse)
		_texte_promenades()

func _voyager(index: int, piste: Guide=null) -> void:
	prochaine=piste
	voyage=index
	voile_pret=false
	panneau.hide()
	instruction.hide()
	_annuler()
	joueur.velocity=Vector3.ZERO

func _texte_menu() -> void:
	carnet.hide()
	texte.show()
	var rendu := edition.donnees if edition else options
	var notes := PackedStringArray()
	if rendu.detail>rendu.horizon:
		notes.append("Plein détail limité à "+Portees.libelle(rendu.horizon))
	var plein:=Portees.detail(rendu)
	var lourd:bool = plein>=100. or rendu.horizon>1800 or rendu.qualite>2
	if lourd: notes.append("Plein détail   ·   Charge élevée" if plein>0. and notes.is_empty() else "Charge élevée")
	elif plein>0.: notes.append("Plein détail   ·   Charge accrue sur toute la vue")
	legende.modulate = Color("ffb382") if lourd or plein>0. else Color("90f5d2")
	legende.text = ("Y rappeler le préréglage" if choix==5 else "Stick droit")+"   •   A valider   •   X appliquer   •   B annuler"
	if not notes.is_empty(): legende.text += "\n"+"    ·    ".join(notes)
	var valeurs := ["","Glissé" if options.fluidite else "Téléportation","%d°"%options.angle,
		"Gauche" if options.main_gauche else "Droite","%.0f m"%options.distance_vr,
		Prefs.nom_qualite(rendu,false),Portees.libelle(rendu.horizon),Portees.libelle(rendu.detail),"%d %%"%rendu.echelle,
		"Visible" if options.infos else "Masqué","",("Vers "+guide.but) if guide else "","","",""]
	var lignes := PackedStringArray(["P R E M I E R    P L A T E A U",""])
	for i in CHOIX.size():
		if i==TRACES_ATELIER and not banc_itineraires: continue
		var s: String = CHOIX[i]
		if not valeurs[i].is_empty():
			s += "    ·    "+valeurs[i]
		lignes.append(_ligne(s,i==choix))
	texte.text = "\n".join(lignes)

# Une seule mise à jour des secteurs, même après un long défilement.
# Les commandes de déplacement et le diagnostic restent immédiats.
func _appliquer_rendu() -> void:
	repetition = 0
	if not edition: return
	var modifications := {}
	for cle in Prefs.RENDU:
		if options[cle]!=edition.donnees[cle]:
			modifications[cle] = edition.donnees[cle]
	if not modifications.is_empty(): rendu_valide.emit(modifications)

func menu(actif: bool, appliquer := true) -> void:
	if voyage>=0 or prochaine: return
	if actif and not edition:
		edition = Prefs.new(true)
		edition.profil = "vr"
		edition.donnees = options.duplicate()
	elif not actif:
		repetition = 0
		if appliquer: _appliquer_rendu()
		edition = null
		pivot_libre = false
	destinations = false
	promenades = false
	apercu = null
	duree_cap = 0.
	boussole.hide()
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
		# Rendre la place aux mesures courantes dès la prochaine image.
		duree_legende=0.

func _action(nom: String, main: XRController3D) -> void:
	if not interface_active or voyage>=0 or prochaine:
		return
	if nom == "menu_button" or (nom == "ax_button" and main==gauche):
		menu(not en_menu)
	elif en_menu:
		if nom=="ax_button" and main==droite:
			_modifier(1,true)
		if nom=="by_button" and main==gauche and choix==5 and edition and not (destinations or promenades):
			edition.qualite(edition.donnees.qualite)
			repetition=0
			_texte_menu()
		if nom=="by_button" and main==droite:
			if apercu:
				apercu=null
				axe_actif=false
				_texte_promenades()
			elif destinations or promenades:
				promenades=false
				destinations=false
				axe_actif=false
				_texte_menu()
			else:
				menu(false,false)
	elif nom=="by_button" and main==gauche:
		doit_centrer = true
	elif nom=="by_button" and main==droite:
		regler.emit("fluidite",not options.fluidite)
		informer("Marche au stick" if options.fluidite else "Téléportation seule")
	elif nom=="ax_button" and main==droite:
		if guide:
			duree_cap=0. if duree_cap>0. else 6.
		else:
			informer("Gâchette    téléporter       B    marche\nX    menu       Y    recentrer",6.)

func _modifier(signe: int, valider := false) -> void:
	if promenades:
		if valider: _valider_promenade()
		return
	if destinations:
		if valider: _voyager(Marche.REGIONS[region][1][ligne])
		return
	match choix:
		0:
			if valider: menu(false)
		1: regler.emit("fluidite",not options.fluidite)
		2: regler.emit("angle",ANGLES[posmod(ANGLES.find(options.angle)+signe,ANGLES.size())])
		3: regler.emit("main_gauche",not options.main_gauche)
		4: regler.emit("distance_vr",clampf(options.distance_vr+signe,3.,15.))
		5,6,7,8:
			if valider:
				_appliquer_rendu()
			elif edition:
				var rendu := edition.donnees
				match choix:
					5:
						var niveau := clampi(rendu.qualite+signe,0,Portees.MAXIMUM)
						if niveau!=rendu.qualite: edition.qualite(niveau)
					6: rendu.horizon = Portees.cran_suivant(rendu.horizon,signe,false)
					7: rendu.detail = Portees.cran_suivant(rendu.detail,signe,true)
					8:
						rendu.echelle = clampi(rendu.echelle+5*signe,55,160)
						rendu.auto_echelle = false
		9: regler.emit("infos",not options.infos)
		10:
			if valider:
				doit_centrer = true
				menu(false,false)
		TRACES_ATELIER:
			if valider and banc_itineraires:
				promenades=true
				axe_actif=false
				if guide:
					famille=guide.groupe
					parcours=guide.indice
				elif parcours>=Guide.CHOIX[famille].size():
					# L’arrêt de la promenade précédente ne figure plus dans la liste.
					parcours=0
				_texte_promenades()
				return
		12:
			if valider: _voyager(Marche.DEPART)
		13:
			if valider:
				destinations=true
				axe_actif=false
				_texte_destinations()
				return
		14:
			if valider: quitter.emit()
	_texte_menu()

func _naviguer(v: Vector2,dt := 0.) -> void:
	if v.length()<.32:
		axe_actif = true
		repetition = 0
	elif axe_actif and v.length()>.67:
		axe_actif = false
		if promenades:
			_choisir_promenade(v)
		elif destinations:
			_choisir_lieu(v)
		elif abs(v.y)>abs(v.x):
			choix = posmod(choix-int(signf(v.y)),CHOIX.size())
			if choix==TRACES_ATELIER and not banc_itineraires:
				choix = posmod(choix-int(signf(v.y)),CHOIX.size())
			_texte_menu()
		else:
			_modifier(int(signf(v.x)))
			if choix in [6,7]:
				repetition = int(signf(v.x))
				delai = .45
	elif repetition!=0:
		if v.x*repetition<.67 or absf(v.y)>absf(v.x):
			repetition = 0
			return
		delai -= dt
		if delai<=0.:
			delai = .08
			_modifier(repetition)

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
	# Sous un tablier, la profondeur se juge au niveau du pied.
	cible.y=p.y
	if not joueur.paysage.praticable(cible):
		return true
	joueur.move_and_collide(d)
	var mouvement := joueur.global_position-p
	origine.global_position -= Vector3(mouvement.x,0,mouvement.z)
	return (d-mouvement).length() > .119

func _sol_de_bond(solide: CollisionObject3D, cible: Vector3) -> bool:
	if solide.collision_layer==1: return true
	if solide.collision_layer!=4: return false
	# La couche des marches comprend aussi les perrons des maisons.
	# N’accepter que les appuis du chemin à la cote de leur surface.
	var plateau:Node3D=joueur.paysage.plateau
	var cote:float=-INF
	if plateau.ouvrages and plateau.ouvrages.is_ancestor_of(solide):
		cote=plateau.ouvrages.escalier(cible)
	elif plateau.dalhari and plateau.dalhari.is_ancestor_of(solide):
		cote=plateau.belvedere(cible)
		if not is_finite(cote): cote=plateau.dalhari.palier(cible)
	return absf(cote-cible.y)<.004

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
			if solide and impact.normal.y>.84 and _sol_de_bond(solide,arrive):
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
			duree_cap=0.
			_annuler()
			return
	if not initialise and casque.position.y > .31:
		initialise = true
		centrer()
		informer("Gâchette    téléporter       B    marche\nX    menu       Y    recentrer",7.5)
	if not initialise:
		return
	if voyage>=0 or prochaine:
		# Une image opaque précède la préparation du lieu. Garder la hauteur
		# mesurée du casque et recentrer uniquement l’origine du suivi.
		if not voile_pret: return
		var index:=voyage
		voyage=-1
		guide=prochaine
		prochaine=null
		# A confirme le voyage. Le choix du lieu ou du départ n’a pas
		# d’avertissement de charge pour un éventuel aperçu graphique.
		menu(false,false)
		if guide:
			var debut:=guide.points[0]
			joueur.placer(Vector3(debut.x,0.,debut.y),guide.direction,0.)
		else:
			joueur.repartir(index)
		centrer()
		cligne=.23
		sauts+=1
		collision_tete=false
		if guide:
			instruction.hide()
			duree_legende=0.
			fait.emit("xr_promenade",{"de":guide.depart,"vers":guide.but,"longueur_m":guide.longueur})
			duree_cap=6.
		else:
			fait.emit("xr_repere",{"index":index,"lieu":_nom_repere(index)})
			informer(_nom_repere(index),3.2,true)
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
		_naviguer(d,dt)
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
	if voyage>=0 or prochaine:
		voile.show()
		voile.material_override.albedo_color=Color(.012,.038,.047,1.)
		voile_pret=true
		return
	cligne = maxf(0.,cligne-dt)
	voile.visible = cligne>0.0 or collision_tete
	if voile.visible:
		var mat := voile.material_override as StandardMaterial3D
		mat.albedo_color = Color(0.012,0.038,0.047,.975 if collision_tete else minf(1.,cligne*12.))
	if duree_legende>0.:
		duree_legende -= dt
	if not en_menu and duree_legende<=0.:
		if fond_lieu.visible:
			fond_lieu.hide()
			instruction.hide()
			instruction.font_size=36
		if options.infos and etat_stats!="":
			if not instruction.visible:
				_devant(instruction,1.83,-.351)
			instruction.visible = true
			instruction.text = etat_stats
		else:
			instruction.hide()
	_suivre_promenade(dt)

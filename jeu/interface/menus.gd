extends Control

signal action(nom: String)
signal ajuster(cle: String, valeur: Variant)
signal point(numero: int)

const Prefs = preload("res://preferences.gd")
const Portees = Prefs.Portees
const Marche = preload("res://marche.gd")
const Fond = preload("res://interface/ecrin.gd")
const Hud = preload("res://interface/hud.gd")
const MiniCarte = preload("res://interface/minicarte.gd")
const Carte = preload("res://interface/carte.gd")
const Guide = preload("res://plateau/guide.gd")
const Voyages = preload("res://interface/voyages.gd")
const BLANC = Color("fff7de")
const OR = Color("f5cd80")
const MENTHE = Color("8bdfcb")
const ENCRE = Color("102b33")
const CLAIR = Color("c2d5d4")
const SOURD = Color("26404a")
const FORET = Color("163b43")
const PAGES = ["Affichage","Déplacements","Réalité virtuelle","Diagnostic"]

var titre := FontVariation.new()
var texte := FontVariation.new()
var gras := FontVariation.new()
var fond := Fond.new()
var hud := Hud.new()
var mini: MiniCarte
var corps := Control.new()
var onglet := 0
var page := "accueil"
var pause := false
var avis := ""
var options := {}
var pref: RefCounted
var du_jeu: Node3D
var suivant: Control
var carte: Control
var promenades:=false
const Seuils=preload("res://plateau/passages.gd")
const SITES=["Grotte","Medai","Tour","Urbus","Zumfut","Rovia"]
const TITRES=["Grotte d’Horunka","Ruines de Medai","Tour du labyrinthe","002   ·   Urbus","003   ·   Zumfut","004   ·   Rovia"]
var passages:Node3D
var souterrain:=""
var montrer_trace:=true
var bouton_passages:Button
var vue_urbus:Button
# Les indices stables sont ceux du plan et gardent le même numéro sur
# la carte, dans la liste et dans la légende de la vue de région.
const PARCOURS_002={"Urbus":[0,1,2,3,4,5,6,7,8],"Savane":[9,11,12,13,14],"Pâtures":[10,15,16,17,18,25,26,27,28],"Passages":[19,20,21,22,23,24],"Marome":[29,30,31,32,33,34,35,36],"Boucle sud":[37,38,39,40,41],"Cuvette":[42,43,44,45,46,47],"Forêt":[48,49,50,51,52,53,54,55],"Taran":[56,57,58,59,60,61,62,63,64],"Parvis":[65,66,67,68,69,70,71],"Mare":[72,73,74,75,76,77,78,79],"Craie":[80,81,82,83,84,85,86,87],"Levant":[88,89,90,91,92,93,94,95,96],"Faluns":[97,98,99,100,101,102,103],"Oued":[104,105,106,107,108,109,110,111],"Confins":[112,113,114,115,116,117,118,119],"Jardin":[120,121,122,123,124,125,126,127,128],"Balcon":[129,130,131]}
var lieux_002:Array[Button]=[]
var secteurs_002:Array[Button]=[]
var enregistrer_halte:Button
var retour_halte:Button
var pistes: Array[RefCounted]=[]
var famille:=1
var choix:=0
var retour:=false
var selection_trace: RefCounted
var legende: Label
var note_trace: Label
var regard: Label
var recadrer: Label
var lancer: Button
var region:=0
var reperes: Dictionary={}
var origine_plan: Label
var ligne := 0
var contenu: Control
var panneau: Control
var pied: Label
var commande: Button
var position_carte := Vector3.ZERO
var angle_carte := 0.0

func initialiser(p: RefCounted, monde: Node3D) -> void:
	pref = p
	options = pref.donnees
	du_jeu = monde
	titre.base_font = preload("res://interface/polices/CormorantGaramond.ttf")
	var poids := TextServerManager.get_primary_interface().name_to_tag("wght")
	titre.variation_opentype = {poids:600}
	texte.base_font = preload("res://interface/polices/Manrope.ttf")
	texte.variation_opentype = {poids:540}
	gras.base_font = texte.base_font
	gras.variation_opentype = {poids:700}
	hud.fonte = texte
	hud.dico = titre
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	for n: Control in [fond,corps,hud]:
		add_child(n)
		n.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	corps.mouse_filter = Control.MOUSE_FILTER_IGNORE
	resized.connect(_dimension)
	_appliquer_hud()

func _appliquer_hud() -> void:
	hud.technique = options.infos
	hud.boussole = options.boussole
	hud.afficher_visee = options.repere
	hud.queue_redraw()

func _dimension() -> void:
	if corps.visible and is_instance_valid(panneau):
		_placer()
		if page=="options": estimer()

func _placer() -> void:
	if page == "accueil":
		panneau.position = Vector2(76,(size.y-810.)*.5).round()
	else:
		panneau.position = ((size-panneau.size)*.5).round()

func _style(couleur: Color, rayon := 6, bord := Color.TRANSPARENT, largeur := 0) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = couleur
	s.set_corner_radius_all(rayon)
	s.border_color = bord
	s.set_border_width_all(largeur)
	s.content_margin_top = 3
	s.content_margin_bottom = 3
	s.content_margin_left = 15
	s.content_margin_right = 15
	return s

func _zone(parent: Control, rect: Rect2, couleur: Color) -> Panel:
	var c := Panel.new()
	c.position = rect.position
	c.size = rect.size
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	c.add_theme_stylebox_override("panel",_style(couleur,8))
	parent.add_child(c)
	return c

func _label(parent: Control, s: String, x: float, y: float, largeur: float, haut: float, px := 19, couleur := BLANC, police: Font=null, align := HORIZONTAL_ALIGNMENT_LEFT) -> Label:
	var c := Label.new()
	if s.length()>95:
		c.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	c.text = s
	c.position = Vector2(x,y)
	c.size = Vector2(largeur,haut)
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	c.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
	c.horizontal_alignment = align
	c.add_theme_color_override("font_color",couleur)
	c.add_theme_font_size_override("font_size",px)
	c.add_theme_font_override("font",police if police!=null else texte)
	parent.add_child(c)
	return c

func _bouton(parent: Control, s: String, rect: Rect2, fn: Callable, actif:=false, petit:=false) -> Button:
	var c := Button.new()
	c.text = s
	c.position = rect.position
	c.size = rect.size
	c.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	c.add_theme_font_override("font",gras)
	c.add_theme_font_size_override("font_size",16 if petit else 20)
	c.add_theme_color_override("font_color",ENCRE if actif else BLANC)
	c.add_theme_color_override("font_hover_color",ENCRE)
	c.add_theme_color_override("font_focus_color",ENCRE if actif else BLANC)
	c.add_theme_color_override("font_pressed_color",ENCRE)
	c.add_theme_color_override("font_hover_pressed_color",ENCRE)
	c.add_theme_stylebox_override("normal",_style(OR if actif else Color(SOURD,.84),5,Color(CLAIR,.15),1))
	c.add_theme_stylebox_override("hover",_style(Color("ffdd9b") if actif else MENTHE,5))
	c.add_theme_stylebox_override("pressed",_style(MENTHE,5))
	c.add_theme_stylebox_override("focus",_style(Color.TRANSPARENT,5,BLANC if actif else OR,2))
	c.pressed.connect(fn)
	parent.add_child(c)
	return c

func _nettoyer() -> void:
	for n in corps.get_children():
		corps.remove_child(n)
		n.queue_free()
	carte = null
	commande = null

func carte_en_jeu(echelle: bool, manette: bool) -> void:
	if echelle and (not mini or not mini.ouverte): return
	if not mini:
		mini=MiniCarte.new()
		hud.add_child(mini)
		mini.initialiser(du_jeu.plateau,gras)
		mini.passages=passages
		mini.afficher_trace=montrer_trace
	mini.manette=manette
	if echelle:
		mini.changer()
	else:
		mini.ouverte=not mini.ouverte
	mini.visible=mini.ouverte
	mini.queue_redraw()

func cacher() -> void:
	fond.hide()
	corps.hide()
	if carte and carte.has_method("effacer") and souterrain=="Urbus": carte.effacer()
	hud.actif = true
	if mini: mini.visible=mini.ouverte
	hud.queue_redraw()
	if get_viewport().gui_get_focus_owner()!=null:
		get_viewport().gui_release_focus()

func ouvrir(nom: String) -> void:
	options = pref.donnees
	page = nom
	fond.accueil = page=="accueil"
	fond.show()
	fond.queue_redraw()
	corps.show()
	hud.actif = false
	if mini: mini.hide()
	hud.queue_redraw()
	_nettoyer()
	if page=="accueil":
		_accueil()
	else:
		panneau = _zone(corps,Rect2(0,0,1080,728),Color("0d2832f8"))
		var retour:="Valider    Échap" if page=="options" else "Retour    Échap"
		_bouton(panneau,retour,Rect2(867,28,172,42),func():action.emit("retour"),false,true)
		if page=="options":
			_label(panneau,"A I N C R A D",39,25,399,29,14,OR,gras)
			_label(panneau,"Réglages",36,49,746,61,49,BLANC,titre)
			_options()
		else:
			_plan()
	_placer()
	if commande!=null:
		commande.grab_focus()

func _accueil() -> void:
	panneau = Control.new()
	panneau.size = Vector2(434,810)
	corps.add_child(panneau)
	_label(panneau,"P R O M E N A D E",90,75,349,32,19,OR,gras)
	_label(panneau,"DE LA CITÉ DU DÉPART À URBUS",91,107,349,25,13,CLAIR,gras)
	_label(panneau,"Aincrad",0,133,511,119,104,BLANC,titre)
	var descriptions := [
		["Reprendre" if pause else "Partir de la Cité", "jouer", "Entrée"],
		["Marche" if pause and hud.mode_libre else "Caméra libre", "libre", "F"],
		["Plan du passage" if passages and passages.actif() else "Carte du plateau","plan","M"],
		["Réglages","options",""],
		["Lancer en VR","vr","OpenXR"],
		["Quitter","quitter",""]]
	if not pause and passages and passages.halte:
		var halte:String=passages.halte.titre()
		if not halte.is_empty(): descriptions.insert(1,["Reprendre ma halte","halte",halte])
	for i in descriptions.size():
		var desc: Array = descriptions[i]
		var y := 292.+i*62. if descriptions.size()==6 else 274.+i*55.5
		var cle: String = desc[1]
		var b := _bouton(panneau,desc[0],Rect2(1,y,372,51),func():action.emit(cle),i==0)
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		var raccourci := _label(b,desc[2],266,2,88,47,14,ENCRE if i==0 else CLAIR,gras,HORIZONTAL_ALIGNMENT_RIGHT)
		b.mouse_entered.connect(func():raccourci.add_theme_color_override("font_color",ENCRE))
		b.mouse_exited.connect(func():raccourci.add_theme_color_override("font_color",ENCRE if cle=="jouer" else CLAIR))
		if i == 0:
			commande = b
	if not avis.is_empty():
		var avertissement := _label(panneau,avis,2,665,493,91,16,OR)
		avertissement.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	else:
		_label(panneau,"ZQSD    Déplacer      •      Souris    Regarder",3,678,463,35,16,CLAIR)
		_label(panneau,"Maj    Courir      •      Espace    Sauter      •      Tab    Mini-carte",3,708,490,32,16,CLAIR)
	_label(panneau,"v"+str(ProjectSettings.get_setting("application/config/version"))+"     /     "+Prefs.LIBELLES[Prefs.PROFILS.find(pref.profil)],2,759,432,26,14,Color("bed1cf"))
	var a := _label(corps,"F3     Performances",0,0,239,29,15,BLANC,gras,HORIZONTAL_ALIGNMENT_RIGHT)
	a.set_anchors_preset(Control.PRESET_BOTTOM_RIGHT)
	a.offset_left = -281
	a.offset_top = -59
	a.offset_right = -42
	a.offset_bottom = -30

func _options() -> void:
	for i in PAGES.size():
		var b := _bouton(panneau,PAGES[i],Rect2(39+i*253,121,242,48),func():_onglet(i),onglet==i,true)
		if onglet==i:
			commande = b
	contenu = Control.new()
	contenu.position = Vector2(40,190)
	contenu.size = Vector2(1000,436)
	panneau.add_child(contenu)
	ligne = 0
	match onglet:
		0: _affichage()
		1: _deplacement()
		2: _casque()
		3: _diagnostic()
	_bouton(panneau,"Valeurs par défaut",Rect2(40,649,205,47),func():action.emit("defaut"),false,true)
	_bouton(panneau,"Appliquer et revenir",Rect2(800,649,239,47),func():action.emit("retour"),true,true)
	pied = _label(panneau,"",260,639,526,66,15,CLAIR,gras,HORIZONTAL_ALIGNMENT_CENTER)
	estimer()

func taille_prevue() -> Vector2i:
	if options.plein_ecran and DisplayServer.get_name()!="headless":
		return DisplayServer.screen_get_size(DisplayServer.window_get_current_screen())
	return get_window().size

func estimer() -> void:
	if page!="options" or not is_instance_valid(pied): return
	var taille := taille_prevue()
	var d: Vector2i = pref.dimensions(taille)
	var aa: int = 1 << int(options.aa)
	var charge: int = pref.echantillons(taille)
	var plein:=Portees.detail(options)
	var lourd:=charge>=32000000 or plein>=100.
	if onglet==0:
		var prereglage:=contenu.get_node("Prereglage") as OptionButton
		prereglage.text=Prefs.nom_qualite(options,true)
	var premiere := "Rendu ≈ %d × %d   ·   %s   ·   %.1f M échantillons"%[d.x,d.y,"MSAA %d×"%aa if aa>1 else "Sans MSAA",charge/1000000.]
	var seconde := "Charge très élevée   ·   Risque de saturation du GPU" if lourd else "Le rendu change au retour."
	if lourd and plein>0.:
		seconde = "Plein détail   ·   Charge élevée   ·   Saturation du GPU possible"
	elif plein>0.:
		seconde = ("Visibilité étendue   ·   Plein détail   ·   Charge accrue" if options.horizon>1800
			else "Plein détail   ·   Charge accrue sur toute la vue")
	elif not lourd and options.horizon>1800:
		seconde = "Visibilité étendue   ·   Chargement plus important au retour"
	if onglet==0 and options.detail>options.horizon:
		seconde = "Plein détail limité à %s par la visibilité"%Portees.libelle(options.horizon)
		if lourd: seconde += "   ·   Charge élevée"
	pied.text = premiere+"\n"+seconde
	pied.add_theme_color_override("font_color",Color("ffb382") if lourd or plein>0. else CLAIR)

func _onglet(i: int) -> void:
	onglet = posmod(i,4)
	ouvrir("options")

func _valeur(cle: String, valeur: Variant) -> void:
	ajuster.emit(cle,valeur)
	_appliquer_hud()

func _nom(s: String) -> float:
	var y := ligne*(44. if onglet==0 else 48.)
	_label(contenu,s,6,y,337,41,17,BLANC,gras)
	ligne += 1
	return y

func _portee(plein: bool) -> void:
	var cle := "detail" if plein else "horizon"
	var y := _nom("Distance de plein détail" if plein else "Distance de visibilité")
	var valeurs := Portees.crans(plein)
	var position_: int = valeurs.find(options[cle])
	# Préserver les valeurs intermédiaires d’un ancien fichier de profil.
	if position_<0:
		position_ = 0
		while position_<valeurs.size()-1 and valeurs[position_]<options[cle]:
			position_+=1
		valeurs.insert(position_,options[cle])
	var slider := HSlider.new()
	slider.name = "PleinDetail" if plein else "Visibilite"
	slider.tooltip_text = ("Le plein détail conserve les modèles proches sur la distance choisie. Même à 10 m, il augmente la charge sur toute la vue. Le dernier cran suit la visibilité." if plein
		else "Ajuste la visibilité indépendamment des détails. Le dernier cran montre le plateau sans limite de distance.")
	slider.min_value = 0
	slider.max_value = valeurs.size()-1
	slider.step = 1
	slider.value = position_
	_reglette(slider,y,422.)
	var texte_valeur := _label(contenu,Portees.libelle(options[cle]),802,y,192,41,17,MENTHE,gras,HORIZONTAL_ALIGNMENT_RIGHT)
	slider.value_changed.connect(func(v: float):
		var metres := valeurs[roundi(v)]
		_valeur(cle,metres)
		texte_valeur.text = Portees.libelle(metres))

func _reglette(slider: HSlider, y: float, largeur: float) -> void:
	slider.position = Vector2(371,y+7)
	slider.size = Vector2(largeur,29)
	slider.add_theme_stylebox_override("slider",_style(SOURD,4))
	slider.add_theme_stylebox_override("grabber_area",_style(MENTHE,4))
	slider.add_theme_stylebox_override("grabber_area_highlight",_style(OR,4))
	contenu.add_child(slider)

func _curseur(nom: String, cle: String, a: float, b: float, pas: float, format_: String, mult:=1.) -> void:
	var y := _nom(nom)
	var slider := HSlider.new()
	slider.min_value = a
	slider.max_value = b
	slider.step = pas
	slider.value = options[cle]
	_reglette(slider,y,325. if cle=="echelle" else 460.)
	var automatique: Button
	if cle == "echelle":
		automatique = _bouton(contenu,"Auto · oui" if options.auto_echelle else "Auto · non",Rect2(717,y,130,40),
			func():_valeur("auto_echelle",not options.auto_echelle),false,true)
		automatique.tooltip_text = "Adapte la résolution 3D à la taille de l’écran. Déplacer le curseur la fixe."
	var label := _label(contenu,format_ % (slider.value*mult),853,y,141,41,17,MENTHE,gras,HORIZONTAL_ALIGNMENT_RIGHT)
	slider.value_changed.connect(func(v: float):
		_valeur(cle,int(round(v)) if typeof(Prefs.BASE[cle])==TYPE_INT else v)
		if automatique: automatique.text = "Auto · non"
		label.text = format_ % (v*mult))

func _liste(nom: String, cle: String, noms: Array, valeurs: Array=[]) -> void:
	var y := _nom(nom)
	var c := OptionButton.new()
	if cle=="qualite":
		c.name="Prereglage"
		c.allow_reselect=true
		c.tooltip_text="Choisis à nouveau ce préréglage pour rétablir ses distances et ses options graphiques."
	c.position = Vector2(368,y+1)
	c.size = Vector2(626,40)
	c.add_theme_font_size_override("font_size",16)
	c.add_theme_font_override("font",gras)
	c.add_theme_color_override("font_color",BLANC)
	c.add_theme_color_override("font_hover_color",BLANC)
	c.add_theme_stylebox_override("normal",_style(SOURD,4))
	c.add_theme_stylebox_override("hover",_style(FORET,4,MENTHE,1))
	c.add_theme_stylebox_override("focus",_style(Color.TRANSPARENT,4,OR,2))
	c.get_popup().add_theme_font_override("font",texte)
	c.get_popup().add_theme_font_size_override("font_size",17)
	c.get_popup().add_theme_constant_override("v_separation",15)
	for titre_ in noms:
		c.add_item(str(titre_))
	c.selected = valeurs.find(options[cle]) if not valeurs.is_empty() else int(options[cle])
	c.item_selected.connect(func(i: int):_valeur(cle,valeurs[i] if not valeurs.is_empty() else i))
	contenu.add_child(c)

func _bascule(nom: String, cle: String, oui:="Activé", non:="Désactivé") -> void:
	_liste(nom,cle,[non,oui],[false,true])

func _aide(s: String, y: float) -> void:
	var c := _label(contenu,s,6,y,987,89,16,CLAIR)
	c.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	c.vertical_alignment = VERTICAL_ALIGNMENT_TOP
	c.add_theme_constant_override("line_spacing",5)

func _affichage() -> void:
	_liste("Préréglage graphique","qualite",Prefs.NOMS)
	_portee(false)
	_portee(true)
	_curseur("Résolution du rendu","echelle",55,160,5,"%d %%")
	_liste("Ombres","ombres",["Désactivées","Courtes","Moyennes","Longues","Très longues"])
	_liste("Végétation","vegetation",Prefs.VEGETATION)
	_liste("Anticrénelage","aa",Prefs.AA)
	_curseur("Lumière du soir","soir",0,1,.05,"%d %%",100.)
	_curseur("Vent","vent",0,1.5,.05,"%d %%",100.)
	_bascule("Plein écran    ·    Alt + Entrée","plein_ecran")

func _deplacement() -> void:
	_curseur("Champ de vision vertical","fov",55,110,1,"%d°")
	_curseur("Sensibilité du regard","sensibilite",.12,3.8,.04,"× %.2f")
	_bascule("Inverser le regard vertical","inverse")
	_curseur("Vitesse de la caméra libre","vol",.5,160,.5,"%.1f m/s")
	_bascule("Point central","repere")
	_bascule("Boussole","boussole")
	_curseur("Volume","son",0,1,.01,"%d %%",100.)
	_aide("Tab affiche ou masque la mini-carte. V change son échelle. M ouvre la carte. Dans Passages, E franchit le seuil à pied et L commande la lanterne. ZQSD ou WASD pour marcher, Maj pour courir, Espace pour sauter. En vol, Espace ou Ctrl pour la hauteur, molette pour la vitesse, G pour se poser.",349.)

func _casque() -> void:
	var y := _nom("Profil au lancement VR")
	for i in 3:
		var s: String = Prefs.PROFILS[i+1]
		_bouton(contenu,["Rift CV1","Quest 1 · PC VR","OpenXR"][i],Rect2(369+i*211,y,201,40),func():_valeur("profil_vr",s),pref.profil_vr==s,true)
	_label(contenu,"La VR démarre dans une nouvelle session.",6,74,996,36,23,BLANC,gras)
	_aide("Branche le casque et vérifie que son logiciel PC est actif comme environnement OpenXR. Le Quest de première génération nécessite une liaison PC VR compatible. Le jeu reste accessible sur écran en cas d’échec.",127.)
	_aide("Gâchette pour te téléporter, B pour marcher et Y pour recentrer. X ouvre le menu. Dans Destinations, choisis une région et un lieu au stick droit, puis valide avec A. Sur la ligne Qualité, Y rappelle le préréglage. X applique et ferme le menu.",223.)
	_bouton(contenu,"Lancer en VR",Rect2(5,339,259,59),func():action.emit("vr"),true)
	var secours:=_bouton(contenu,"Lancer avec le rendu VR par défaut",Rect2(282,339,409,59),func():action.emit("vr_secours"),false,true)
	secours.tooltip_text = "Rétablit les paramètres graphiques de ce casque. Garde tes commandes et les réglages du PC."
	_label(contenu,"Échelle du monde    ·    1 unité = 1 m",711,343,290,50,16,MENTHE)

func _diagnostic() -> void:
	_bascule("Affichage technique    ·    F3","infos")
	_bascule("Durées image par image","trace")
	_bascule("Synchronisation verticale","vsync")
	var libelles := Prefs.LIMITES.map(func(v):return "Sans limite" if v==0 else "%d images / s"%v)
	_liste("Limite sur écran","limite",libelles,Prefs.LIMITES)
	_aide("Une mesure par seconde, des événements de jeu et un fichier séparé pour le moteur. Les durées détaillées s’ajoutent au même journal. Les fichiers restent sur cette machine. F9 enregistre une capture avec un repère de position.",214.)
	_bouton(contenu,"Ouvrir les journaux",Rect2(5,325,286,52),func():action.emit("journaux"),false,true)
	_bouton(contenu,"Ouvrir les captures",Rect2(312,325,286,52),func():action.emit("captures"),false,true)

func region_plan(i: int) -> void:
	souterrain=""
	region=posmod(i,Marche.REGIONS.size())
	ouvrir("plan")

func _accentuer(id: int) -> void:
	if page!="plan" or not is_instance_valid(carte): return
	carte.accentuer(id)
	for index in reperes:
		var b:Button=reperes[index]
		if not is_instance_valid(b): continue
		var couleur:=MENTHE if index==id else BLANC
		b.add_theme_color_override("font_color",couleur)
		b.add_theme_color_override("font_focus_color",couleur)
	if is_instance_valid(origine_plan):
		if id<0:
			origine_plan.text="Choisis une étape pour t’y rendre."
			return
		var provenance:String=du_jeu.plateau.reseau.appuis[id][1]
		origine_plan.text=provenance+"   ·   "+(Marche.titre(id) if region==0 else Marche.POINTS[id][0])
		if Seuils.SEUILS.has(id):
			origine_plan.text=provenance+"    ·    E   Entrer au seuil\n"+Seuils.SEUILS[id][2]
		elif Marche.PORTES.has(id):
			origine_plan.text=provenance+" · Intérieur imaginé\n"+Marche.PORTES[id][1]

func basculer_plan() -> void:
	souterrain=""
	promenades=not promenades
	ouvrir("plan")

func onglet_carte(sens: int) -> void:
	if not souterrain.is_empty():
		choisir_passage(SITES[posmod(SITES.find(souterrain)+sens,SITES.size())])
	elif promenades:
		serie(posmod(famille+sens,Guide.GROUPES.size()))
	else:
		region_plan(region+sens)

func serie(groupe: int) -> void:
	famille=groupe
	choix=0
	ouvrir("plan")

func inverser() -> void:
	retour=not retour
	ouvrir("plan")

func _confirmer_piste(i: int) -> void:
	choisir_piste(i)
	lancer.grab_focus()

func choisir_piste(i: int) -> void:
	choix=i
	selection_trace=pistes[choix]
	carte.montrer(selection_trace)
	var halte:String=selection_trace.a_voir(options.horizon)
	recadrer.visible=not halte.is_empty()
	regard.text=halte if not halte.is_empty() else "Distance sur le tracé    ·    Clic droit pour le recadrer"
	for j in pistes.size():
		var b:Button=reperes[j]
		var normal:=j==choix
		b.add_theme_stylebox_override("normal",_style(Color("30514f") if normal else Color(SOURD,.84),5,MENTHE if normal else Color(CLAIR,.15),2 if normal else 1))
		b.add_theme_color_override("font_color",MENTHE if normal else BLANC)
		b.add_theme_color_override("font_focus_color",MENTHE if normal else BLANC)
	legende.text="A   "+selection_trace.depart+"      →      B   "+selection_trace.but
	var actif:bool=hud.guide!=null and hud.guide.groupe==famille and hud.guide.indice==choix and hud.guide.inverse==retour
	lancer.text="Reprendre la promenade" if actif else "Partir du point A"
	note_trace.text="Depuis ta position actuelle" if actif else "Place le marcheur au départ"

func _onglet_plan(nom: String, rect: Rect2, fn: Callable, actif: bool, px: int) -> Button:
	var tab:=_bouton(panneau,nom,rect,fn,actif,true)
	tab.add_theme_font_size_override("font_size",px)
	for etat in ["normal","hover","pressed","focus"]:
		var style:=tab.get_theme_stylebox(etat) as StyleBoxFlat
		style.content_margin_left=6
		style.content_margin_right=6
	return tab

func _promenades() -> void:
	pistes.clear()
	_label(panneau,"Promenades à pied",36,13,425,61,44,BLANC,titre)
	if hud.guide:
		_bouton(panneau,"Arrêter le suivi",Rect2(392,28,152,42),func():action.emit("arreter"),false,true)
	_bouton(panneau,"Destinations",Rect2(557,28,140,42),basculer_plan,false,true)
	_bouton(panneau,"Ma position",Rect2(708,28,144,42),func():carte.recentrer(),false,true)
	# Laisser le même blanc autour de « Cité » et de « Découvertes »,
	# même si le fichier de police ou le nombre de familles change.
	var utilisable:=656.-7.*(Guide.GROUPES.size()-1)
	var largeurs:=PackedFloat32Array()
	for nom: String in Guide.GROUPES:
		var largeur:=ceilf(gras.get_string_size(nom,HORIZONTAL_ALIGNMENT_LEFT,-1,16).x)
		utilisable-=largeur
		largeurs.append(largeur)
	var gauche:=39.
	for j in Guide.GROUPES.size():
		var droite:=gauche+largeurs[j]+utilisable/Guide.GROUPES.size()
		var rect:=Rect2(roundf(gauche),83,roundf(droite)-roundf(gauche),39)
		var tab:=_onglet_plan(Guide.GROUPES[j],rect,func():serie(j),j==famille,16)
		tab.tooltip_text="Tab pour parcourir les familles de promenades"
		gauche=droite+7.
	_bouton(panneau,"Inverser le sens",Rect2(715,83,324,39),inverser,retour,true)
	carte=Voyages.new()
	carte.position=Vector2(39,142)
	carte.size=Vector2(656,512)
	panneau.add_child(carte)
	carte.initialiser(du_jeu,position_carte,angle_carte,texte,gras,0)
	legende=_label(panneau,"",39,657,651,35,17,OR,gras)
	regard=_label(panneau,"",39,687,651,25,15,CLAIR)
	for j in Guide.CHOIX[famille].size():
		var chemin:=Guide.new()
		chemin.preparer(du_jeu.plateau.reseau,famille,j,retour)
		pistes.append(chemin)
		var nom:=chemin.depart+"  →  "+chemin.but
		var b:=_bouton(panneau,nom,Rect2(715,142+j*51,324,44),_confirmer_piste.bind(j),false,true)
		b.alignment=HORIZONTAL_ALIGNMENT_LEFT
		b.add_theme_font_size_override("font_size",15)
		b.tooltip_text="Tracé du projet    ·    "+Guide.mesure(chemin.longueur)+"\nSélectionner pour voir le départ A et l’arrivée B."
		var d:=_label(b,Guide.mesure(chemin.longueur),234,0,81,44,14,CLAIR,texte,HORIZONTAL_ALIGNMENT_RIGHT)
		b.mouse_entered.connect(func(): d.add_theme_color_override("font_color",ENCRE))
		b.mouse_exited.connect(func(): d.add_theme_color_override("font_color",CLAIR))
		reperes[j]=b
		if j==choix: commande=b
	_label(panneau,"Tracés et décors du projet",715,551,324,24,15,CLAIR)
	recadrer=_label(panneau,"Clic droit sur le plan pour le recadrer",715,573,324,21,14,CLAIR)
	lancer=_bouton(panneau,"Partir du point A",Rect2(715,602,324,52),func():action.emit("suivre"),true)
	note_trace=_label(panneau,"",715,662,324,34,15,CLAIR,texte,HORIZONTAL_ALIGNMENT_CENTER)
	choisir_piste(choix)

func _plan() -> void:
	reperes.clear()
	if not souterrain.is_empty():
		_plan_passage()
		return
	if promenades:
		_promenades()
		return
	bouton_passages=_bouton(panneau,"Passages",Rect2(427,28,119,42),func():choisir_passage("Grotte"),false,true)
	bouton_passages.tooltip_text="Grotte, ruines, tours, Urbus, Zumfut et Rovia"
	var marches:=_bouton(panneau,"Promenades",Rect2(557,28,140,42),basculer_plan,false,true)
	marches.tooltip_text="I    Choisir un parcours à pied"
	_label(panneau,"Carte du premier plateau",36,13,386,61,35,BLANC,titre)
	var pas:=1006./Marche.REGIONS.size()
	for i in Marche.REGIONS.size():
		var rect:=Rect2(39+roundf(i*pas),83,floorf(pas)-6.,39)
		var tab:=_onglet_plan(Marche.REGIONS[i][0],rect,func():region_plan(i),region==i,14)
		tab.tooltip_text="Tab pour parcourir les régions"
	var local:bool=region==1 or region==Marche.MAISONS
	carte=Carte.new() if local else Voyages.new()
	carte.position=Vector2(39,142)
	carte.size=Vector2(656,512)
	panneau.add_child(carte)
	if local:
		carte.initialiser(du_jeu,position_carte,angle_carte,texte,region)
		var retour:=region==Marche.MAISONS
		_bouton(panneau,"Tout Horunka" if retour else "Les dix maisons",Rect2(708,28,158,42),
				func():region_plan(1 if retour else Marche.MAISONS),false,true)
	else:
		carte.initialiser(du_jeu,position_carte,angle_carte,texte,gras,region)
		_bouton(panneau,"Ma position",Rect2(708,28,144,42),func():carte.recentrer(),false,true)
	carte.arrivee.connect(func(i:int):point.emit(i))
	carte.survol.connect(_accentuer)
	var ids:Array=Marche.REGIONS[region][1]
	var ici:=Vector2(position_carte.x,position_carte.z)
	for i in ids.size():
		var id:int=ids[i]
		var q:Array=Marche.POINTS[id]
		var distance:=ici.distance_to(Vector2(q[1],q[2]))
		var c: String="%02d    %s"%[i+1,q[0]] if local else "%d    %s"%[i+1,Marche.titre(id) if region==0 else q[0]]
		var rect:=Rect2(715,142+i*40,324,36) if local else Rect2(715,142+i*49,324,42)
		var b:=_bouton(panneau,c,rect,func():point.emit(id),false,true)
		b.alignment=HORIZONTAL_ALIGNMENT_LEFT
		var appui:Array=du_jeu.plateau.reseau.appuis[id]
		b.tooltip_text="%s\nPosition et décor interprétés par le projet"%appui[1]
		if Marche.PORTES.has(id) or Seuils.SEUILS.has(id):
			if Seuils.SEUILS.has(id):
				b.tooltip_text+="\nE   Entrer au seuil · "+Seuils.SEUILS[id][2]
			else:
				b.tooltip_text+="\nPorte automatique · "+Marche.PORTES[id][1]
			var signal_visite:=ColorRect.new()
			signal_visite.color=OR
			signal_visite.mouse_filter=Control.MOUSE_FILTER_IGNORE
			signal_visite.position=Vector2(2,7)
			signal_visite.size=Vector2(3,rect.size.y-14)
			b.add_child(signal_visite)
		if appui[0]!="":
			b.tooltip_text+="\nAtlas V2 · "+appui[2]
			if appui[3]!="": b.tooltip_text+="\nLectures · "+appui[3]
			if appui[4]!="": b.tooltip_text+="\nApports de lecteurs · "+appui[4]
		b.add_theme_stylebox_override("normal",_style(Color(SOURD,.84),5,Color(CLAIR,.15),1))
		var d:="%.1f km"%(distance*.001) if distance>=1000. else "%d m"%roundi(distance)
		var dist:=_label(b,d.replace(".",","),235,0,74,rect.size.y,14,CLAIR,texte,HORIZONTAL_ALIGNMENT_RIGHT)
		b.mouse_entered.connect(func():_accentuer(id); dist.add_theme_color_override("font_color",ENCRE))
		b.mouse_exited.connect(func():dist.add_theme_color_override("font_color",CLAIR))
		b.focus_entered.connect(func():_accentuer(id))
		reperes[id]=b
		if i==0: commande=b
	origine_plan=_label(panneau,"",715,587,325,57,15,OR,gras)
	origine_plan.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	_label(panneau,"Double cercle   ·   Bâtiment visitable" if local else "Distances à vol d’oiseau",715,633,322,35,14,OR if local else CLAIR)
	var aide:="Tab    Régions      •      M    Fermer le plan" if local else "Molette    Zoomer      •      Glisser    Déplacer      •      Clic droit    Vue d’ensemble"
	_label(panneau,aide,39,666,670,34,15,CLAIR)
	_label(panneau,"Positions et décors interprétés",715,666,328,34,14,CLAIR)
	_accentuer(ids[0])

func choisir_passage(id:String) -> void:
	promenades=false
	souterrain=id
	ouvrir("plan")

func _tracer_passage() -> void:
	montrer_trace=not montrer_trace
	if mini: mini.afficher_trace=montrer_trace
	ouvrir("plan")

func _zoom_urbus(quartier:bool) -> void:
	var bourg:bool=carte.accent in PARCOURS_002["Marome"]
	var bassin:bool=carte.accent in PARCOURS_002["Cuvette"] and carte.accent>=44
	var foret:bool=carte.accent in PARCOURS_002["Forêt"]
	var taran:bool=carte.accent in PARCOURS_002["Taran"]
	var parvis:bool=carte.accent in PARCOURS_002["Parvis"]
	var mare:bool=carte.accent in PARCOURS_002["Mare"]
	var craie:bool=carte.accent in PARCOURS_002["Craie"]
	var levant:bool=carte.accent in PARCOURS_002["Levant"]
	var faluns:bool=carte.accent in PARCOURS_002["Faluns"]
	var oued:bool=carte.accent in PARCOURS_002["Oued"]
	var confins:bool=carte.accent in PARCOURS_002["Confins"]
	var jardin:bool=carte.accent in PARCOURS_002["Jardin"]
	var balcon:bool=carte.accent in PARCOURS_002["Balcon"]
	if quartier and balcon:
		carte.interieur=""
		carte.centre=Vector2(767.,-365.)
		carte.pas=476./carte.size.y
		carte.queue_redraw()
	elif quartier and jardin:
		if carte.accent>=121 and carte.accent<=126:
			carte.ouvrir_plan("grotte")
		else:
			carte.interieur=""
			carte.centre=Vector2(-940.,7710.) if carte.accent==120 else Vector2(-404.,8358.)
			carte.pas=(218. if carte.accent==120 else 122.)/carte.size.y
			carte.queue_redraw()
	elif quartier and confins:
		carte.interieur=""
		var t:Array=carte.plan.stations[carte.accent]
		carte.centre=Vector2(t[1],t[2])
		carte.pas=(214. if carte.accent in [112,114,115,116,117] else 124.)/carte.size.y
		carte.queue_redraw()
	elif quartier and oued:
		carte.interieur=""
		var t:Array=carte.plan.stations[carte.accent]
		carte.centre=Vector2(-3382.,4798.) if carte.accent>=110 else Vector2(t[1],t[2])
		carte.pas=(183. if carte.accent in [105,109,110,111] else 93.)/carte.size.y
		carte.queue_redraw()
	elif quartier and faluns:
		carte.interieur=""
		var t:Array=carte.plan.stations[carte.accent]
		carte.centre=Vector2(2693.,663.) if carte.accent in [98,99] else Vector2(t[1],t[2])
		carte.pas=(177. if carte.accent in [98,99,101,103] else 107.)/carte.size.y
		carte.queue_redraw()
	elif quartier and levant:
		carte.interieur=""
		var t:Array=carte.plan.stations[carte.accent]
		carte.centre=Vector2(4540.,4063.) if carte.accent in [89,90] else (Vector2(4380.,1960.) if carte.accent in [93,94,95] else Vector2(t[1],t[2]))
		carte.pas=(366. if carte.accent in [89,90] else (176. if carte.accent in [93,94,95] else 221.))/carte.size.y
		carte.queue_redraw()
	elif quartier and craie:
		carte.interieur=""
		var t:Array=carte.plan.stations[carte.accent]
		carte.centre=Vector2(3886.,6095.) if carte.accent in [81,82] else (Vector2(4450.,5090.) if carte.accent>=84 else Vector2(t[1],t[2]))
		carte.pas=(86. if carte.accent==83 else (226. if carte.accent>=84 else 158.))/carte.size.y
		carte.queue_redraw()
	elif quartier and mare:
		carte.interieur=""
		carte.centre=Vector2(2950.,7353.) if carte.accent==72 else Vector2(3515.,7075.)
		carte.pas=(138. if carte.accent==72 else 324.)/carte.size.y
		carte.queue_redraw()
	elif quartier and parvis:
		carte.interieur=""
		var t:Array=carte.plan.stations[carte.accent]
		carte.centre=Vector2(2241.,8160.) if carte.accent>=67 else Vector2(t[1],t[2])
		carte.pas=484./carte.size.y
		carte.queue_redraw()
	elif quartier and taran:
		carte.interieur=""
		carte.centre=Vector2(1160.,7880.)
		carte.pas=223./carte.size.y
		carte.queue_redraw()
	elif quartier and foret:
		carte.interieur=""
		var t:Array=carte.plan.stations[carte.accent]
		carte.centre=Vector2(t[1],t[2])
		carte.pas=686./carte.size.y
		carte.queue_redraw()
	elif quartier and bassin:
		carte.interieur=""
		carte.centre=Vector2(148.,4237.)
		carte.pas=583./carte.size.y
		carte.queue_redraw()
	elif quartier: carte.quartier(bourg)
	else: carte.cadrer()
	vue_urbus.text="Vue vallée" if quartier else ("Balcon" if balcon else "Jardin" if jardin else "Confins" if confins else "Oued" if oued else "Faluns" if faluns else "Levant" if levant else "Craie" if craie else "Mare" if mare else "Parvis" if parvis else ("Taran" if taran else ("Forêt" if foret else ("Cuvette" if bassin else ("Marome" if bourg else "Vue de la ville")))))

func _groupe_002(i:int) -> void:
	for j in secteurs_002.size():
		var tab:=secteurs_002[j]
		var membres:Array=PARCOURS_002[tab.text]
		var actif:bool=i in membres
		tab.modulate=Color.WHITE if actif else Color("94adbb")
		if not actif: continue
		_acces_002(3 if i>=104 else 2 if i>=80 else 1 if i>=37 else 0)
		carte.selection=membres
		for k in lieux_002.size():
			var b:=lieux_002[k]
			b.visible=k in membres
			if b.visible: b.position.y=221.+membres.find(k)*22.
		carte.queue_redraw()

func _ouvrir_groupe_002(nom:String) -> void:
	var i:int=PARCOURS_002[nom][0]
	_voir_etape(i,carte.plan.stations[i])

func _voir_etape(i:int,t:Array) -> void:
	carte.accent=i
	if souterrain=="Urbus":
		_groupe_002(i)
		var interieur:bool=i in PARCOURS_002["Passages"]
		_zoom_urbus((i>=2 and i<9) or interieur or (i>=30 and i<=34) or i>=44)
		if i==63:
			carte.ouvrir_plan("chambre")
			vue_urbus.text="Vue de Taran"
		if interieur and carte.plan.has("plans_urbus"):
			carte.ouvrir_plan("galerie" if i<23 else "nef")
			vue_urbus.text="Vue de la ville"

	carte.queue_redraw()
	legende.text=t[3]

func _garder_halte() -> void:
	var erreur:int=passages.halte.retenir(passages)
	if erreur==OK:
		enregistrer_halte.text="Position enregistrée"
		retour_halte.disabled=false
		retour_halte.text="Reprendre    ·    "+passages.halte.titre()
	else:
		enregistrer_halte.text="Échec de l’écriture"

func _signet(dedans:bool) -> void:
	var nom:String=passages.halte.titre()
	var possible:bool=dedans and passages.halte.disponible(passages)
	var message:="Enregistrer ma position" if possible else "Enregistrement à pied"
	enregistrer_halte=_bouton(panneau,message,Rect2(39,611,281,40),_garder_halte,false,true)
	enregistrer_halte.disabled=not possible
	enregistrer_halte.tooltip_text="Une seule halte commune aux tours et aux plateaux du 002 au 004." if possible else "Dans une tour ou du 002 au 004, ouvre ton plan à l’arrêt, hors du vol libre."
	retour_halte=_bouton(panneau,("Reprendre    ·    "+nom) if not nom.is_empty() else "Aucune halte",Rect2(331,611,289,40),func():action.emit("halte"),false,true)
	retour_halte.disabled=nom.is_empty()
	retour_halte.tooltip_text="Retrouver la position et le regard enregistrés sur cet ordinateur."

func _ligne_002(b:Button,dimensions:Vector2) -> void:
	# La surface active ne doit pas recouvrir la ligne suivante.
	for etat in ["normal","hover","pressed","focus"]:
		var fond:=b.get_theme_stylebox(etat)
		fond.content_margin_top=0.
		fond.content_margin_bottom=0.
		fond.content_margin_left=6.
		fond.content_margin_right=6.
	b.size=dimensions

const ACCES_PAR_PAGE=12
var page_acces_002:=0
var pages_002:Array[Button]=[]

func _acces_002(page:int) -> void:
	page_acces_002=page
	for i in pages_002.size():
		pages_002[i].modulate=Color.WHITE if page==i else Color("94adbb")
	for i in reperes.size():
		var bouton:Button=reperes[reperes.keys()[i]]
		bouton.visible=floori(float(i)/ACCES_PAR_PAGE)==page

func _plan_passage() -> void:
	var dedans:bool=passages and passages.site==souterrain
	var d:Dictionary
	if dedans: d=passages.plan
	elif souterrain in ["Urbus","Zumfut","Rovia"]: d=du_jeu._json(souterrain.to_lower())
	else: d=du_jeu._json("passages").lieux[souterrain]
	var indice:=SITES.find(souterrain)
	var labyrinthe:bool=passages and passages.tour_002()
	var sombre:bool=passages and passages.tour_003()
	var granit:bool=passages and passages.tour_004()
	_label(panneau,"Passages et plateaux",36,13,312,61,27,BLANC,titre)
	_bouton(panneau,"Masquer le tracé" if montrer_trace else "Afficher le tracé",Rect2(516,28,178,42),_tracer_passage,false,true)
	_bouton(panneau,"Plateau 001",Rect2(708,28,144,42),func():region_plan(0),false,true)
	for j in SITES.size():
		var libelle_onglet:String=TITRES[j]
		if labyrinthe and j==2: libelle_onglet="002   ·   Labyrinthe"
		if sombre and j==2: libelle_onglet="003   ·   Tour sombre"
		if granit and j==2: libelle_onglet="004   ·   Tour du sud"
		var tab:=_onglet_plan(libelle_onglet,Rect2(39+167*j,83,162,40),func():choisir_passage(SITES[j]),j==indice,14)
		if j==indice: commande=tab
	carte=preload("res://interface/plan_passage.gd").new()
	carte.position=Vector2(39,142)
	var halte:bool=passages!=null and souterrain in ["Tour","Urbus","Zumfut","Rovia"]
	carte.size=Vector2(581,458 if halte else 509)
	if halte and souterrain not in ["Zumfut","Rovia"]: _signet(dedans)
	carte.trace=montrer_trace
	panneau.add_child(carte)
	carte.initialiser(d,gras)
	if souterrain=="Rovia":
		preload("res://interface/carte_rovia.gd").presenter(self,dedans)
		return
	if souterrain=="Zumfut":
		preload("res://interface/carte_zumfut.gd").presenter(self,dedans)
		return
	if souterrain=="Urbus":
		vue_urbus=_bouton(panneau,"Vue vallée",Rect2(356,28,141,42),func():_zoom_urbus(carte.interieur!="grotte" and (not carte.interieur.is_empty() or carte.pas>1.6)),false,true)
	if dedans:
		carte.suivre(Vector2(position_carte.x,position_carte.z),angle_carte,2,carte.sur_crete(position_carte))
	var detail:="%.0f m    ·    %d salles    ·    "%[d.longueur,d.pieces.size()]
	detail+=["64 marches","4 volées","Palier à 4,6 m",""][indice]
	if souterrain=="Urbus":
		detail="Crête d’Urbus    ·    Sept ponts à +40 m" if carte.en_haut else "Urbus    ·    Savane et vallon"
	if souterrain=="Tour": detail="Niveau %02d / 20    ·    %.0f m    ·    %d salles"%[int(d.get("numero",1)),d.longueur,d.pieces.size()]
	secteurs_002.clear()
	lieux_002.clear()
	if souterrain=="Urbus":
		for nom:String in PARCOURS_002:
			var idx:=secteurs_002.size()
			var r:=Rect2(644+(idx%5)*80,133+floori(idx/5.)*22,77,20)
			var bouton:=_bouton(panneau,nom,r,_ouvrir_groupe_002.bind(nom),false,true)
			bouton.add_theme_font_size_override("font_size",12)
			_ligne_002(bouton,r.size)
			secteurs_002.append(bouton)
	else:
		_label(panneau,detail,645,133,398,41,17,MENTHE,gras)
	var ys:=177.
	var groupes:bool=souterrain=="Urbus"
	var lignes:=9 if groupes else int(d.stations.size())
	var pas_etape:=25 if d.stations.size()>9 else (30 if d.stations.size()>7 else 34)
	if groupes:
		ys=221.
		pas_etape=22
	for i in d.stations.size():
		var t:Array=d.stations[i]
		var nom:String=t[0]
		if souterrain=="Tour" and i==2 and d.get("numero",1)<20: nom="Montée vers le niveau %d"%(d.get("numero",1)+1)
		var zone:=Rect2(644,ys+i*pas_etape,395,pas_etape-3)
		var libelle:="  %d     %s"%[i+1,nom]
		var b:=_bouton(panneau,libelle,zone,
				func():_voir_etape(i,t),false,true)
		b.alignment=HORIZONTAL_ALIGNMENT_LEFT
		b.add_theme_font_size_override("font_size",14 if groupes else 15)
		if groupes:
			_ligne_002(b,zone.size)
			lieux_002.append(b)
		b.mouse_entered.connect(func():_voir_etape(i,t))
		b.focus_entered.connect(func():_voir_etape(i,t))
	legende=_label(panneau,"",645,ys+lignes*pas_etape,391,61 if groupes else 79,14 if groupes else 15,CLAIR)
	legende.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	if souterrain=="Tour" and d.get("numero",1)<20:
		var indication:="Suis les chevrons au sol. E permet de changer de niveau à chaque palier. Le seuil en bas du niveau 1 ramène au parvis." if labyrinthe or sombre or granit else "Suis les chevrons au sol. En haut de chaque escalier, E ouvre le niveau suivant. Le colimaçon du niveau 20 mène au plateau 002."
		_label(panneau,indication,645,386,384,109,16,OR)
	_label(panneau,"Voyager vers un accès extérieur",645,481 if groupes else 524,391,34,16,OR,gras)
	var acces:Array=Seuils.Urbus.POINTS.keys() if souterrain=="Urbus" else d.reperes
	pages_002.clear()
	if groupes:
		for i in ceili(float(acces.size())/ACCES_PAR_PAGE):
			var cadre_page:=Rect2(1039.-(ceili(float(acces.size())/ACCES_PAR_PAGE)-i)*35.,483.,32.,24.)
			var onglet_acces:=_bouton(panneau,str(i+1),cadre_page,_acces_002.bind(i),false,true)
			onglet_acces.tooltip_text="Destinations %d à %d"%[i*ACCES_PAR_PAGE+1,mini(acces.size(),(i+1)*ACCES_PAR_PAGE)]
			_ligne_002(onglet_acces,cadre_page.size)
			pages_002.append(onglet_acces)
	for j in acces.size():
		var id:=int(acces[j])
		var titre_acces:String="Parvis de la tour du sud" if id==Seuils.Rovia.PARVIS else "Parvis de la tour sombre" if id==Seuils.Zumfut.PARVIS else (Seuils.Urbus.POINTS[id] if Seuils.Urbus.POINTS.has(id) else Seuils.SEUILS[id][3])
		var double_colonne:=acces.size()>2
		var cadre:=Rect2(644+(j%2)*202,562+floori(j*.5)*47,193,41) if double_colonne else Rect2(644,562+j*47,395,41)
		if groupes: cadre=Rect2(644+(j%2)*202,513+floori((j%ACCES_PAR_PAGE)*.5)*25,193,23)
		var b:=_bouton(panneau,titre_acces if double_colonne else "  "+titre_acces,cadre,func():point.emit(id),false,true)
		if double_colonne:
			b.add_theme_font_size_override("font_size",14 if groupes else 15)
			if groupes: _ligne_002(b,cadre.size)
		else: b.alignment=HORIZONTAL_ALIGNMENT_LEFT
		reperes[id]=b
	if groupes: _acces_002(0)
	var depart:=0
	if dedans:
		var proche:=INF
		for i in d.stations.size():
			var t:Array=d.stations[i]
			var distance:float=carte.ici.distance_to(Vector2(t[1],t[2]))
			if distance<proche:
				proche=distance
				depart=i
	if dedans and sombre and d.has("depart_spirale"):
		var ici:String=passages.lieu(position_carte)
		if ici==d.stations[4][0]: depart=4
		elif ici==d.stations[3][0]: depart=3
	if dedans and labyrinthe and d.has("depart_spirale") and carte.ici.length()>111.:
		# La porte haute se projette exactement sur le début de la rampe.
		depart=clampi(3+roundi((position_carte.y-d.centre[1])/3.15),3,7)
	if dedans and souterrain=="Urbus" and d.has("plans_urbus") and passages.galerie.active():
		var i:=19 if carte.ici.y> -94. else (20 if carte.ici.y> -101. else (21 if carte.ici.y> -137. else 22))
		_voir_etape(i,d.stations[i])
	elif dedans and souterrain=="Urbus" and carte.dans_grotte(position_carte-passages.salle.position):
		_voir_etape(clampi(depart,121,126),d.stations[clampi(depart,121,126)])
	elif carte.en_haut:
		_groupe_002(4)
		_zoom_urbus(true)
		legende.text="À +40 m, les sept ponts relient le bord de la ville à la dalle centrale au-dessus de l’arche. Les lieux de la liste sont en contrebas."
	else:
		_voir_etape(depart,d.stations[depart])
		if dedans and souterrain=="Urbus" and carte.ici.length()>166.:
			var voisin:bool=carte.ici.distance_to(Vector2(1160.,7880.))<116.
			var chambre:bool=depart==63 and voisin and position_carte.y>9.2 and position_carte.y<12.93
			if not chambre:
				_zoom_urbus(carte.ici.distance_to(Vector2(2121.,2121.))<109. or (depart>=44 and depart<=55) or voisin or depart>=65)
	_label(panneau,"E   Franchir le seuil à pied     •     Tab   Changer de lieu     •     M   Fermer",39,662,600,36,15,CLAIR)
	_label(panneau,["Récit annexe","Récit annexe","Romans et animé","Romans et livret"][indice]+"    ·    Plan interprété",645,662,400,36,15,OR)

extends Control

signal action(nom: String)
signal ajuster(cle: String, valeur: Variant)
signal point(numero: int)

const Prefs = preload("res://preferences.gd")
const Marche = preload("res://marche.gd")
const Fond = preload("res://interface/ecrin.gd")
const Hud = preload("res://interface/hud.gd")
const Carte = preload("res://interface/carte.gd")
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

func cacher() -> void:
	fond.hide()
	corps.hide()
	hud.actif = true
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
	hud.queue_redraw()
	_nettoyer()
	if page=="accueil":
		_accueil()
	else:
		panneau = _zone(corps,Rect2(0,0,1080,728),Color("0d2832f8"))
		_label(panneau,"A I N C R A D     /     0 1",39,25,399,29,14,OR,gras)
		_label(panneau,"Réglages" if page=="options" else "Le village et ses abords",36,49,746,61,49,BLANC,titre)
		_bouton(panneau,"Retour    Échap",Rect2(867,38,172,49),func():action.emit("retour"),false,true)
		if page=="options":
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
	_label(panneau,"A I N C R A D",90,75,349,32,21,OR,gras)
	_label(panneau,"PREMIER PLATEAU",91,107,349,25,13,CLAIR,gras)
	_label(panneau,"Horunka",0,133,511,119,98,BLANC,titre)
	var descriptions := [
		["Reprendre" if pause else "Entrer dans le village", "jouer", "Entrée"],
		["Marche" if pause and hud.mode_libre else "Caméra libre", "libre", "F"],
		["Plan du village","plan","M"],
		["Réglages","options",""],
		["Lancer en VR","vr","OpenXR"],
		["Quitter","quitter",""]]
	for i in descriptions.size():
		var desc: Array = descriptions[i]
		var y := 292.+i*62.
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
		_label(panneau,"Maj    Courir      •      Espace    Sauter",3,708,450,32,16,CLAIR)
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
	var lourd := charge>=32000000
	var premiere := "Rendu ≈ %d × %d   ·   %s   ·   %.1f M échantillons"%[d.x,d.y,"MSAA %d×"%aa if aa>1 else "Sans MSAA",charge/1000000.]
	var seconde := "Charge très élevée   ·   Risque de saturation du GPU" if lourd else "Le rendu change au retour."
	pied.text = premiere+"\n"+seconde
	pied.add_theme_color_override("font_color",Color("ffb382") if lourd else CLAIR)

func _onglet(i: int) -> void:
	onglet = posmod(i,4)
	ouvrir("options")

func _valeur(cle: String, valeur: Variant) -> void:
	ajuster.emit(cle,valeur)
	_appliquer_hud()

func _nom(s: String) -> float:
	var y := ligne*48.
	_label(contenu,s,6,y,337,41,17,BLANC,gras)
	ligne += 1
	return y

func _curseur(nom: String, cle: String, a: float, b: float, pas: float, format_: String, mult:=1.) -> void:
	var y := _nom(nom)
	var slider := HSlider.new()
	slider.min_value = a
	slider.max_value = b
	slider.step = pas
	slider.value = options[cle]
	slider.position = Vector2(371,y+7)
	slider.size = Vector2(325 if cle=="echelle" else 460,29)
	slider.add_theme_stylebox_override("slider",_style(SOURD,4))
	slider.add_theme_stylebox_override("grabber_area",_style(MENTHE,4))
	slider.add_theme_stylebox_override("grabber_area_highlight",_style(OR,4))
	contenu.add_child(slider)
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
	_curseur("Distance de visibilité","horizon",120,1800,10,"%d m")
	_curseur("Résolution du rendu","echelle",55,160,5,"%d %%")
	_liste("Ombres","ombres",["Désactivées","Courtes","Moyennes","Longues","Très longues"])
	_liste("Végétation","vegetation",Prefs.NOMS)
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
	_aide("ZQSD ou WASD pour marcher, Maj pour courir et Espace pour sauter. En vol, Espace ou E pour monter, Ctrl ou A sur AZERTY pour descendre. La molette règle la vitesse. G te pose sur un sol libre. F revient à la position de départ.",349.)

func _casque() -> void:
	var y := _nom("Profil au lancement VR")
	for i in 3:
		var s: String = Prefs.PROFILS[i+1]
		_bouton(contenu,["Rift CV1","Quest 1 · PC VR","OpenXR"][i],Rect2(369+i*211,y,201,40),func():_valeur("profil_vr",s),pref.profil_vr==s,true)
	_label(contenu,"La VR démarre dans une nouvelle session.",6,74,996,36,23,BLANC,gras)
	_aide("Branche le casque et vérifie que son logiciel PC est actif comme environnement OpenXR. Le Quest de première génération nécessite une liaison PC VR compatible. Le jeu reste accessible sur écran en cas d’échec.",127.)
	_aide("Dans le casque, vise avec la gâchette et relâche pour te téléporter. Le stick droit tourne par crans. X ouvre les réglages, B active la marche et Y recentre. La qualité, la portée et l’échelle se règlent aussi depuis le casque.",223.)
	_bouton(contenu,"Lancer en VR",Rect2(5,339,259,59),func():action.emit("vr"),true)
	_label(contenu,"Échelle du monde fixe    ·    1 unité = 1 m",308,343,658,50,17,MENTHE)

func _diagnostic() -> void:
	_bascule("Affichage technique    ·    F3","infos")
	_bascule("Durées image par image","trace")
	_bascule("Synchronisation verticale","vsync")
	var libelles := Prefs.LIMITES.map(func(v):return "Sans limite" if v==0 else "%d images / s"%v)
	_liste("Limite sur écran","limite",libelles,Prefs.LIMITES)
	_aide("Une mesure par seconde, des événements de jeu et un fichier séparé pour le moteur. Les durées détaillées s’ajoutent au même journal. Les fichiers restent sur cette machine. F9 enregistre une capture avec un repère de position.",214.)
	_bouton(contenu,"Ouvrir les journaux",Rect2(5,325,286,52),func():action.emit("journaux"),false,true)
	_bouton(contenu,"Ouvrir les captures",Rect2(312,325,286,52),func():action.emit("captures"),false,true)

func _plan() -> void:
	carte = Carte.new()
	carte.position = Vector2(39,124)
	carte.size = Vector2(656,557)
	panneau.add_child(carte)
	carte.initialiser(du_jeu,position_carte,angle_carte,texte)
	for i in Marche.POINTS.size():
		var c: String = "%02d    %s"%[i+1,Marche.POINTS[i][0]]
		var b := _bouton(panneau,c,Rect2(724,124+i*53,314,44),func():point.emit(i),i==0,true)
		b.alignment = HORIZONTAL_ALIGNMENT_LEFT
		if i==0:
			commande = b
	_label(panneau,"Choisis un lieu pour t’y rendre.",724,614,328,47,16,CLAIR)

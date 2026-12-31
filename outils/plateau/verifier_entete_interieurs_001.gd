extends SceneTree
# Contrôle de disposition sans image, avec les polices réelles de l'interface.
const Carte=preload("res://interface/carte_interieurs_001.gd")
const RETOUR:=Rect2(867,28,172,42) # menus.gd
const PANNEAU:=Vector2(1080,728) # menus.gd
const BASE:=Vector2(1440,810) # project.godot, canvas_items expand
var erreurs:=0
var n:=0

func verifier(ok:bool,nom:String) -> void:
	n+=1
	if not ok:
		erreurs+=1
		printerr("ECART ",nom)

func _initialize() -> void:
	call_deferred("_lancer")

func police(fichier:String,poids:int) -> FontVariation:
	var base:=FontFile.new()
	var statut:=base.load_dynamic_font(ProjectSettings.globalize_path("res://interface/polices/"+fichier))
	verifier(statut==OK,"police "+fichier)
	var variante:=FontVariation.new()
	variante.base_font=base
	variante.variation_opentype={TextServerManager.get_primary_interface().name_to_tag("wght"):poids}
	return variante

func _lancer() -> void:
	var titre:=police("CormorantGaramond.ttf",600)
	var texte:=police("Manrope.ttf",540)
	var gras:=police("Manrope.ttf",700)
	var champ:=LineEdit.new()
	champ.placeholder_text="N° / nom"
	champ.size=Carte.CADRE_RECHERCHE.size
	champ.add_theme_font_override("font",texte)
	champ.add_theme_font_size_override("font_size",16)
	var style:=StyleBoxFlat.new()
	style.content_margin_left=15.
	style.content_margin_right=15.
	style.content_margin_top=3.
	style.content_margin_bottom=3.
	champ.add_theme_stylebox_override("normal",style)
	root.add_child(champ)
	var minimum:=champ.get_combined_minimum_size()
	verifier(minimum.x<=champ.size.x and minimum.y<=champ.size.y,"minimum du champ "+str(minimum))
	var largeur_titre:=titre.get_string_size(Carte.TITRE_MENU,HORIZONTAL_ALIGNMENT_LEFT,-1,34).x
	var largeur_champ:=texte.get_string_size(champ.placeholder_text,HORIZONTAL_ALIGNMENT_LEFT,-1,16).x+30.
	verifier(largeur_titre<=Carte.CADRE_TITRE.size.x,"titre "+str(largeur_titre)+" / "+str(Carte.CADRE_TITRE.size.x))
	verifier(largeur_champ<=Carte.CADRE_RECHERCHE.size.x,"recherche "+str(largeur_champ))
	verifier(gras.get_string_size("Passages",HORIZONTAL_ALIGNMENT_LEFT,-1,16).x+30.<=Carte.CADRE_PASSAGES.size.x,"texte Passages")
	verifier(gras.get_string_size("Plateau 001",HORIZONTAL_ALIGNMENT_LEFT,-1,16).x+30.<=Carte.CADRE_PLATEAU.size.x,"texte Plateau")
	verifier(gras.get_string_size("Retour    Échap",HORIZONTAL_ALIGNMENT_LEFT,-1,16).x+30.<=RETOUR.size.x,"texte Retour")
	verifier(Rect2(864,28,178,42).intersects(RETOUR),"témoin ancien chevauchement")
	var cadres:Array[Rect2]=[Carte.CADRE_TITRE,Carte.CADRE_RECHERCHE,Carte.CADRE_PASSAGES,Carte.CADRE_PLATEAU,RETOUR]
	for i in cadres.size()-1:
		verifier(cadres[i+1].position.x-cadres[i].end.x>=10.,"séparation x "+str(i))
	for ecran:Vector2 in [Vector2(1440,810),Vector2(1280,720),Vector2(1920,1080),Vector2(1920,1200),Vector2(2560,1080),Vector2(1024,768)]:
		var facteur:=minf(ecran.x/BASE.x,ecran.y/BASE.y)
		var panneau:Vector2=((ecran/facteur-PANNEAU)*.5).round()
		var zone:=Rect2(Vector2.ZERO,ecran)
		var limites:Array[Rect2]=[]
		for cadre in cadres:
			var r:=Rect2((panneau+cadre.position)*facteur,cadre.size*facteur)
			verifier(zone.encloses(r),"écran "+str(ecran)+" / "+str(r))
			limites.append(r)
		for i in limites.size()-1:
			verifier(not limites[i].intersects(limites[i+1]),"absence de chevauchement "+str(ecran)+" / "+str(i))
	print("Entête intérieurs 001 : ",n," contrôles ; ",erreurs," écarts. Titre ",snappedf(largeur_titre,.01)," px / ",Carte.CADRE_TITRE.size.x," ; champ min ",minimum)
	quit(1 if erreurs else 0)

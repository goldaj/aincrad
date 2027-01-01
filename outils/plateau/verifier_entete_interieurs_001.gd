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

func galeries(gras:FontVariation,texte:FontVariation) -> void:
	var menu:=preload("res://interface/menus.gd").new()
	menu.texte=texte
	menu.gras=gras
	root.add_child(menu)
	var hauteurs:Array[float]=[0.,1.61,3.39,4.78,6.33]
	var niveaux:=[0.,3.39,6.33]
	for total in [1,9,10,11,18,19,20,21,26,36,37,50,73]:
		var cadre:=Control.new()
		cadre.size=PANNEAU
		menu.panneau=cadre
		menu.add_child(cadre)
		var d:={"superpose":true,"pieces":[],"stations":[]}
		for h in hauteurs: d.pieces.append([0.,0.,5.,4.,h])
		for i in total:
			d.stations.append(["Salle des gardes et des métiers à tisser %d"%i,4.,1.,niveaux[i%3]])
		var plan:=preload("res://interface/plan_passage.gd").new()
		plan.plan=d
		plan.altitude=niveaux[(total-1)%3]
		Carte.legende(menu,plan,d,d.stations[-1][0])
		verifier(plan.accent==total-1,"repère actif "+str(total))
		var plus:Button
		var moins:Button
		for enfant in cadre.get_children():
			if enfant is Button and enfant.text=="›": plus=enfant
			if enfant is Button and enfant.text=="‹": moins=enfant
		var pages:=ceili(total/18.) if total>20 else 1
		var vus:={}
		for j in pages:
			var cellules:Array[Rect2]=[]
			for b in cadre.get_children():
				if not b.visible: continue
				var rect:Rect2=b.get_rect()
				verifier(Rect2(645,221,397,365).encloses(rect),"cadre "+str(total)+" "+str(rect))
				for autre in cellules: verifier(not autre.intersects(rect),"recouvrement "+str(rect))
				cellules.append(rect)
				if b is Button and String(b.name).begins_with("LieuInterieur"):
					var k:=int(String(b.name).trim_prefix("LieuInterieur"))
					verifier(not vus.has(k) and b.tooltip_text==d.stations[k][0],"identité "+str(k))
					vus[k]=true
					b.pressed.emit()
					verifier(plan.accent==k and plan.altitude==niveaux[k%3],"action "+str(k))
			if plus: plus.pressed.emit()
		verifier(vus.size()==total and (plus!=null)==(pages>1) and (moins!=null)==(pages>1),"couverture "+str(total))
		if moins:
			moins.pressed.emit()
			verifier(cadre.get_node("LieuInterieur%d"%((pages-2)*18)).visible,"recul")
		for i in hauteurs.size():
			var ici:=Carte.niveau_proche(hauteurs,hauteurs[i])
			for a in d.stations:
				verifier(Carte.sur_plan(a,3,hauteurs,ici)==(a[3]==hauteurs[i]),"palier "+str(i))
		plan.free()
		cadre.free()
	for a in [menu.hud,menu.fond,menu.corps]:
		if not a.get_parent(): a.free()
	menu.free()

func _lancer() -> void:
	var titre:=police("CormorantGaramond.ttf",600)
	var texte:=police("Manrope.ttf",540)
	var gras:=police("Manrope.ttf",700)
	galeries(gras,texte)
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

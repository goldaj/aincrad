extends Node

const Portees = preload("res://rendu/portees.gd")

## Exerce les commandes du jeu sans capturer le pointeur ni envoyer d'entrée au bureau.
var jeu: Node3D
var dossier := ""
var echecs := []
var mesures := {}
var args: PackedStringArray
var rendu := true
var numero := 0

func verifier(app: Node3D, arguments: PackedStringArray) -> void:
	jeu = app
	args = arguments
	dossier = "user://controle/"+jeu.journal.id+"/"
	rendu = DisplayServer.get_name()!="headless"
	var cible:=ProjectSettings.globalize_path(dossier)
	var ouverture:=DirAccess.make_dir_recursive_absolute(cible)
	# Sous Windows, un fichier peut déjà porter ce nom et la création
	# récursive renvoyer OK. Vérifier le dossier avant les longs parcours.
	if ouverture==OK and not DirAccess.dir_exists_absolute(cible): ouverture=ERR_CANT_CREATE
	if ouverture!=OK:
		_ok(false,"dossier_controle")
		print("Dossier de contrôle indisponible · ",error_string(ouverture))
		jeu._fermer(9)
		return
	print("CONTROLE ",ProjectSettings.globalize_path(dossier))
	jeu.commande_test = Vector3.ZERO
	if "--fenetre-auto" in args:
		_ok(not rendu and not jeu.vr,"fenetre_sans_ecran")
		if not rendu and not jeu.vr: await _essai_fenetre()
		_fin()
		return
	if "--rovia" in args:
		await preload("res://rendu/visite_rovia.gd").new().verifier(self)
		_fin()
		return
	if "--zumfut" in args:
		await preload("res://rendu/visite_zumfut.gd").new().verifier(self)
		_fin()
		return
	if "--abords" in args:
		await preload("res://rendu/visite_abords.gd").new().verifier(self)
		_fin()
		return
	if "--urbus" in args or "--ascension" in args:
		await preload("res://rendu/visite_ascension.gd").new().verifier(self)
		_fin()
		return
	if "--passages" in args:
		await preload("res://rendu/visite_passages.gd").new().verifier(self)
		_fin()
		return
	if "--logis" in args:
		await preload("res://rendu/visite_logis.gd").new().verifier(self)
		_fin()
		return
	if preload("res://plateau/verification.gd").demande(args):
		var regional:=preload("res://plateau/verification.gd").new()
		await regional.verifier(self)
		_fin()
		return
	if jeu.mesure_pc>=0:
		_ok(rendu and not jeu.vr,"mesure_sur_ecran")
		if rendu and not jeu.vr:
			jeu._jouer()
			await _images(32)
			await _promenade()
		if not jeu.termine: _fin(rendu and not jeu.vr)
		return
	_preferences()
	await _images(6)
	_ok(jeu.village.statistiques.maisons==10,"dix_batiments")
	_ok(jeu.village.statistiques.modeles>=18 and jeu.village.modeles.has_all(["Chene","Hetre","Charme","Erable","Pommier","Loin","Bois","Herbe","Ble","BotaFleurDesChamps","Culture","BotaFourre","BotaBrinChene","BotaFougere","BotaGlycine","Galets","Rosette","Humus","Pousse","Prairie","Drue","Seigle","Froment"]),"modeles_blender")
	_ok(jeu.village.modeles.has_all(["FromentMur","SeigleMur"]),"epis_en_volume")
	var arbres_iles: Array[int]=[0,0,0]
	for bosquet in jeu.village.ambiance.bosquets:
		arbres_iles[bosquet.get_meta("niveau")]+=bosquet.multimesh.instance_count
	_ok(jeu.village.ambiance.balcons.size()==4 and arbres_iles[0]>1000 and arbres_iles[0]==arbres_iles[1] and arbres_iles[1]==arbres_iles[2],"sommets")
	_ok(jeu.village.statistiques.pieces.toit>=25000 and jeu.village.statistiques.pieces.crete>=500 and jeu.village.modeles.has_all(["Losange","Ecaille","Botte","Franges","Faitiere"]),"toits_en_relief")
	var lots: Dictionary=jeu.village.statistiques.pieces
	var foyer=jeu.village.foyer
	_ok(foyer.is_inside_tree() and foyer.feu.multimesh.visible_instance_count>=7 and foyer.lumiere.light_energy>0. and foyer.volutes.multimesh.visible_instance_count>=5,"feu_du_four")
	_ok(lots.bucher>600 and jeu.village.modeles.has_all(["Rondin","BoisFendu"]),"bois_de_chauffe")
	_ok(lots.pierres>250 and lots.fleurs>100 and jeu.village.modeles.has_all(["Moellon","Boutisse","Eglantine","Tremiere","Bouton","Feuillu"]),"jardins")
	_ok(lots.fenetre >= 500 and jeu.village.modeles.has_all(["Persienne","Vantail","Vitrail","Embrasure","PetitsBois"]),"menuiseries")
	_ok(lots.vaisselle>=27 and lots.pommes>=750 and lots.recolte>=18 and jeu.village.modeles.has_all(["Barrique","Banne","Reinette","Assiette","Tasse","Croissant","Tartelette"]),"tables_verger")
	_ok(lots.fanal==jeu.village.statistiques.lanternes and jeu.village.modeles.has("Fanal"),"suspensions")
	_ok(lots.arbre==2 and lots.rue>10000 and lots.floraison>1000 and lots.chute>100 and lots.jonchee>500,"pavage_ombrage_floraison")
	_ok(jeu.village.statistiques.pieces.marche>=30 and jeu.village.statistiques.pieces.paille>=200 and jeu.village.modeles.has_all(["Cruche","Pot","Bol","Verre","Ampoule"]),"details_rue")
	_ok(jeu.village.statistiques.herbier==44 and jeu.village.statistiques.talus==jeu.village.donnees.details,"sous_bois")
	_ok(jeu.village.statistiques.troncs>=1000,"troncs")
	if "--vr" in args and not jeu.vr:
		_ok(not jeu.alerte_xr.is_empty() and jeu.attente,"repli_ecran_vr")
	if "--stereo" in args:
		_ok(jeu.vr and jeu.stereo_test,"simulateur_stereo")
	if jeu.vr:
		_ok(jeu.immersion!=null and get_viewport().use_xr,"vue_xr")
		await _images(12)
		if jeu.stereo_test:
			await _stereo()
	else:
		await _menus()
		await _allures()
		await _commandes()
		if "--marche" in args: await _promenade()
		if "--court" not in args:
			_herbier()
			if "--secteurs" in args: await _secteurs()
			await _parcours()
			await _simulation()
	if rendu and "--court" not in args and not jeu.vr:
		await _album()
	_fin()

func _images(n: int) -> void:
	for i in n:
		await get_tree().process_frame

func _ok(verifie: bool, nom: String) -> void:
	numero += 1
	mesures[nom] = verifie
	if not verifie:
		echecs.append(nom)
		print("ECHEC ",nom)
	jeu.journal.ecrire("controle",{"nom":nom,"ok":verifie})

func _photo(nom: String) -> void:
	if not rendu:
		return
	await _images(3)
	await RenderingServer.frame_post_draw
	_instantane(nom)

func _instantane(nom: String) -> void:
	var im := get_viewport().get_texture().get_image()
	var code := im.save_png(dossier+nom+".png")
	_ok(code==OK and im.get_width()>=640,"capture_"+nom)
	jeu.journal.ecrire("illustration",{"nom":nom,"vue":jeu._etat()})

func _touche(c: Key) -> void:
	var e := InputEventKey.new()
	e.pressed = true
	e.physical_keycode = c
	e.keycode = c
	jeu.commande_forcee = true
	jeu._input(e)
	jeu.commande_forcee = false

func _pad(bouton: JoyButton) -> void:
	var e:=InputEventJoypadButton.new()
	e.pressed=true
	e.button_index=bouton
	jeu.commande_forcee=true
	jeu._input(e)
	jeu.commande_forcee=false

func _promenades() -> void:
	var ui:Control=jeu.interface
	var reseau:Dictionary=jeu.village.plateau.reseau
	var Guide=preload("res://plateau/guide.gd")
	var total:=0
	var valides:=0
	for k in Guide.CHOIX.size():
		for j in Guide.CHOIX[k].size():
			var longueur:=.0
			for inverse in [false,true]:
				var chemin:RefCounted=Guide.new()
				chemin.preparer(reseau,k,j,inverse)
				var bon:bool=chemin.ecart<.004 and not chemin.arrive()
				if inverse: bon=bon and absf(chemin.longueur-longueur)<.025
				longueur=chemin.longueur
				var points:PackedVector2Array=chemin.points
				for i in range(1,points.size()):
					chemin.suivre(points[i])
					bon=bon and points[i-1].distance_to(points[i])<5.02 and chemin.ecart<.17 and is_finite(chemin.direction)
				bon=bon and chemin.arrive()
				chemin.suivre(Vector2(-2097.,-3906.))
				bon=bon and chemin.ecart>10. and chemin.indication().begins_with("Hors tracé")
				total+=1
				if bon: valides+=1
				else: print("GUIDE ",chemin.depart," ",chemin.but)
	_ok(valides==total and total==16*Guide.GROUPES.size(),"promenades_dans_les_deux_sens")
	_touche(KEY_M)
	_touche(KEY_I)
	_ok(ui.promenades and ui.pistes.size()==8 and ui.selection_trace.depart=="Horunka","choix_promenades")
	await _photo("itineraires")
	_touche(KEY_TAB)
	_ok(ui.famille==2 and ui.selection_trace.longueur>13100.,"traversee_plateau")
	await _photo("traversee")
	ui.inverser()
	_ok(ui.selection_trace.but=="Horunka" and ui.selection_trace.depart=="Tour","sens_inverse")
	ui.inverser()
	ui.serie(3)
	_ok(ui.pistes.size()==8 and ui.selection_trace.depart=="Anse nord","detours_en_ville")
	await _photo("detours")
	ui.serie(4)
	_ok(ui.pistes.size()==8 and ui.selection_trace.depart=="District est 6","promenades_de_la_cite")
	await _photo("rues")
	_touche(KEY_TAB)
	_ok(ui.famille==5 and ui.pistes.size()==8 and ui.selection_trace.depart=="Corniche","promenades_paysages")
	_ok(absf(ui.selection_trace.longueur-256.13)<.1,"sente_des_aiguilles")
	await _photo("paysages")
	var bornes_valides:=true
	var onglets:=0
	var borne:=32.
	for enfant in ui.panneau.get_children():
		if enfant is Button and enfant.text in Guide.GROUPES:
			var rect:Rect2=enfant.get_rect()
			if rect.position.x<borne+6. or rect.end.x>695.: bornes_valides=false
			onglets+=1
			borne=rect.end.x
	_ok(bornes_valides and onglets==Guide.GROUPES.size(),"titres_des_promenades")
	var lisible:=true
	for i in ui.pistes.size():
		ui.choisir_piste(i)
		var b:Button=ui.reperes[i]
		var titre:float=ui.gras.get_string_size(b.text,HORIZONTAL_ALIGNMENT_LEFT,-1,15).x
		var texte:float=ui.texte.get_string_size(ui.regard.text,HORIZONTAL_ALIGNMENT_LEFT,-1,15).x
		if titre+15.>234. or texte>651. or ui.regard.text.is_empty(): lisible=false
	_ok(lisible,"legendes_des_paysages")
	ui.choisir_piste(5)
	var sorbier:RefCounted=ui.selection_trace
	_ok(sorbier.a_voir(750.).contains("moulin") and sorbier.a_voir(480.).contains("sorbier")
		and ui.regard.text==sorbier.a_voir(ui.options.horizon),"portee_de_la_vue_du_col")
	_ok(ui.pistes[2].a_voir(750.).contains("lac") and ui.pistes[2].a_voir(450.).contains("herbes"),
		"portee_de_la_vue_du_pre")
	await _photo("sorbier")
	ui.serie(1)
	ui.reperes[0].pressed.emit()
	_ok(ui.lancer.has_focus(),"depart_accessible_manette")
	ui.lancer.pressed.emit()
	await _images(9)
	_ok(not jeu.attente and ui.hud.guide!=null and jeu.joueur.is_on_floor(),"depart_promenade")
	var regard:float=jeu.joueur.cap
	_ok(absf(wrapf(regard-ui.hud.guide.direction,-PI,PI))<.055,"orientation_promenade")
	var origine:Vector3=jeu.joueur.position
	jeu.commande_test=Vector3.FORWARD
	for k in Engine.physics_ticks_per_second: await get_tree().physics_frame
	jeu.commande_test=Vector3.ZERO
	await _images(9)
	_ok(ui.hud.guide.avance>2. and jeu.joueur.position.distance_to(origine)>2.,"avance_promenade")
	await _photo("guide")
	_touche(KEY_TAB)
	await _images(2)
	_ok(ui.mini.ouverte and ui.mini.fond.voies.sentier==ui.hud.guide,"trace_sur_mini")
	await _photo("mini_guide")
	_touche(KEY_M)
	_ok(not ui.mini.is_visible_in_tree() and ui.mini.ouverte,"carte_sans_superposition")
	var place:Vector3=jeu.joueur.position
	_ok(ui.promenades and ui.lancer.text.begins_with("Reprendre"),"carte_en_marche")
	await _photo("plan_en_marche")
	ui.lancer.pressed.emit()
	_ok(not jeu.attente and place.distance_to(jeu.joueur.position)<.01,"reprise_sans_deplacement")
	_touche(KEY_M)
	jeu._action("arreter")
	await _images(2)
	_ok(ui.mini.is_visible_in_tree() and not ui.mini.fond.voies.sentier,"mini_sans_trace")
	_touche(KEY_TAB)
	_ok(not jeu.attente and ui.hud.guide==null and place.distance_to(jeu.joueur.position)<.01,"liberte_apres_suivi")
	jeu._repere(0)
	await _images(9)

func _preferences() -> void:
	var p = preload("res://preferences.gd").new(true)
	p.qualite(4)
	p.donnees.fov = 55
	p.donnees.son = .315
	p.sauver()
	p.charger("quest")
	p.donnees.angle = 45
	p.sauver()
	p._reprendre_commandes()
	p.charger("pc")
	_ok(p.migre and p.donnees.fov==55 and p.donnees.son==.315 and p.donnees.qualite==2 and p.donnees.auto_echelle,"reprise_sans_ancien_ultra")
	var uhd := Vector2i(3840,2160)
	_ok(p.echelle_pour(Vector2i(1280,720))==100 and p.echelle_pour(Vector2i(1920,1080))==100 and p.echelle_pour(Vector2i(2560,1440))==80 and p.echelle_pour(uhd)==55,"echelle_selon_fenetre")
	p.qualite(4)
	_ok(not p.donnees.auto_echelle and p.echelle_pour(uhd)==120,"ultra_libre")
	p.charger("quest")
	_ok(p.donnees.angle==45 and p.echelle_pour(uhd)==85 and p.cible()==72,"profil_quest_independant")
	p.charger("cv1")
	_ok(p.echelle_pour(uhd)==90 and p.cible()==90,"profil_cv1_independant")
	p.charger("pc")
	p.suivi=dossier+"reprise-test.cfg"
	_ok(p.marquer_rendu()==OK and not FileAccess.file_exists(p.suivi),"equilibre_sans_temoin")
	p.qualite(4)
	p.donnees.aa=3
	p.donnees.echelle=160
	p.sauver()
	_ok(p.dimensions(uhd)==Vector2i(6144,3456) and p.echantillons(uhd)==169869312,"charge_4k_maximale")
	_ok(p.marquer_rendu()==OK and FileAccess.file_exists(p.suivi),"temoin_avant_rendu")
	_ok(not p.reprendre_rendu() and p.donnees.qualite==4,"instance_en_cours")
	_ok(p.fin_rendu()==OK and not FileAccess.file_exists(p.suivi),"fermeture_normale")
	p.charger("pc")
	_ok(not p.reprendre_rendu() and p.donnees.aa==3 and p.donnees.echelle==160,"ultra_retenu")
	var temoin := ConfigFile.new()
	temoin.set_value("session","processus",-1)
	temoin.save(p.suivi)
	p.charger("quest")
	_ok(not p.reprendre_rendu() and p.donnees.angle==45 and FileAccess.file_exists(p.suivi),"suivi_pc_isole")
	p.charger("pc")
	_ok(p.reprendre_rendu() and p.donnees.qualite==2 and p.donnees.auto_echelle and p.donnees.aa==1,"repli_apres_interruption")
	_ok(p.donnees.fov==55 and p.donnees.son==.315 and p.fin_rendu()==OK and not FileAccess.file_exists(p.suivi),"repli_garde_commandes")


func _sur_la_place() -> bool:
	var j:CharacterBody3D=jeu.joueur
	var ici:=Vector2(j.position.x,j.position.z)
	var avant:Vector3=-j.camera.global_basis.z
	var portail:=Vector2(2834.,3062.)
	return ici.distance_to(Vector2(2846.,3148.))<.035 and j.is_on_floor() and j.accessible(j.position) \
		and j.camera.current and not j.libre and Vector2(avant.x,avant.z).normalized().dot((portail-ici).normalized())>.999 \
		and jeu.interface.hud.nom=="Cité du Départ" and not jeu.village.hameau.bilan().physique

func _menus() -> void:
	_ok(jeu.attente,"entree_menu")
	await _photo("accueil")
	_ok(jeu.presentation.current and jeu.interface.commande.text=="Partir de la Cité","accueil_cite")
	jeu.interface.commande.pressed.emit()
	await _images(10)
	_ok(not jeu.attente and _sur_la_place(),"arrivee_cite")
	await _photo("grande_place")
	var mode:=Input.mouse_mode
	_touche(KEY_TAB)
	await _images(3)
	var mini:Control=jeu.interface.mini
	_ok(not jeu.attente and mini.is_visible_in_tree() and mini.niveau==0 and mini.mouse_filter==Control.MOUSE_FILTER_IGNORE and mode==Input.mouse_mode,"mini_ouverte_en_jeu")
	await _photo("mini_place")
	var premiere:Vector2=mini.ici
	jeu.commande_test=Vector3.FORWARD
	await _images(15)
	# process_frame précède _process. Comparer les pieds et la carte
	# après l’actualisation de la même image, encore en pleine marche.
	if rendu: await RenderingServer.frame_post_draw
	else: await get_tree().physics_frame
	var marche:Vector3=jeu.joueur.position
	var erreur_m:float=mini.ici.distance_to(Vector2(marche.x,marche.z))
	mesures["mini_ecart_m"]=erreur_m
	_ok(erreur_m<.001 and mini.ici.distance_to(premiere)>.2 and mini.centre==mini.ici,"mini_marche")
	jeu.commande_test=Vector3.ZERO
	for i in ceili(Engine.physics_ticks_per_second*.2):
		await get_tree().physics_frame
	_ok(jeu.joueur.position.z<3147.76 and jeu.joueur.is_on_floor(),"premiers_pas_cite")
	var ancre:Vector3=jeu.joueur.position
	_touche(KEY_V)
	await _images(2)
	_ok(mini.niveau==1 and mini.centre==mini.ici and mini.pas>5.,"mini_region")
	await _photo("mini_region")
	_touche(KEY_V)
	await _images(2)
	_ok(mini.niveau==2 and mini.centre==Vector2(2834,-218) and mini.localiser(mini.ici).y>mini.size.y*.7,"mini_plateau")
	await _photo("mini_plateau")
	_touche(KEY_F2)
	_ok(not mini.is_visible_in_tree(),"mini_sous_f2")
	_touche(KEY_F2)
	_touche(KEY_ESCAPE)
	_ok(not mini.is_visible_in_tree() and mini.ouverte,"mini_sous_pause")
	jeu.interface.commande.pressed.emit()
	await _images(2)
	_ok(jeu.joueur.position.distance_to(ancre)<.05 and not jeu.attente,"reprise_sur_place")
	_ok(mini.is_visible_in_tree() and mini.niveau==2,"reprise_mini_plateau")
	_touche(KEY_TAB)
	_ok(not mini.ouverte and not mini.visible and not jeu.attente,"mini_fermee")
	_pad(JOY_BUTTON_X)
	_pad(JOY_BUTTON_RIGHT_STICK)
	await _images(2)
	_ok(mini.manette and mini.visible and mini.niveau==0 and mini.centre==mini.ici,"mini_manette")
	_pad(JOY_BUTTON_X)
	_touche(KEY_ESCAPE)
	jeu._action("options")
	for i in 4:
		jeu.interface._onglet(i)
		await _images(2)
		_ok(jeu.interface.onglet==i,"onglet_%d"%i)
		if i==0 or "--court" not in args: await _photo("reglages_%d"%i)
	jeu.interface._onglet(0)
	var initiale: int = jeu.profil.donnees.echelle
	var aa: int=jeu.profil.donnees.aa
	var base: int=jeu.profil.donnees.qualite
	var distance: int=jeu.profil.donnees.horizon
	var valeur: float=get_viewport().scaling_3d_scale
	var avant: int=get_viewport().msaa_3d
	# Cette succession reste une proposition. Même à la résolution maximale du
	# moniteur de test, le GPU ne doit pas recevoir ces valeurs intermédiaires.
	jeu._modifier("qualite",4)
	for cr in range(55,161,5): jeu._modifier("echelle",cr)
	jeu._modifier("aa",3)
	jeu._adapter_resolution()
	await _images(2)
	_ok(jeu.edition.donnees.echelle==160 and not jeu.edition.donnees.auto_echelle,"curseur_verrouille")
	_ok(jeu.profil.donnees.horizon==distance and jeu.profil.donnees.aa==aa and jeu.profil.donnees.qualite==base,"choix_en_attente")
	_ok(is_equal_approx(get_viewport().scaling_3d_scale,valeur) and get_viewport().msaa_3d==avant,"pas_de_reallocation_intermediaire")
	_ok(jeu.interface.pied.text.contains("MSAA 8×"),"apercu_charge")
	if "--court" not in args: await _photo("charge_proposee")
	jeu._action("defaut")
	_ok(jeu.edition.donnees.qualite==2 and jeu.profil.donnees.qualite==base,"defaut_differe")
	jeu._modifier("qualite",base)
	jeu._modifier("echelle",70)
	jeu._modifier("aa",0)
	jeu._action("retour")
	_ok(jeu.edition==null and not jeu.profil.donnees.auto_echelle and jeu.profil.donnees.aa==0 and is_equal_approx(get_viewport().scaling_3d_scale,.70),"validation_groupee")
	jeu._action("options")
	jeu._modifier("aa",aa)
	jeu._modifier("auto_echelle",true)
	_ok(jeu.edition.donnees.echelle==initiale and jeu.edition.donnees.auto_echelle,"curseur_reinitialise")
	await _images(1)
	_touche(KEY_ESCAPE)
	_ok(jeu.edition==null and jeu.profil.donnees.echelle==initiale and jeu.profil.donnees.aa==aa and is_equal_approx(get_viewport().scaling_3d_scale,valeur),"echap_valide_reglages")
	# Préparer les arguments des deux lancements sans relancer le processus.
	var depart:Dictionary=jeu.profil.donnees.duplicate()
	var casque:String=jeu.profil.profil_vr
	jeu._action("options")
	jeu._modifier("profil_vr","quest")
	jeu._modifier("horizon",120)
	jeu._modifier("echelle",70)
	jeu._modifier("soir",.5)
	var secours:PackedStringArray=jeu._preparer_vr(true)
	_ok("--profil=quest" in secours and "--rendu-vr-par-defaut" in secours and jeu.profil.donnees==depart and jeu.edition==null,"secours_vr_garde_rendu_pc")
	jeu._action("options")
	jeu._modifier("profil_vr",casque)
	jeu._modifier("limite",45)
	var normal:PackedStringArray=jeu._preparer_vr(false)
	_ok("--profil="+casque in normal and "--rendu-vr-par-defaut" not in normal and jeu.profil.donnees.limite==45,"lancement_vr_valide_reglages")
	jeu._action("options")
	jeu._modifier("limite",depart.limite)
	jeu._modifier("inverse",not depart.inverse)
	_touche(KEY_ESCAPE)
	jeu._action("options")
	jeu._modifier("inverse",depart.inverse)
	jeu._modifier("horizon",120)
	jeu._modifier("detail",10)
	jeu._modifier("aa",0)
	_touche(KEY_M)
	_ok(jeu.edition==null and jeu.profil.donnees==depart and get_viewport().msaa_3d==avant and jeu.village.plateau.horizon==distance,"plan_garde_rendu_pc_et_commandes")
	var ui:Control=jeu.interface
	_ok(ui.region==0 and ui.carte.marqueurs.size()==9,"ensemble_plateau")
	await _photo("plateau")
	var atlas:Control=ui.carte
	var pivot:=atlas.size*.5+Vector2(12.,17.)
	var p:Vector2=atlas.centre+(pivot-atlas.size*.5)*atlas.pas
	atlas.zoom(.45,pivot)
	_ok(atlas.localiser(p).distance_to(pivot)<.008,"zoom_ancre")
	atlas.recentrer()
	_ok(atlas.localiser(atlas.ici).distance_to(atlas.size*.5)<.2,"recentrer")
	atlas.cadrer()
	_touche(KEY_TAB)
	_ok(ui.region==1 and ui.carte.arbres.size()==946,"arbres_du_plan")
	await _photo("plan")
	_ok(jeu.village.plateau.reseau.appuis.size()==jeu.joueur.POINTS.size(),"appui_de_chaque_lieu")
	var annonces: Dictionary={}
	for i in range(1,jeu.joueur.REGIONS.size()):
		if i>1: _touche(KEY_TAB)
		var groupe:Array=jeu.joueur.REGIONS[i][1]
		_ok(ui.region==i and ui.reperes.size()==groupe.size() and ui.carte.marqueurs.size()==groupe.size(),"carte_region_"+str(i))
		for id in groupe:
			annonces[id]=true
			_ok(ui.carte._choix(ui.carte.marqueurs[id])==id,"pastille_"+str(id))
		if "--plans" in args and i>1: await _photo("carte_"+str(i))
	_ok(annonces.size()==jeu.joueur.POINTS.size(),"ensemble_destinations")
	var manette:=InputEventJoypadButton.new()
	manette.button_index=JOY_BUTTON_RIGHT_SHOULDER
	manette.pressed=true
	jeu.commande_forcee=true
	jeu._input(manette)
	_ok(ui.region==0,"region_manette_suivante")
	manette.button_index=JOY_BUTTON_LEFT_SHOULDER
	jeu._input(manette)
	jeu.commande_forcee=false
	_ok(ui.region==jeu.joueur.REGIONS.size()-1,"region_manette_precedente")
	ui.region_plan(7)
	var vue:Control=ui.carte
	var clic:=InputEventMouseButton.new()
	clic.button_index=MOUSE_BUTTON_LEFT
	clic.pressed=true
	clic.position=vue.marqueurs[52]
	vue._gui_input(clic)
	var glisser:=InputEventMouseMotion.new()
	glisser.position=clic.position+Vector2(12.,38.)
	glisser.button_mask=MOUSE_BUTTON_MASK_LEFT
	vue._gui_input(glisser)
	clic.pressed=false
	vue._gui_input(clic)
	_ok(jeu.attente and vue.centre!=vue.ancre,"glisser_sans_voyager")
	clic.position=vue.marqueurs[52]
	clic.pressed=true
	vue._gui_input(clic)
	clic.pressed=false
	vue._gui_input(clic)
	await _images(6)
	_ok(not jeu.attente and jeu.joueur.position.distance_to(Vector3(-844.1,61.72,1648.))<.1,"clic_terrasse")
	_touche(KEY_M)
	_ok(ui.region==0 and ui.carte.ici.distance_to(Vector2(-844.1,1648.))<.1,"position_depuis_terrasse")
	_touche(KEY_ESCAPE)
	if "--plans" in args: await _promenades()
	jeu._repere(0)
	await _images(10)
	_ok(not jeu.attente and jeu.joueur.camera.current,"entree_marche")
	await _photo("place")

# La simulation tourne à 90 Hz sur écran. Mesurer la durée des déplacements
# avant de vérifier leur résultat, y compris avec un rendu forcé à 60 i/s.
func _duree_physique(secondes:float) -> void:
	for i in ceili(Engine.physics_ticks_per_second*secondes):
		await get_tree().physics_frame

func _allures() -> void:
	var j:CharacterBody3D=jeu.joueur
	var debut:=j.position
	var cap:float=j.cap
	var angle:float=j.tangage
	# Segment dégagé en bordure de la place d’Horunka.
	for course:bool in [false,true]:
		j.placer(Vector3(.18,0.,14.4),0.,0.)
		await _duree_physique(.14)
		var avant:int=j.nbr_collisions
		jeu.commande_test=Vector4(0.,0.,-1.,1. if course else 0.)
		await _duree_physique(.39)
		var p:=j.position
		var n:=roundi(Engine.physics_ticks_per_second*.5)
		for k in n: await get_tree().physics_frame
		var vitesse:float=(p.z-j.position.z)*Engine.physics_ticks_per_second/n
		var depart:=j.position
		jeu.commande_test=Vector3.ZERO
		await _duree_physique(.25)
		var arret:=depart.distance_to(j.position)
		var cle:="course" if course else "marche"
		mesures["allure_"+cle]={"metres_seconde":vitesse,"arret_m":arret}
		print("Allure ",cle," ",vitesse," m/s, arrêt ",arret," m")
		_ok(absf(vitesse-(10. if course else 6.25))<.035,"vitesse_"+cle)
		_ok(arret<(.58 if course else .25) and j.nbr_collisions==avant and j.velocity.length()<.05,"arret_"+cle)
	j.placer(debut,cap,angle)
	await _duree_physique(.14)

func _commandes() -> void:
	var j: CharacterBody3D = jeu.joueur
	var p := j.position
	jeu.commande_test = Vector3.FORWARD
	await _images(15)
	jeu.commande_test = Vector3.ZERO
	await _images(7)
	_ok(p.distance_to(j.position)>.23,"mouvement")
	_touche(KEY_SPACE)
	await _duree_physique(.13)
	_ok(j.position.y > p.y+.09,"saut")
	await _duree_physique(.75)
	_ok(j.is_on_floor() and absf(j.position.y-2.1)<.05,"atterrissage")
	_touche(KEY_F)
	_ok(j.libre and j.mobile.current,"camera_libre")
	var sol := j.position
	_touche(KEY_TAB)
	jeu.commande_test = Vector3.UP+Vector3.FORWARD
	await _images(11)
	jeu.commande_test = Vector3.ZERO
	_ok(j.mobile.global_position.y>sol.y+2.03,"elevation")
	await _images(3)
	var mini:Control=jeu.interface.mini
	var camera:Vector3=j.mobile.global_position
	_ok(mini.is_visible_in_tree() and mini.ici.distance_to(Vector2(camera.x,camera.z))<.02 and mini.ici.distance_to(Vector2(sol.x,sol.z))>.3 and is_equal_approx(mini.cap,j.mobile.rotation.y),"mini_vol")
	_touche(KEY_TAB)
	_touche(KEY_F)
	_ok(not j.libre and j.position.distance_to(sol)<.032,"retour_marche")
	_touche(KEY_R)
	await _images(10)
	_ok(_sur_la_place() and not jeu.interface.hud.guide,"retour_grande_place")
	jeu._repere(0)
	await _images(8)
	_ok(jeu.interface.hud.nom=="Horunka" and jeu.village.hameau.bilan().physique,"temoin_horunka")
	_touche(KEY_F3)
	await _images(10)
	await _photo("diagnostic")
	_touche(KEY_F3)
	_touche(KEY_ESCAPE)
	_ok(jeu.attente,"pause")
	_touche(KEY_ESCAPE)
	_ok(not jeu.attente,"reprise")
	jeu.interface.hud.temps = 0.
	jeu.interface.hud.depuis = 0.

func _capture_en_marche() -> void:
	# Dans le dossier du contrôle, sans toucher aux captures du joueur.
	var j: CharacterBody3D=jeu.joueur
	var debut:=j.position
	jeu.commande_test=Vector3.BACK
	_touche(KEY_F9)
	_touche(KEY_F9)
	var limite:=Time.get_ticks_msec()+8000
	var n:=0
	while jeu.capture_en_cours and Time.get_ticks_msec()<limite:
		await get_tree().process_frame
		n+=1
	jeu.commande_test=Vector3.ZERO
	var photo:Dictionary=jeu.donnee_capture
	var ok:bool=not jeu.capture_en_cours and photo.get("erreur","")==error_string(OK)
	_ok(ok,"capture_terminee")
	if not ok: return
	var png:=Image.load_from_file(dossier+photo.fichier)
	_ok(png!=null and png.get_size()==get_window().size,"png_relu")
	var distance:=debut.distance_to(j.position)
	mesures["f9"]={"images":n,"distance_m":distance,"lecture_ms":photo.extraction_ms,"total_ms":photo.temps_total_ms}
	_ok(n>1 and distance>.002,"capture_sans_pause")
	var prises:=0
	for nom in DirAccess.get_files_at(dossier):
		if nom.begins_with("aincrad_") and nom.ends_with(".png"): prises+=1
	_ok(prises==1,"capture_unique")

func _promenade() -> void:
	# Parcours aux commandes de la capsule. Aucun déplacement de la caméra
	# pendant les mesures et aucune lecture de pixels entre deux pas.
	var j: CharacterBody3D=jeu.joueur
	var c=jeu.village.couvert
	var avant:=Engine.max_fps
	var cible:float=jeu.journal.cible
	var mesurer:bool=jeu.mesure_pc>=0
	Engine.max_fps=0 if mesurer else 60
	jeu.journal.cible=60.
	var parcours: Array=[]
	for etape in [
		["place",.18,14.4,.18,1.4,.048],["treille",21.33,1.56,21.33,14.56,.217],
		["sous_bois",-110.,-59.68,-99.65,-51.81,-.165],["racines",217.,-48.,230.,-48.,-.236]]:
		var nom: String=etape[0]
		var debut:=Vector3(etape[1],0.,etape[2])
		var arrivee:=Vector3(etape[3],0.,etape[4])
		var dir:Vector3=(arrivee-debut).normalized()
		debut.y=jeu.village.altitude(debut)+.041
		j.repartir(0)
		j.position=debut
		j.pos_sure=debut
		j.cap=atan2(-dir.x,-dir.z)
		j.tangage=etape[5]
		j.camera.rotation=Vector3(j.tangage,j.cap,0)
		if mesurer:
			jeu.interface.hud.avis("Mesure   ·   %s   ·   %d / 4   ·   Échap   interrompre"%[
				jeu.profil.NOMS[jeu.mesure_pc],parcours.size()+1],30.)
		var stable:=await _attendre_secteurs()
		if mesurer: await _images(24)
		if jeu.termine: return
		_ok(stable>0 and j.accessible(j.position) and j.is_on_floor(),"depart_"+nom)
		var dt:Array[float]=[]
		var cout:Array[float]=[]
		var gpu:Array[float]=[]
		var duree_ms:=.0
		var ecarts:Array[float]=[]
		var brut:Array[float]=[]
		var manques:=0
		var pic_ramure:=0
		var pic_rameaux:=0
		var alertes:int=c.rattrapages
		var pas_hors_sol:=0
		var erreurs:int=c.erreurs
		var chocs:int=j.nbr_collisions
		var precedent:=Time.get_ticks_usec()
		var oeil:Vector3=j.camera.global_position
		var pied:Vector3=j.position
		var tick:=Engine.get_physics_frames()
		var instant:=tick+Engine.get_physics_interpolation_fraction()
		# Les quatre témoins font environ treize mètres. Conserver leurs extrémités
		# et leurs quatre secondes pour comparer les rendus antérieurs.
		const VITESSE_TEMOIN:=3.32
		jeu.commande_test=Vector3.FORWARD*(VITESSE_TEMOIN/j.VITESSE)
		while Engine.get_physics_frames()-tick<4*Engine.physics_ticks_per_second:
			await get_tree().process_frame
			if rendu: await RenderingServer.frame_post_draw
			if jeu.termine: return
			var t:=Time.get_ticks_usec()
			var physique:=Engine.get_physics_frames()+Engine.get_physics_interpolation_fraction()
			if physique-tick>.35*Engine.physics_ticks_per_second:
				var attendu:float=(physique-instant)*VITESSE_TEMOIN/Engine.physics_ticks_per_second
				ecarts.append(1000.*absf((j.camera.global_position-oeil).dot(dir)-attendu))
				brut.append(1000.*absf((j.position-pied).dot(dir)-attendu))
				dt.append((t-precedent)*.001)
				duree_ms+=(t-precedent)*.001
				if rendu: gpu.append(RenderingServer.viewport_get_measured_render_time_gpu(jeu.journal.vue))
				cout.append(c.cout_us*.001)
				pic_ramure=maxi(pic_ramure,jeu.village.frondaison.dernier_cout_us)
				pic_rameaux=maxi(pic_rameaux,jeu.village.frondaison.nombre)
				if not j.is_on_floor(): pas_hors_sol+=1
				for bande in [0,1,3,4,5,6,7]:
					var cote:float=c.MAILLES[bande]
					var cle:=Vector3i(floori(j.position.x/cote),bande,floori(j.position.z/cote))
					if c.adresses.has(cle) and not c.actifs.has(cle): manques+=1
			oeil=j.camera.global_position
			pied=j.position
			instant=physique
			precedent=t
		jeu.commande_test=Vector3.ZERO
		var distance:float=(j.position-debut).dot(dir)
		for tableau in [ecarts,brut,dt,cout,gpu]: tableau.sort()
		var mesure:Dictionary={"lieu":nom,"distance_m":distance,"images":dt.size(),"manques":manques,
			"pic_ramure_ms":pic_ramure*.001,"pic_rameaux":pic_rameaux,
			"rattrapages":c.rattrapages-alertes,"hors_sol":pas_hors_sol,"chocs":j.nbr_collisions-chocs}
		if dt.size()>1:
			var p:=floori(dt.size()*.95)
			if rendu:
				mesure.merge({"fps":1000.*dt.size()/maxf(duree_ms,.01),"gpu_p95_ms":gpu[p],
					"p99_ms":dt[floori(dt.size()*.99)],
					"vram_mio":Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED)/1048576.})
				_ok(ecarts[p]<3.,"camera_reguliere_"+nom)
			mesure.merge({"p50_ms":dt[dt.size()>>1],"p95_ms":dt[p],"pic_ms":dt.back(),"p95_secteurs_ms":cout[p],
				"p95_ecart_oeil_mm":ecarts[p],"p95_ecart_physique_mm":brut[p]})
		parcours.append(mesure)
		_ok(distance>12.6 and distance<14.1 and j.nbr_collisions==chocs and j.is_on_floor(),"passage_"+nom)
		_ok(manques==0 and c.erreurs==erreurs and pas_hors_sol==0,"sol_visible_"+nom)
		await _images(9)
		if rendu and not mesurer: await _photo("marche_"+nom)
	mesures["marche"]=parcours
	jeu.journal.ecrire("promenade",{"etapes":parcours},true)
	if rendu and not mesurer: await _capture_en_marche()
	j.repartir(0)
	Engine.max_fps=avant
	jeu.journal.cible=cible
	await _attendre_secteurs()

func _rapport_pc() -> String:
	var en_tete:Dictionary=jeu.journal.en_tete
	var p:Dictionary=jeu.profil.donnees
	var fenetre:=get_window().size
	var taille:Vector2i=jeu.profil.dimensions(fenetre)
	mesures["machine"]=en_tete
	mesures["profil"]=p.duplicate()
	mesures["portees"]=Portees.bilan(p)
	mesures["taille_3d"]=[taille.x,taille.y]
	_ok(p.qualite==jeu.mesure_pc and not p.vsync and p.limite==0,"profil_mesure")
	_ok(fenetre==Vector2i(en_tete.fenetre[0],en_tete.fenetre[1]),"taille_constante")
	var lignes:=PackedStringArray([
		"Aincrad %s   ·   Marche en %s   ·   %s UTC"%[en_tete.version,jeu.profil.NOMS[p.qualite],Time.get_datetime_string_from_system(true)],
		"%s   ·   %s"%[en_tete.processeur,en_tete.gpu],
		"Godot %s   ·   %s   ·   %s"%[en_tete.moteur,en_tete.rendu,en_tete.pilote],
		"Fenêtre %d × %d   ·   Scène estimée %d × %d   ·   Échelle %d %%   ·   %s"%[
			fenetre.x,fenetre.y,taille.x,taille.y,p.echelle,jeu.profil.AA[p.aa]],
		Portees.resume(p),
		"Champ vertical %d°   ·   VSync coupée   ·   Cadence libre"%p.fov,
		"", "Trajet          i/s      P95 ms   P99 ms   GPU P95 ms    Mémoire Mio   Images"
	])
	var titres:={"place":"Place","treille":"Glycine","sous_bois":"Sous-bois","racines":"Racines"}
	var manques:=0
	var chocs:=0
	for r in mesures.marche:
		manques+=r.manques
		chocs+=r.chocs
		if not r.has("fps"):
			lignes.append("%s   ·   Échantillon insuffisant"%titres[r.lieu])
			_ok(false,"echantillon_"+r.lieu)
			continue
		lignes.append("%-13s %6.1f    %7.2f  %7.2f      %7.2f       %8.0f     %5d"%[
			titres[r.lieu],r.fps,r.p95_ms,r.p99_ms,r.gpu_p95_ms,r.vram_mio,r.images])
	lignes.append("")
	lignes.append("%d secteurs manquants sous les pieds   ·   %d chocs   ·   %d contrôles en échec"%[manques,chocs,echecs.size()])
	if not echecs.is_empty(): lignes.append("À examiner   "+", ".join(echecs))
	lignes.append("Comparer à version, taille de fenêtre et profil identiques. Les écarts de pilote et de fréquence comptent.")
	lignes.append("P95 et P99 indiquent les temps sous lesquels passent 95 et 99 % des images. À 60 i/s, le budget est de 16,67 ms.")
	lignes.append("La mémoire vidéo est estimée par Godot à la fin de chaque trajet. Les mesures commencent après stabilisation.")
	lignes.append("Détail local dans resultat.json. Aucun envoi automatique.")
	return "\ufeff"+"\r\n".join(lignes)+"\r\n"

func _portee_herbe() -> void:
	# La caméra peut occuper n'importe quel point du mètre carré central.
	# Vérifier les distances bord à bord, y compris aux coordonnées négatives.
	var prairie=jeu.village.prairie
	var donnees: Dictionary=jeu.profil.donnees
	var options:=donnees.duplicate()
	var compte: Array=[]
	for niveau in 5:
		options.vegetation=niveau
		prairie.regler(options)
		var rayon:float=prairie.HERBE[niveau]
		var poses:Dictionary={}
		var n:=0
		for lot in prairie.herbe.get_children():
			for i in lot.multimesh.instance_count:
				var p:Vector3=lot.position+lot.multimesh.get_instance_transform(i).origin
				poses[Vector2i(floori(p.x),floori(p.z))]=true
				n+=1
		var entier:=n==poses.size()
		var bord:=ceili(rayon)+1
		var regard:=Rect2(Vector2.ZERO,Vector2.ONE)
		for x in range(-bord,bord+1):
			for z in range(-bord,bord+1):
				var cellule:=Rect2(Vector2(x,z),Vector2.ONE)
				var proche:=Vector2(x,z).clamp(regard.position,regard.end)
				var distance:=proche.distance_to(proche.clamp(cellule.position,cellule.end))
				if distance<rayon and not poses.has(Vector2i(x,z)): entier=false
		compte.append(n)
		_ok(entier,"herbe_continue_%d"%niveau)
	mesures["herbe_m2"]=compte
	prairie.regler(donnees)

func _demi_tour() -> void:
	# La cime conserve tous les départs de rameaux visibles à l’écran.
	var cam:=Camera3D.new()
	add_child(cam)
	var p:=Vector3(-66,0,4)
	p.y=jeu.village.altitude(p)+1.67
	cam.global_position=p
	jeu.village.couvert.initialiser(p)
	var f=jeu.village.frondaison
	f.ajuster(p)
	var origines:Array[Vector3]=[]
	for groupe in f.groupes:
		if not groupe.visible: continue
		var m:MultiMesh=groupe.multimesh
		for i in m.visible_instance_count: origines.append(m.get_instance_transform(i).origin)
	var ecartes:=0
	var controles:=0
	var manques:=0
	for angles in [Vector3(0,0,68),Vector3(0,5,68),Vector3(0,180,68),Vector3(67,180,55),
			Vector3(71,-89,55),Vector3(61,62,110),Vector3(-20,63,110)]:
		cam.rotation_degrees=Vector3(angles.x,angles.y,0)
		cam.fov=angles.z
		f.ajuster(p,cam)
		ecartes=maxi(ecartes,f.hors_champ)
		var vus:Dictionary={}
		for groupe in f.groupes:
			if not groupe.visible: continue
			var m:MultiMesh=groupe.multimesh
			for i in m.visible_instance_count: vus[m.get_instance_transform(i).origin]=true
		for depart in origines:
			if cam.is_position_in_frustum(depart):
				controles+=1
				if not vus.has(depart): manques+=1
	cam.free()
	mesures["orientations"]={"total":origines.size(),"hors_champ_max":ecartes,"sondes":controles,"manques":manques}
	_ok(controles>0 and ecartes>0 and manques==0,"demi_tour_rameaux")

func _herbier() -> void:
	if rendu:
		_portee_herbe()
		_demi_tour()
	var f=jeu.village.frondaison
	_ok(f.dessins.size()==8 and f.groupes.size()==8 and f.pres.size()==7,"essences_rameaux")
	var lots:Dictionary=jeu.village.statistiques.pieces
	_ok(lots.ramure==816 and lots.plantation==6780,"plantations")
	for cas in [
		["buisson",Vector3(75.2,4.574,78.247),false],
		["canopée",Vector3(29.383,23.869,180.324),true],
		["îlot",Vector3(312.352,74.207,-916.54),true],
	]:
		jeu.village.couvert.initialiser(cas[1])
		f.ajuster(cas[1])
		var n: int=f.nombre if cas[2] else f.semis
		mesures[cas[0]+"_instances"]=n
		_ok(n>0,"volume_"+cas[0])
	f.ajuster(Vector3(820.,871.,1310.))
	var vide:bool=f.nombre==0 and f.semis==0
	for m in f.pres+f.groupes:
		vide=vide and not m.visible
	_ok(vide,"loin_des_rameaux")
	jeu.village.couvert.initialiser(get_viewport().get_camera_3d().global_position)
	f.ajuster(get_viewport().get_camera_3d().global_position)

func _attendre_secteurs() -> int:
	# La boucle de jeu continue seule de charger, sans passer par le chemin
	# synchrone du banc d'images. Laisser le temps de visiter les huit bandes.
	var c=jeu.village.couvert
	var debut:=Time.get_ticks_msec()
	for n in 1200:
		# En mode accéléré, 400 images peuvent occuper moins de temps réel
		# que les lectures. Laisser le fil de travail avancer comme sur écran.
		if not rendu: OS.delay_usec(1300)
		await _images(1)
		if Time.get_ticks_msec()-debut>12000: return -1
		if n>11 and c.attente()==0 and c.tache<0 and not c.origines.has(Vector3.INF):
			return n+1
	return -1

func _secteurs() -> void:
	var j: CharacterBody3D=jeu.joueur
	var c=jeu.village.couvert
	var f=jeu.village.frondaison
	var contexte:Dictionary=jeu.profil.donnees.duplicate()
	j.repartir(0)
	var lieu:Vector3=j.position
	await _images(3)
	var b:Dictionary=c.bilan()
	_ok(b.etage==1 and b.disponibles==jeu.village.donnees.couvert.secteurs and b.actifs<b.disponibles and jeu.village.plateau.actives.size()<jeu.village.plateau.grille.size(),"seul_plateau_actif")
	var n_reperes:=0
	var historique: Array=[]
	var passages:=0
	var manques:=0
	var serie: Array[float]=[]
	var ouvriers: Array[int]=[]
	var erreurs:=0
	var lectures:=0
	# Deux départs, dont un en vol accéléré. Le marcheur garde le point
	# d'où il a décollé. La caméra sort complètement du domaine des plantes.
	for tour in 2:
		_touche(KEY_F)
		var position: Vector3=j.mobile.global_position
		var point:=Vector3(-1401.,27.,-557.) if tour==0 else Vector3(1364.,29.,-546.)
		var t0:=Time.get_ticks_usec()
		for i in 94:
			var p:=position.lerp(point,float(i)/93.)
			p.y=jeu.village.altitude(p)+lerpf(1.7,28.,smoothstep(.0,.32,float(i)/93.))
			j.mobile.global_position=p
			j.mobile.look_at(p+Vector3(-17. if tour==0 else 17.,-3.,-6.))
			await _images(1)
			var t:=Time.get_ticks_usec()
			if i>1: serie.append((t-t0)*.001)
			t0=t
			ouvriers.append(c.cout_us)
			for bande in [0,1,3,4,5]:
				var m:float=c.MAILLES[bande]
				var cle:=Vector3i(floori(p.x/m),bande,floori(p.z/m))
				if c.adresses.has(cle):
					passages+=1
					if not c.actifs.has(cle): manques+=1
		j.mobile.global_position=Vector3(7400.,171.,5420.)
		var relache:=await _attendre_secteurs()
		var dehors:Dictionary=c.bilan()
		historique.append(dehors)
		_ok(relache>0 and dehors.actifs==dehors.retour and dehors.actifs>0 and dehors.actifs<150,"ancre_en_vol_%d"%tour)
		_ok(f.nombre==0 and f.semis==0 and dehors.sorties>0,"sortie_du_couvert_%d"%tour)
		_ok(c.plan(Vector2(42.,-12.),Vector2(215.,184.)).size()==946,"plan_depuis_loin_%d"%tour)
		if tour==0:
			n_reperes=dehors.actifs
		else:
			_ok(absi(n_reperes-dehors.actifs)<10,"pas_de_cumul_en_vol")
		lectures=c.lectures
		_touche(KEY_F)
		await _images(2)
		_ok(not j.libre and lieu.distance_to(j.position)<.2 and j.accessible(j.position),"retour_au_sol_%d"%tour)
		var duree:=await _attendre_secteurs()
		var arrivee:Dictionary=c.bilan()
		historique.append(arrivee)
		_ok(duree>0 and c.lectures>lectures and arrivee.actifs>dehors.actifs and arrivee.retour==0,"recharge_%d"%tour)
		_ok(c.get_child_count()==c.lots and c.entrees-c.sorties==c.actifs.size(),"liberation_lots_%d"%tour)
		erreurs+=c.erreurs
	_ok(erreurs==0 and passages>=190 and historique.size()==4,"lecture_en_vol")
	_ok(manques==0,"presence_sous_camera")
	var petit:=contexte.duplicate()
	petit.horizon=120
	c.regler(petit)
	var tr:=await _attendre_secteurs()
	var minimum:Dictionary=c.bilan()
	_ok(tr>0 and minimum.actifs<b.actifs and minimum.tampons_octets<b.tampons_octets,"reduire_horizon")
	var grand:=contexte.duplicate()
	grand.horizon=1800
	c.regler(grand)
	tr=await _attendre_secteurs()
	var maximum:Dictionary=c.bilan()
	_ok(tr>0 and maximum.actifs>=b.actifs and maximum.actifs<maximum.disponibles and maximum.actifs>=minimum.actifs+55 and maximum.tampons_octets>minimum.tampons_octets,"etendre_horizon")
	c.regler(contexte)
	tr=await _attendre_secteurs()
	_ok(tr>0 and c.actifs.size()<=maximum.actifs and c.actifs.size()<=b.actifs+6,"rendre_horizon")
	serie.sort()
	ouvriers.sort()
	mesures["flux"]={"points":passages,"manques":manques,"cycles":historique,"petit":minimum,
		"grand":maximum,"retour":c.bilan(),"p95_ms":serie[floori(.95*serie.size())],
		"p99_ms":serie[floori(.99*serie.size())],"p95_secteurs_us":ouvriers[floori(.95*ouvriers.size())]}
	jeu.journal.ecrire("circulation",mesures.flux,true)

func _parcours() -> void:
	var j: CharacterBody3D = jeu.joueur
	var espace := get_viewport().world_3d.direct_space_state
	for i in j.POINTS.size():
		j.repartir(i)
		_ok(j.accessible(j.position),"point_%d"%i)
	# Les sondes suivantes couvrent les deux côtés du village. Le dernier
	# raccourci de visite peut désormais se trouver à plusieurs kilomètres.
	j.repartir(0)
	await _images(2)
	# Depuis la place, les battants doivent être fermés au repos et
	# les marches accessibles. Le parcours du restaurant les ouvre plus bas.
	for b in jeu.village.donnees.batis:
		var plan:Array=b.plan
		var avant:=Vector3(-sin(plan[4]),0.,cos(plan[4]))*float(b.facade)
		var entree:=Vector3(plan[0],b.sol,plan[1])+avant*(float(plan[3])*.5-float(b.get("retrait",.68)))
		var passage:bool=not j.accessible(entree+avant*.31,false)
		for dz in [.819,1.15,1.75,2.4,2.91]:
			var position_pied:=entree+avant*float(dz)
			position_pied.y+=.466 if dz<1.6 else .012
			passage=passage and j.accessible(position_pied,dz>1.6)
		_ok(passage,"acces_"+str(b.id))
	# Vérifier le centre et les deux côtés d'une bande pour deux marcheurs, même en courbe.
	var sondes := 0
	var numero := 0
	for chemin in jeu.village.donnees.chemins:
		var points: Array = chemin.points
		var libre := true
		for k in range(1, points.size()):
			var a := Vector3(points[k-1][0],0.,points[k-1][1])
			var b := Vector3(points[k][0],0.,points[k][1])
			var cote := Vector3.UP.cross((b-a).normalized())*.438
			var pas := maxi(1,ceili(a.distance_to(b)/.227))
			for i in range(pas+1):
				for rang in [-1,0,1]:
					var pied := a.lerp(b,float(i)/pas)+cote*float(rang)
					pied.y=jeu.village.altitude(pied)
					sondes+=1
					if not j.accessible(pied):
						if libre: mesures["obstruction_%d"%numero]=[pied.x,pied.y,pied.z]
						libre=false
		_ok(libre,"chemin_%d"%numero)
		numero+=1
	mesures["sondes_chemins"]=sondes
	var jardin_libre := true
	for i in range(73):
		var p:=Vector3(21.33,0.,1.33+i*.212)
		p.y=jeu.village.altitude(p)
		if not j.accessible(p): jardin_libre=false
	_ok(jardin_libre,"passage_treille")
	var erreur := .0
	for x in range(-225,229,37):
		for z in range(-187,192,42):
			var p := Vector3(x+.274,0.,z+.589)
			var requete := PhysicsRayQueryParameters3D.create(p+Vector3.UP*18,p+Vector3.DOWN*18,1)
			var touche := espace.intersect_ray(requete)
			if touche.is_empty():
				if erreur<999.: mesures["premier_trou_sol"]=j.coordonnees(p)
				erreur = 999.
			else: erreur = maxf(erreur,absf(touche.position.y-jeu.village.altitude(p)))
	# Les quatre raccords avec le relief de l'atlas et les traces du chemin.
	var grille=jeu.village.terroir
	var ecart_joint:=.0
	for i in range(-159,160,2):
		for h in [-160.017,-160.,-159.983,159.983,160.,160.017]:
			for p in [Vector3(i+.378,0.,h),Vector3(h,0.,i-.184)]:
				var scan:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*35,p+Vector3.DOWN*35,1)
				var result:=espace.intersect_ray(scan)
				if result.is_empty() and ecart_joint<999.: mesures["premier_trou_joint"]=j.coordonnees(p)
				ecart_joint=maxf(ecart_joint,999. if result.is_empty() else absf(result.position.y-jeu.village.altitude(p)))
	mesures["ecart_joint_m"]=ecart_joint
	_ok(ecart_joint<=.002,"raccord_terroir")
	var ecart_voie:=.0
	var creux:=.0
	for i in range(500):
		var p:=Vector3(sin(.1341*i)*1.291,0.,51.+.09271*i)
		var scan:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*19,p+Vector3.DOWN*19,1)
		var sol:=espace.intersect_ray(scan)
		var calc:float=jeu.village.altitude(p)
		ecart_voie=maxf(ecart_voie,999. if sol.is_empty() else absf(sol.position.y-calc))
		var lointain:float=jeu.village.Terroir.hauteur(p,jeu.village.niveaux,jeu.village.grille,jeu.village.demi,jeu.village.pas)
		creux=maxf(creux,lointain-calc)
	mesures["ecart_voie_m"]=ecart_voie
	mesures["orniere_m"]=creux
	_ok(ecart_voie<=.002 and creux>.028 and grille.pas<.32,"orniere_physique")
	mesures["ecart_sol_m"] = erreur
	_ok(erreur<=.002,"relief_physique")
	# L'ancien témoin s'arrêtait devant la coque close de la 0.3.5.
	# Mesurer le franchissement dans le repère du restaurant, indépendamment du rendu.
	var resto:Dictionary=jeu.village.logis.fiches.restaurant
	var entree_resto:Transform3D=resto.pose
	var local_resto:=entree_resto.affine_inverse()
	var seuil:float=resto.murs[1]
	var axe_resto:=entree_resto.basis.z
	for course:bool in [false,true]:
		var suffixe:="_course" if course else ""
		j.placer(entree_resto*Vector3(0.,0.,seuil+6.78),atan2(axe_resto.x,axe_resto.z),0.)
		for i in 9: await get_tree().physics_frame
		var chocs_avant:int=j.nbr_collisions
		jeu.commande_test=Vector4(0.,0.,-1.,1. if course else 0.)
		for i in 4*Engine.physics_ticks_per_second:
			await get_tree().physics_frame
			if (local_resto*j.position).z<seuil-1.42: break
		jeu.commande_test=Vector3.ZERO
		for i in 12: await get_tree().physics_frame
		var pied_resto:Vector3=local_resto*j.position
		var ouverture:float=jeu.village.logis.actifs.restaurant.ouverture
		mesures["restaurant"+suffixe]={"pied":j.coordonnees(pied_resto),"ouverture":ouverture,"contacts":j.nbr_collisions-chocs_avant}
		_ok(absf(pied_resto.y-.45)<.055 and pied_resto.z<seuil-1.3 and ouverture>.99 and j.is_on_floor()
				and j.nbr_collisions==chocs_avant and jeu.village.logis.nom(j.position)==resto.pieces[0]
				and jeu.village.semelle(j.position)=="bois","marches_et_porte"+suffixe)
	j.repartir(0)
	j.position = Vector3(-8.,2.14,13.)
	j.cap = 0.
	jeu.commande_test = Vector3.FORWARD
	await _duree_physique(1.6)
	jeu.commande_test = Vector3.ZERO
	_ok(j.position.z>=10.10 and j.position.z<10.35,"blocage_bassin")
	j.position=Vector3(-49.,0.,75.)
	j.position.y=jeu.village.altitude(j.position)+.041
	j.velocity=Vector3.ZERO
	j.tangage=-.91
	j.camera.rotation.x=j.tangage
	jeu.commande_test=Vector3.FORWARD
	await _images(16)
	jeu.commande_test=Vector3.ZERO
	var champ=jeu.village.prairie
	var grains := 0
	for touffe in champ.cultures.get_children():
		if touffe.is_visible_in_tree() and touffe.multimesh==champ.minutieux:
			grains+=1
	_ok(champ.cultures.visible and (grains>0)==(champ.qualite>=2),"grains_a_portee")
	if rendu:
		var position_brins: Vector4=champ.tapis.get_shader_parameter("pas_joueur")
		var sillage: Vector2=champ.tapis.get_shader_parameter("sillage")
		_ok(j.position.z<74.8 and absf(position_brins.z-j.position.z)<.061 and sillage.y<-.01,"brins_en_marche")
		await _photo("champ_en_marche")
	j.tangage=.0
	j.camera.rotation.x=j.tangage
	j.position = Vector3(0.,jeu.village.altitude(Vector3(0,0,299))+.041,299.)
	j.velocity = Vector3.ZERO
	jeu.commande_test = Vector3.BACK
	await _duree_physique(.7)
	jeu.commande_test = Vector3.ZERO
	_ok(j.position.z>300.1 and j.is_on_floor(),"franchissement_300_m")
	_touche(KEY_F)
	j.mobile.global_position = Vector3(-2230.,28.,14.)
	_touche(KEY_G)
	await _images(2)
	_ok(j.libre,"hors_zone_libre")
	j.mobile.global_position = Vector3(-1.,8.,12.)
	_touche(KEY_G)
	await _images(4)
	_ok(not j.libre and absf(j.position.y-2.1)<.05,"pose_valide")
	j.repartir(0)

func _simulation() -> void:
	var j: CharacterBody3D = jeu.joueur
	var xr = jeu.Immersion.new()
	jeu.add_child(xr)
	jeu.attente = true
	xr.creer(j,jeu.profil.donnees,null,true)
	await _images(2)
	xr.physique(1./90.)
	var tete: Vector3 = xr.casque.global_position
	xr.tourner(PI/6.)
	_ok(tete.distance_to(xr.casque.global_position)<.001,"pivot_sous_casque")
	xr.casque.position += Vector3(.121,0.,-.32)
	tete = xr.casque.global_position
	xr.suivre()
	_ok(tete.distance_to(xr.casque.global_position)<.002,"suivi_physique")
	xr.valable = xr.trajectoire(xr.casque.global_position-Vector3.UP*.343,Vector3.FORWARD)
	xr._dessiner()
	var atterrissage: Vector3 = xr.destination
	_ok(xr.transporter() and atterrissage.distance_to(j.position)<.03,"teleportation_sol")
	_ok(not xr.trajectoire(Vector3(-.7,3.54,-4.71),Vector3.FORWARD),"teleportation_mur_refusee")
	_ok(not xr.trajectoire(Vector3(-8.,3.84,11.86),Vector3(0,-.8,-1).normalized()),"teleportation_bassin_refusee")
	xr.menu(true)
	xr._naviguer(Vector2.ZERO)
	xr._naviguer(Vector2(0.,-1.))
	_ok(xr.choix==1,"navigation_menu_3d")
	xr.menu(false)
	xr.origine.queue_free()
	xr.queue_free()
	j.repartir(0)
	jeu.attente = false
	await _images(3)

func _album() -> void:
	jeu.interface.hide()
	var j: CharacterBody3D = jeu.joueur
	for i in [0,1,2,3,4,5,6,7,8]:
		j.repartir(i)
		await _images(4)
		await _photo("lieu_%d"%i)
	j.repartir(0)
	j.basculer()
	j.mobile.global_position = Vector3(8.7,16.3,22.17)
	j.mobile.look_at(Vector3(-3.,4.7,-8))
	await _photo("vol")
	_touche(KEY_F6)
	await _photo("coucher")
	j.basculer()
	_touche(KEY_F6)
	jeu.interface.show()

func _enregistrer(nom: String, contenu: String) -> bool:
	var f:=FileAccess.open(dossier+nom,FileAccess.WRITE)
	if f==null:
		print("Ouverture impossible · ",nom," · ",error_string(FileAccess.get_open_error()))
		return false
	var ok:=f.store_string(contenu)
	f.flush()
	var code:=f.get_error()
	f.close()
	if not ok or code!=OK:
		print("Écriture incomplète · ",nom)
		return false
	return true

func _essai_fenetre() -> void:
	# Dans le pilote sans écran, modifier la vraie Window du jeu. Les signaux
	# et l’échelle de la vue restent observables sans ouvrir de fenêtre PC.
	var fenetre:=get_window()
	var taille_initiale:=fenetre.size
	jeu.profil.qualite(2)
	jeu.profil.donnees.plein_ecran=false
	fenetre.size=Vector2i(1280,720)
	jeu.profil.resolution(fenetre,false)
	await _images(2)
	_ok(is_equal_approx(fenetre.scaling_3d_scale,1.),"fenetre_initiale")
	# Les deux changements doivent donner une seule adaptation, à la dernière taille.
	fenetre.size=Vector2i(2560,1440)
	fenetre.size=Vector2i(3840,2160)
	await _images(2)
	_ok(jeu.redimensionnement>0,"fenetre_signal")
	await _attendre_format()
	_ok(jeu.profil.donnees.echelle==55 and is_equal_approx(fenetre.scaling_3d_scale,.55),"fenetre_4k")
	jeu._menu("options")
	fenetre.size=Vector2i(2560,1440)
	await _attendre_format()
	_ok(jeu.edition.donnees.echelle==80 and jeu.profil.donnees.echelle==80 and is_equal_approx(fenetre.scaling_3d_scale,.8),"fenetre_apercu")
	jeu._modifier("echelle",75)
	fenetre.size=Vector2i(1920,1080)
	await _attendre_format()
	_ok(jeu.edition.donnees.echelle==75 and jeu.profil.donnees.echelle==100 and is_equal_approx(fenetre.scaling_3d_scale,1.),"fenetre_distincte")
	jeu._valider()
	fenetre.size=Vector2i(3840,2160)
	await _attendre_format()
	_ok(not jeu.profil.donnees.auto_echelle and is_equal_approx(fenetre.scaling_3d_scale,.75),"fenetre_manuelle")
	fenetre.size=taille_initiale

func _attendre_format() -> void:
	await _images(2)
	var limite:=Time.get_ticks_msec()+2200
	while jeu.redimensionnement>0 and Time.get_ticks_msec()<limite:
		await get_tree().process_frame
	_ok(jeu.redimensionnement==0,"fenetre_stabilisee")

func _fin(avec_mesure:=false) -> void:
	var erreurs:Dictionary=jeu.anomalies.bilan()
	mesures["compilation"]=erreurs
	if jeu.son!=null: mesures["mixage_en_fin"]=jeu.son.bilan()
	_ok(erreurs.shaders==0 and erreurs.scripts==0,"compilation_sans_erreur")
	# Achever les contrôles avant de dénombrer les échecs du rapport PC.
	var texte:=_rapport_pc() if avec_mesure else ""
	if avec_mesure and not _enregistrer("promenade.txt",texte):
		_ok(false,"ecriture_rapport")
	var rapport := {"total":numero,"echecs":echecs,"mesures":mesures,"rendu":rendu}
	if not _enregistrer("resultat.json",JSON.stringify(rapport,"\t")):
		_ok(false,"ecriture_resultat")
		rapport.total=numero
	elif avec_mesure and "--ouvrir-rapport" in args and "ecriture_rapport" not in echecs:
		OS.shell_open(ProjectSettings.globalize_path(dossier+"promenade.txt"))
	jeu.journal.ecrire("rapport",rapport,true)
	print("BILAN ",numero," contrôles, ",echecs.size()," écarts.")
	jeu._fermer(0 if echecs.is_empty() else 9)

var stereo_fini := false
var stereos := {}

func _stereo() -> void:
	_ok(jeu.xr.get_view_count()==2,"deux_vues")
	_ok(absf(jeu.immersion.origine.world_scale-1.0)<.0001,"un_metre")
	await _images(10)
	jeu.immersion.menu(true)
	await _images(6)
	await RenderingServer.frame_post_draw
	var texture := get_viewport().get_texture().get_rid()
	RenderingServer.call_on_render_thread(_lire_yeux.bind(texture,dossier))
	for i in 120:
		await _images(1)
		if stereo_fini: break
	_ok(stereo_fini and stereos.get("couches")==2,"stereo_recue")
	_ok(stereos.get("differentes",false),"parallaxe")
	_ok(stereos.get("sorties",0)==2,"enregistrement_yeux")
	mesures["rendu_stereo"] = stereos
	jeu.immersion.menu(false)
	await _images(3)

func _lire_yeux(texture: RID, nom: String) -> void:
	var rd := RenderingServer.get_rendering_device()
	var tex := RenderingServer.texture_get_rd_texture(texture,false)
	var r := {"couches":0,"sorties":0}
	if rd and tex.is_valid():
		var fmt := rd.texture_get_format(tex)
		r.couches = fmt.array_layers
		r.largeur = fmt.width
		r.hauteur = fmt.height
		var precedente := PackedByteArray()
		for i in fmt.array_layers:
			var pixels := rd.texture_get_data(tex,i)
			if pixels.size()==fmt.width*fmt.height*4:
				if i>0: r.differentes = pixels!=precedente
				precedente = pixels
				var img := Image.create_from_data(fmt.width,fmt.height,false,Image.FORMAT_RGBA8,pixels)
				img.convert(Image.FORMAT_RGB8)
				if img.save_png(nom+"oeil_%d.png"%i)==OK:
					r.sorties += 1
	_stereo_recu.call_deferred(r)

func _stereo_recu(resultat: Dictionary) -> void:
	stereos = resultat
	stereo_fini = true

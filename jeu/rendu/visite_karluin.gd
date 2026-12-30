extends "res://rendu/visite_rovia.gd"
## Contrôles de l'atelier. Toute pose de comparaison part d'un départ en jeu.
func verifier(c:Node) -> void:
	controle=c
	jeu=c.jeu
	joueur=jeu.joueur
	passages=jeu.passages
	arbre=jeu.get_tree()
	joueur.fait.connect(_fait)
	album="--album" in c.args
	ident="karluin"
	var ids:=[]
	for arg in c.args:
		if arg.begins_with("--vues="):
			for code in arg.get_slice("=",1).split(","): ids.append(code.to_int())
	if ids.is_empty():
		for k in range(passages.Karluin.SEUIL,passages.Karluin.DERNIER+1): ids.append(k)
	var lumiere:float=jeu.profil.donnees.soir
	if "--couchant" in c.args: jeu.profil.donnees.soir=1.
	if "--carte" in c.args:
		controle._touche(KEY_M)
		jeu.interface.bouton_passages.pressed.emit()
		jeu.interface.choisir_passage("Karluin")
		_ok(jeu.interface.reperes.size()==passages.Karluin.DERNIER-600 and jeu.interface.reperes.has(ids[0]),"menu")
		await _onglets_005(ids[0])
		jeu.interface.reperes[ids[0]].pressed.emit()
	else: jeu._repere(ids[0])
	Engine.max_fps=0
	await _attendre(17)
	_ok(passages.ruines!=null and _memoire_001(),"arrivee")
	if passages.ruines:
		if "--porte" in c.args: await _forteresse()
		elif "--trajets" in c.args: await _routes()
		else: await _reperes(ids)
	jeu.profil.donnees.soir=lumiere
	var ancien:Node3D=passages.salle
	controle._touche(KEY_R)
	await _attendre(19)
	_ok(not passages.actif() and not is_instance_valid(ancien) and not passages.ruines and passages.banques.is_empty() and not jeu.village.plateau.en_veille and joueur.collision_mask==7 and joueur.is_on_floor(),"retour_cite")
	joueur.fait.disconnect(_fait)

func _onglets_005(id:int) -> void:
	var ui:Control=jeu.interface
	var onglets:Dictionary=preload("res://interface/carte_karluin.gd").GROUPES
	var retenu:=0
	var valides:=true
	var fin:=0.
	for j in ui.SITES.size():
		var passage:Button=ui.panneau.get_node("Passage%d"%j)
		var texte:float=ui.gras.get_string_size(passage.text,HORIZONTAL_ALIGNMENT_LEFT,-1,passage.get_theme_font_size("font_size")).x
		valides=valides and passage.position.x>=fin and texte<=passage.size.x-12.
		fin=passage.position.x+passage.size.x
	for k in onglets.size():
		if onglets.size()>8 and k%8==0: ui.panneau.get_node("Region%d"%floori(k/8.)).pressed.emit()
		var b:Button=ui.panneau.get_node_or_null("Onglet%d"%k)
		if not b or not b.is_visible_in_tree():
			_ok(false,"onglet_%d"%k)
			return
		b.pressed.emit()
		var groupe:Array=onglets.values()[k]
		if id-601 in groupe: retenu=k
		for i:int in ui.reperes:
			var cible:Button=ui.reperes[i]
			valides=valides and cible.visible==((i-601) in groupe)
			if cible.visible:
				var largeur:float=ui.gras.get_string_size(cible.text,HORIZONTAL_ALIGNMENT_LEFT,-1,cible.get_theme_font_size("font_size")).x
				if largeur>cible.size.x-11.:
					print("Libellé à resserrer ",cible.text," · ",largeur," px")
					valides=false
	if onglets.size()>8: ui.panneau.get_node("Region%d"%floori(retenu/8.)).pressed.emit()
	ui.panneau.get_node("Onglet%d"%retenu).pressed.emit()
	ui.reperes[id].mouse_entered.emit()
	_ok(valides and ui.reperes[id].is_visible_in_tree(),"onglets_et_titres")
	if album: await controle._photo("plan_005")
	ui.vue_urbus.pressed.emit()
	_ok(ui.carte.pas<5. and ui.carte.accent==id-601,"echelle_locale")
	if album: await controle._photo("plan_local_005")
	ui.vue_urbus.pressed.emit()
	_ok(ui.carte.pas>5.,"echelle_plateau")

func _forteresse() -> void:
	ident="porte_005"
	for direct in [true,false]:
		if not passages.ruines: return
		var avant:Node3D=passages.salle
		_regard(-passages.Karluin.NORD_EST,.042)
		_ok(passages.trouver()==passages.DESCENTE,"face_004")
		if direct: controle._touche(KEY_E)
		else: controle._pad(JOY_BUTTON_B)
		await _attendre_seuil()
		_ok(passages.tour_004() and passages.niveau==20 and not passages.ruines and not is_instance_valid(avant) and _memoire_001(),"retour")
		if not passages.tour_004(): return
		avant=passages.salle
		_ok(passages.trouver()==passages.FORTERESSE,"sommet")
		if direct: controle._pad(JOY_BUTTON_B)
		else: controle._touche(KEY_E)
		await _attendre_seuil()
		_ok(passages.ruines!=null and not is_instance_valid(avant) and _memoire_001() and passages.plateau()==5 and not passages.banques.has("granit20"),"pavillon")
		_ok(joueur.is_on_floor() and passages._indication(passages.trouver()).is_empty(),"regard")
	controle.mesures["forteresse"]=2

func _reperes(ids:Array) -> void:
	var precedent:Node3D=passages.salle
	for id:int in ids:
		ident="ruines_%d"%id
		var attendu:Vector3=passages.Karluin.position(passages.plan,id)
		jeu._repere(id)
		Engine.max_fps=0
		if album: jeu.interface.hud.hide()
		await _attendre(32)
		var actuel:Vector3=joueur.position
		_ok(joueur.is_on_floor() and attendu.distance_to(actuel)<.108 and joueur.accessible(actuel+Vector3.UP*.069),"appui")
		var r:RefCounted=passages.ruines
		_ok(passages.salle==precedent and passages.plateau()==5 and r.nb_appuis>0 and _memoire_001(),"charge")
		_ligne_de_vue()
		print(ident," ",actuel," attendu ",attendu," secteurs ",r.actifs.size()," appuis ",r.nb_appuis," lots ",r.volumes.size()," instances ",r.quartiers.visibles)
		if "--carte" in controle.args:
			controle._touche(KEY_M)
			var ui:Control=jeu.interface
			_ok(ui.carte.plan==passages.plan and ui.carte.accent==id-601 and ui.reperes.has(id) and ui.reperes[id].visible,"plan")
			controle._touche(KEY_M)
			if album: ui.hud.show()
			controle._touche(KEY_TAB)
			for echelle in 3:
				# La carte suit le rendu, même si plusieurs pas ont lieu dans l’image.
				await arbre.process_frame
				await arbre.process_frame
				_ok(ui.mini.is_visible_in_tree() and ui.mini.site=="Karluin" and ui.mini.galerie.plan==passages.plan and ui.mini.niveau==echelle and ui.mini.ici.distance_to(Vector2(actuel.x,actuel.z))<.1,"mini_%d"%echelle)
				if album and (echelle==0 or id==ids[0]): await controle._photo("mini_%d_%d"%[id,echelle])
				controle._touche(KEY_V)
			controle._touche(KEY_TAB)
			_ok(not ui.mini.is_visible_in_tree(),"mini_fermee")
			if id==ids[-1]:
				await _verifier_halte()
				_ok(passages.ruines!=null and passages.halte.lire().get("lieu","")=="005.karluin","halte")
		if album:
			jeu.interface.hud.hide()
			await controle._images(8)
			await controle._photo(ident)
			if "--revers" in controle.args:
				var direction:Vector3=-joueur.camera.global_basis.z
				var assiette:float=joueur.tangage
				for sens in [-1,1,2]:
					_regard(direction.rotated(Vector3.UP,sens*PI*.5),clampf(assiette-.08,-.161,.094))
					await controle._images(6)
					await controle._photo({-1:"droite_",1:"gauche_",2:"retour_"}[sens]+str(id))
				_regard(direction,assiette)
	controle.mesures["etapes_005"]=ids.size()
	if album: jeu.interface.hud.show()

func _routes() -> void:
	joueur.fait.connect(_obstacle)
	var chemins:Array=passages.plan.voies
	var liste:=range(chemins.size())
	for arg in controle.args:
		if arg.begins_with("--voies="):
			liste.clear()
			for code in arg.get_slice("=",1).split(","): liste.append(code.to_int())
	for i:int in liste:
		var trajet:Array=chemins[i].duplicate()
		ident="ruines_voie_%02d"%i
		if i==0: jeu._repere(601)
		else:
			var depart:Array=trajet[0]
			var q:=Vector3(depart[0],passages.plan.get("sondes",{}).get(str(i),89.),depart[1])
			joueur.placer(q,0.,.0,true)
			passages.ruines.suivre(q,q,true)
			await _attendre(3)
			var sol:Vector3=passages.appui(q)
			print(ident," · origine ",q," sol ",sol)
			_ok(sol.is_finite(),"depart")
			if not sol.is_finite(): continue
			joueur.placer(sol,0.,.0,true)
		await _attendre(11)
		for sens in 2:
			ident="ruines_voie_%02d_%d"%[i,sens]
			var initial:float=joueur.distance
			var chocs:int=joueur.nbr_collisions
			perdus=0
			rattrapages=0
			max_pas=0.
			var fait:=true
			var indice:=0
			for j in range(1,trajet.size()):
				indice=j if sens==0 else trajet.size()-j-1
				var t:Array=trajet[indice]
				if not await _suivre(Vector3(t[0],0.,t[1])):
					fait=false
					break
			var m:={"distance":joueur.distance-initial,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages,"dernier":indice}
			controle.mesures[ident]=m
			print(ident," ",m)
			_ok(fait and m.chocs==0 and rattrapages==0 and max_pas<.111 and perdus<10,"parcours")
			if not fait: break
	joueur.fait.disconnect(_obstacle)

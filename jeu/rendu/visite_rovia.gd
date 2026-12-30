extends "res://rendu/visite_ascension.gd"
## Les contrôles et les prises de vue utilisent les mêmes points que la carte.
func verifier(c:Node) -> void:
	controle=c
	jeu=c.jeu
	joueur=jeu.joueur
	passages=jeu.passages
	arbre=jeu.get_tree()
	joueur.fait.connect(_fait)
	album="--album" in c.args
	ident="rovia"
	var ids:=[]
	for arg in c.args:
		if arg.begins_with("--vues="):
			for code in arg.get_slice("=",1).split(","): ids.append(code.to_int())
	if ids.is_empty():
		for k in range(passages.Rovia.SEUIL,passages.Rovia.DERNIER+1): ids.append(k)
	var lumiere:float=jeu.profil.donnees.soir
	if "--couchant" in c.args: jeu.profil.donnees.soir=1.
	if "--carte" in c.args:
		controle._touche(KEY_M)
		jeu.interface.bouton_passages.pressed.emit()
		jeu.interface.choisir_passage("Rovia")
		_ok(jeu.interface.reperes.size()==passages.Rovia.DERNIER-500 and jeu.interface.reperes.has(ids[0]),"menu")
		if album: await controle._photo("plan_canaux")
		jeu.interface.reperes[ids[0]].pressed.emit()
	else: jeu._repere(ids[0])
	Engine.max_fps=0
	await _attendre(17)
	_ok(passages.canaux!=null and _memoire_001(),"arrivee")
	if passages.canaux:
		if "--porte" in c.args:
			passages.liberer()
			passages.entrer(passages.Zumfut.PARVIS,20,true)
			await _attendre(16)
			await _franchir_barque()
		elif "--trajets" in c.args: await _voies()
		else: await _poses(ids)
	jeu.profil.donnees.soir=lumiere
	var ancien:Node3D=passages.salle
	controle._touche(KEY_R)
	await _attendre(15)
	_ok(not passages.actif() and not is_instance_valid(ancien) and not passages.canaux and passages.banques.is_empty() and not jeu.village.plateau.en_veille and joueur.collision_mask==7 and joueur.is_on_floor(),"retour_cite")
	joueur.fait.disconnect(_fait)
	if FileAccess.file_exists(passages.halte.chemin):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(passages.halte.chemin))

func _poses(ids:Array) -> void:
	var precedent:Node3D=passages.salle
	for id:int in ids:
		ident="canaux_%d"%id
		var attendu:Vector3=passages.Rovia.position(passages.plan,id)
		jeu._repere(id)
		Engine.max_fps=0
		if album: jeu.interface.hud.hide()
		await _attendre(32)
		var actuel:Vector3=joueur.position
		_ok(joueur.is_on_floor() and attendu.distance_to(actuel)<.108 and joueur.accessible(actuel+Vector3.UP*.069),"appui")
		_ok(passages.salle==precedent and passages.plateau()==4 and passages.canaux.nb_appuis>0 and _memoire_001(),"charge")
		_ok(passages.canaux.pris==(attendu.y<1.09),"embarcation")
		print(ident," ",actuel," attendu ",attendu," secteurs ",passages.canaux.actifs.size()," appuis ",passages.canaux.nb_appuis," lots ",passages.canaux.volumes.size())
		if "--carte" in controle.args:
			controle._touche(KEY_M)
			var ui:Control=jeu.interface
			_ok(ui.carte.plan==passages.plan and ui.carte.accent==id-501 and ui.reperes.has(id) and ui.reperes[id].visible,"plan")
			_ok(ui.carte.pas<5. and ui.carte.centre.distance_to(Vector2(actuel.x,actuel.z))<.32,"zoom")
			if album: await controle._photo("plan_%d"%id)
			ui.vue_urbus.pressed.emit()
			_ok(ui.carte.pas>5.,"plateau")
			controle._touche(KEY_M)
			controle._touche(KEY_TAB)
			await _attendre(5)
			_ok(ui.mini.galerie.plan==passages.plan,"mini")
			if album: await controle._photo("mini_%d"%id)
			controle._touche(KEY_TAB)
			if id==ids[-1]:
				await _verifier_halte()
				_ok(passages.canaux!=null and passages.halte.lire().lieu=="004.rovia","halte")
		if album:
			jeu.interface.hud.hide()
			await controle._images(6)
			await controle._photo(ident)
			if id==501:
				_regard(Vector3.FORWARD,.127)
				await controle._photo("battants")
			if id==502:
				await _survoler("tour_ile",Vector3(-1061.7,6.1,-4138.),Vector3(-1083.,4.11,-4141.))
				await _survoler("chutes",Vector3(-1085.38,3.47,-4129.1),Vector3(-1114.,11.1,-4138.))
				if joueur.libre: controle._touche(KEY_F)
	if album: jeu.interface.hud.show()

func _survoler(nom:String,q:Vector3,cible:Vector3) -> void:
	if not joueur.libre: controle._touche(KEY_F)
	await _attendre(4)
	joueur.mobile.global_position=q
	joueur.mobile.look_at(cible)
	jeu.interface.hud.hide()
	await controle._images(9)
	await controle._photo(nom)

func _voies() -> void:
	var chemins:Array=passages.plan.voies+passages.plan.detours.values()
	var liste:=range(chemins.size())
	for arg in controle.args:
		if arg.begins_with("--voies="):
			liste.clear()
			for code in arg.get_slice("=",1).split(","): liste.append(code.to_int())
	for i:int in liste:
		var trajet:Array=chemins[i].duplicate()
		ident="rive_%02d"%i
		if i==0:
			jeu._repere(501)
		else:
			var depart:Array=trajet[0]
			var hauteur:=12.413 if i==26 else 3.34 if i==14 else 2.21
			var q:=Vector3(depart[0],hauteur,depart[1])
			passages.canaux.suivre(q,q,true)
			await _attendre(3)
			var sol:Vector3=passages.appui(q)
			_ok(sol.is_finite(),"depart")
			if not sol.is_finite(): continue
			joueur.placer(sol,0.,.0,true)
		await _attendre(11)
		for sens in 2:
			ident="rive_%02d_%d"%[i,sens]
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

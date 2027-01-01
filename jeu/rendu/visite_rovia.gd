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
		_essayer_onglets(ids[0])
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
		elif "--granit" in c.args: await _granit()
		elif "--trajets" in c.args: await _voies()
		elif "--echantillons" in c.args:
			if album and "--reperes" in c.args: await _poses(ids)
			await _echantillons()
		else:
			await _poses(ids)
			if ids.size()==passages.plan.stations.size() and "--carte" in controle.args:
				var toutes:=true
				for i in passages.plan.stations.size():
					for test in ["appui","regard","plan","plateau","mini","zoom","charge","embarcation","couche"]:
						if controle.mesures.get("canaux_%d_%s"%[501+i,test])!=true: toutes=false
				ident="rovia"
				_ok(toutes,"destinations")
	jeu.profil.donnees.soir=lumiere
	var ancien:Node3D=passages.salle
	controle._touche(KEY_R)
	await _attendre(15)
	_ok(not passages.actif() and not is_instance_valid(ancien) and not passages.canaux and passages.banques.is_empty() and not jeu.village.plateau.en_veille and joueur.collision_mask==7 and joueur.is_on_floor(),"retour_cite")
	joueur.fait.disconnect(_fait)
	if FileAccess.file_exists(passages.halte.chemin):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(passages.halte.chemin))

func _essayer_onglets(id:int) -> void:
	var ui:Control=jeu.interface
	var onglets:Dictionary=preload("res://interface/carte_rovia.gd").GROUPES
	var valides:=true
	var retenu:=0
	var zone:=0
	for k in onglets.size():
		if k%8==0:
			zone=floori(k/8.)
			var page:Button=ui.panneau.get_node_or_null("Region%d"%zone)
			if not page or not page.is_visible_in_tree():
				_ok(false,"region_%d"%zone)
				return
			page.pressed.emit()
		var b:Button=ui.panneau.get_node_or_null("Onglet%d"%k)
		if not b or not b.is_visible_in_tree():
			_ok(false,"onglet_%d"%k)
			return
		b.pressed.emit()
		var groupe:Array=onglets.values()[k]
		if id-501 in groupe: retenu=k
		for i:int in ui.reperes:
			var cible:Button=ui.reperes[i]
			valides=valides and cible.visible==((i-501) in groupe)
			if cible.visible:
				var largeur:float=ui.gras.get_string_size(cible.text,HORIZONTAL_ALIGNMENT_LEFT,-1,cible.get_theme_font_size("font_size")).x
				if largeur>cible.size.x-11.:
					print("Libellé à resserrer ",cible.text," · ",largeur," px")
					valides=false
	ui.panneau.get_node("Region%d"%floori(retenu/8.)).pressed.emit()
	ui.panneau.get_node("Onglet%d"%retenu).pressed.emit()
	_ok(valides and ui.reperes[id].is_visible_in_tree(),"onglets_et_titres")

const DESSUS={
	512:8.931,    # rampant de la cale
	538:12.232,   # croupe du logis
	545:9.881,    # corniche des Aulnes
	559:37.063,   # chemin de ronde
	572:25.971,   # salon de porcelaine
	590:46.816,   # égout du cadran
	591:9.033,    # panne de la graineterie
	519:6.827     # long pan du restaurant d’Usco
}

func _depuis_le_ciel(id:int,actuel:Vector3) -> void:
	# La touche G vise la première surface accessible. Au-dessus du toit,
	# contrôler la pose sur la couverture puis reprendre la vue du rez-de-chaussée.
	var dessus:float=DESSUS[id]
	var cible:=Vector3(actuel.x,dessus,actuel.z)
	controle._touche(KEY_F)
	await _attendre(5)
	var haut:=maxf(dessus+3.62,actuel.y+13.465)
	joueur.mobile.global_position=Vector3(actuel.x,haut,actuel.z)
	await _attendre(5)
	var avant:Vector3=passages.appui(joueur.mobile.global_position)
	var vise:bool=avant.is_finite() and absf(avant.y-.061-dessus)<.055
	controle._touche(KEY_G)
	await _attendre(15)
	var juste:bool=vise and not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(cible)<.142
	if not juste: print(ident," · couverture à ",cible," contact ",avant," pieds ",joueur.position)
	_ok(juste,"dessus")
	if album and juste:
		jeu.interface.hud.hide()
		_regard(Vector3(-.717,.0,.864),-.294)
		if id in [512,538]: _regard(Vector3(.181,.0,-1.),-.309)
		if id==545: _regard(Vector3(-.84,.0,-.294),-.333)
		if id==559: _regard(Vector3(.622,.0,-.718),-.15)
		if id==572: _regard(Vector3(-.812,.0,.538),-.273)
		if id==590: _regard(Vector3(.402,.0,-1.),-.421)
		if id==591: _regard(Vector3(.053,.0,-1.),-.279)
		if id==519: _regard(Vector3(-.442,.0,-1.),-.134)
		await controle._images(8)
		await controle._photo("dessus_%d"%id)
	if joueur.libre: controle._touche(KEY_F)
	jeu._repere(id)
	Engine.max_fps=0
	await _attendre(32)
	_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(actuel)<.108,"sous_abri")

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
		var abri:bool=passages.plan.stations[id-501][4] in ["puits","geode","marees","crocs","carriere","alidade"]
		_ok(abri==(id in passages.plan.sous_roche),"couche")
		var canaux:RefCounted=passages.canaux
		var charge:bool=canaux.actifs.is_empty() and canaux.quartiers.contacts.is_empty() and not canaux.volumes.is_empty() if abri else canaux.nb_appuis>0
		_ok(passages.salle==precedent and passages.plateau()==4 and canaux.galerie.dedans==abri and charge and _memoire_001(),"charge")
		_ok(passages.canaux.pris==(attendu.y<1.09),"embarcation")
		_ligne_de_vue()
		if id==580 and album:
			await _controler_optique(canaux)
		if album and not canaux.volumes.has("vis_fanal"):
			_ok(canaux.lentilles.is_empty(),"repli_optique")
		if id in [573,574]:
			_ok(canaux.abrite(actuel) and canaux.sol(actuel)=="pierre","chateau")
		if id in [533,577,578,579]:
			_ok(canaux.abrite(actuel)==(id in [533,579]) and canaux.sol(actuel)=="bois","platelage")
		if id in [512,538]:
			_ok(canaux.abrite(actuel) and canaux.sol(actuel)=="pierre","quai_couvert")
		if id==589:
			_ok(not canaux.abrite(actuel) and canaux.sol(actuel)=="bois","pont_calfats")
			var etau:=Vector3(973.,3.,-2734.36)
			_ok(canaux.abrite(etau) and canaux.sol(etau)=="pierre" and not canaux.abrite(etau+Vector3.UP*9.),"hangar")
		if id==590:
			_ok(canaux.abrite(actuel) and canaux.sol(actuel)=="pierre","belvedere")
			if album:
				var tourne:bool=canaux.roues.has("tour_des_heures")
				if tourne:
					var bras:MeshInstance3D=canaux.roues["tour_des_heures"][0]
					var premier:Vector3=bras.basis.x
					await controle._images(7)
					tourne=premier.distance_to(bras.basis.x)>.00001
				_ok(tourne,"mouvement")
		if id in [591,592]:
			_ok(canaux.abrite(actuel)==(id==591) and canaux.sol(actuel)=="bois","grumes")
		if id in [585,586,587]:
			_ok(canaux.abrite(actuel) and canaux.sol(actuel)=="bois","plancher_village")
		if id in [561,563,564,565]:
			_ok(canaux.abrite(actuel)==(id!=561) and canaux.sol(actuel)=="pierre","seuil_village")
		if album:
			var herbes:RefCounted=canaux.herbiers
			if abri: _ok(herbes.cache.is_empty() and herbes.racines==0,"repli_herbes")
			print(ident," · ",herbes.racines," groupes proches, ",herbes.cache.size()," mailles au sol")
		print(ident," ",actuel," attendu ",attendu," secteurs ",passages.canaux.actifs.size()," appuis ",passages.canaux.nb_appuis," lots ",passages.canaux.volumes.size())
		if "--carte" in controle.args:
			controle._touche(KEY_M)
			var ui:Control=jeu.interface
			_ok(ui.carte.plan==passages.plan and ui.carte.accent==id-501 and ui.reperes.has(id) and ui.reperes[id].visible,"plan")
			_ok(ui.carte.pas<5. and ui.carte.centre.distance_to(Vector2(actuel.x,actuel.z))<.32,"zoom")
			if id in [533,573,574,579,580,585,586,587,590,591]:
				var coupe:Dictionary=preload("res://interface/plan_logis.gd").choisir(ui.carte)
				_ok(absf(coupe.get("hauteur",-1.)-actuel.y)<.12 and ui.carte.pas*ui.carte.size.y<=55.,"coupe_plan")
			if album: await controle._photo("plan_%d"%id)
			ui.vue_urbus.pressed.emit()
			_ok(ui.carte.pas>5.,"plateau")
			controle._touche(KEY_M)
			if album: ui.hud.show()
			controle._touche(KEY_TAB)
			# La miniature se recentre dans _process, indépendamment du
			# nombre de pas physiques absorbés pendant la première image.
			await arbre.process_frame
			await arbre.process_frame
			_ok(ui.mini.is_visible_in_tree() and ui.mini.galerie.plan==passages.plan,"mini")
			if id in [533,573,574,579,580,585,586,587,590,591]:
				var mini:Control=ui.mini.galerie
				var niveau:Dictionary=preload("res://interface/plan_logis.gd").choisir(mini)
				_ok(absf(niveau.get("hauteur",-1.)-actuel.y)<.12,"coupe_mini")
			if album: await controle._photo("mini_%d"%id)
			controle._touche(KEY_TAB)
			if "--vol" in controle.args:
				if id==584:
					# Le regard porte à travers les racines depuis une trouée.
					# Entre deux fourches le vol peut également traverser le
					# volume. Aucun disque intérieur ne doit servir de palier.
					var tronc:=Vector3(2230.611,47.,-1784.)
					var au_dessous:Vector3=passages.appui(tronc+Vector3.UP*3.312)
					_ok(au_dessous.distance_to(tronc)<.151 and joueur.accessible(au_dessous),"sous_la_fourche")
					# Le rayon seul peut toucher le dessous de l'écorce.
					# Vérifier la commande réelle, y compris sa capsule.
					controle._touche(KEY_F)
					await _attendre(5)
					joueur.mobile.global_position=tronc+Vector3.UP*13.465
					await _attendre(5)
					controle._touche(KEY_G)
					await _attendre(15)
					_ok(joueur.libre and joueur.position.distance_to(actuel)<.151,"tronc_sans_palier")
					if joueur.libre: controle._touche(KEY_F)
					await _attendre(5)
				controle._touche(KEY_F)
				await _attendre(5)
				var haut:=1.317 if canaux._logis(actuel) else (3.312 if abri else 13.465)
				if id in DESSUS or id==558:
					# Monter réellement depuis les yeux, sans injecter la caméra dans
					# un comble fermé ou dans la dalle du donjon au repère 558.
					var oeil:Vector3=joueur.mobile.global_position
					var cible:=actuel+Vector3.UP*haut
					var plafond:Vector3=passages.deplacement(oeil,cible-oeil)
					_ok(plafond.y>actuel.y+2. and plafond.y<cible.y-.1,"plafond")
					joueur.mobile.global_position=plafond
				else: joueur.mobile.global_position=actuel+Vector3.UP*haut
				await _attendre(5)
				_ok(joueur.libre and canaux.galerie.au_sol==abri and canaux.galerie.dedans==abri,"envol")
				controle._touche(KEY_G)
				await _attendre(15)
				var pose:bool=not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(actuel)<.151
				if not pose: print(ident," · retour du vol ",joueur.position," visé ",actuel," libre ",joueur.libre)
				_ok(pose and canaux.galerie.au_sol==abri and canaux.pris==(actuel.y<1.09),"vol_pose")
				if joueur.libre: controle._touche(KEY_F)
				if id in DESSUS: await _depuis_le_ciel(id,actuel)
			if id==ids[-1]:
				await _verifier_halte()
				_ok(passages.canaux!=null and passages.halte.lire().get("lieu","")=="004.rovia" and passages.canaux.galerie.au_sol==abri,"halte")
		if album:
			jeu.interface.hud.hide()
			await controle._images(6)
			await controle._photo(ident)
			if "--revers" in controle.args:
				# Même point d'appui, même optique, même hauteur que le joueur.
				var direction:Vector3=-joueur.camera.global_basis.z
				var assiette:float=joueur.tangage
				for sens in [-1,1,2]:
					_regard(direction.rotated(Vector3.UP,sens*PI*.5),clampf(assiette-.08,-.161,.094))
					await controle._images(6)
					await controle._photo({-1:"droite_",1:"gauche_",2:"retour_"}[sens]+str(id))
				_regard(direction,assiette)
			if id==501:
				_regard(Vector3.FORWARD,.127)
				await controle._photo("battants")
			if id==577 and "--carrelets" in controle.args:
				await _lever_filets()
			if id==574 and "--balcon" in controle.args:
				var avant:Vector3=joueur.camera.global_position
				var axe:Vector3=-joueur.camera.global_basis.z
				var exterieur:=Vector3(2679.644,avant.y,avant.z)
				await _survoler("vitre_exterieure",exterieur,exterieur+axe*100.)
				_ok(absf(joueur.mobile.global_position.y-avant.y)<.005 and -joueur.mobile.global_basis.z.dot(axe)>.99999,"cap_baie")
				if joueur.libre: controle._touche(KEY_F)
			if id==502:
				await _survoler("tour_ile",Vector3(-1061.7,6.1,-4138.),Vector3(-1083.,4.11,-4141.))
				await _survoler("chutes",Vector3(-1085.38,3.47,-4129.1),Vector3(-1114.,11.1,-4138.))
				if joueur.libre: controle._touche(KEY_F)
	if album: jeu.interface.hud.show()

func _controler_optique(canaux:RefCounted) -> void:
	var l:Array=canaux.lentilles
	_ok(l.size()==2,"verre_et_cage")
	if l.size()!=2: return
	var centre:Vector3=canaux.foyer
	var vue:Vector3=l[0].basis.x
	await controle._images(8)
	var ecart:float=(l[0].transform*centre).distance_to(centre)
	_ok(ecart<.002 and l[0].transform.is_equal_approx(l[1].transform),"axe_du_feu")
	_ok(vue.distance_to(l[0].basis.x)>.0001,"rotation_du_feu")
	if "--optique" in controle.args:
		await controle._photo("apres_rotation")

func _lever_filets() -> void:
	var filets:Dictionary=passages.canaux.carrelets
	_ok(filets.size()==3,"postes")
	for k in range(3):
		for cle:String in filets:
			var filet=filets[cle]
			filet.butee=.5*k
			filet.lever(0.)
			var cable:MeshInstance3D=filet.corde
			var bas:Vector3=cable.transform*cable.get_aabb().position
			var haut:Vector3=cable.transform*cable.get_aabb().end
			var centre:Vector3=filet.tambour.transform*filet.pivot
			var debattement:float=filet.nappe.position.y
			_ok(absf(haut.y-filet.poulie)<.002 and absf(bas.y-filet.poulie+filet.longueur-debattement)<.002,"poulie_%s_%d"%[cle,k])
			_ok(centre.distance_to(filet.pivot)<.004 and absf(debattement-1.473*k)<.002,"arbre_%s_%d"%[cle,k])
		await controle._images(6)
		await controle._photo("carrelet_%d"%k)
	for filet in filets.values(): filet.butee=-1.

func _ligne_de_vue() -> void:
	# La capsule peut tenir sous un muret ou un toit. Examiner aussi un
	# faisceau depuis les deux yeux, une fois la physique stabilisée.
	var oeil:Vector3=joueur.camera.global_position
	var espace:=joueur.get_world_3d().direct_space_state
	var base:Basis=joueur.camera.global_basis
	var libres:=0
	var premier:=INF
	for i in [0,-1,1]:
		for j in [0,-1,1]:
			var v:Vector3=(base.x*i*.142+base.y*j*.105-base.z).normalized()
			var req:=PhysicsRayQueryParameters3D.create(oeil,oeil+v*2.15,passages.COUCHE,[joueur.get_rid()])
			var ecran:=espace.intersect_ray(req)
			if ecran.is_empty(): libres+=1
			elif i==0 and j==0: premier=oeil.distance_to(ecran.position)
	if libres<6 or premier<1.46: print(ident," · premier plan à ",premier," m, ",libres," rayons libres")
	_ok(libres>=6 and premier>=1.46,"regard")

func _survoler(nom:String,q:Vector3,cible:Vector3) -> void:
	if not joueur.libre: controle._touche(KEY_F)
	await _attendre(4)
	joueur.mobile.global_position=q
	joueur.mobile.look_at(cible)
	jeu.interface.hud.hide()
	await controle._images(9)
	await controle._photo(nom)

func _obstacle(action:String,etape:Dictionary) -> void:
	if action=="obstacle": print(ident," · obstacle ",etape)

func _angle_en_marche(prises:Array,chemin:int,indice:int,sens:int) -> void:
	# La capsule est celle du trajet. Seul le regard change. Cette sonde
	# peut donc photographier une fenêtre sous le plancher d'un autre étage.
	for j in prises.size():
		var p:PackedStringArray=prises[j]
		if p[0].to_int()!=chemin or p[1].to_int()!=indice or p[4].to_int()!=sens: continue
		var poste:="pas_%02d_%02d_%d_%02d"%[chemin,indice,sens,j]
		var direction:=Vector3.FORWARD.rotated(Vector3.UP,-deg_to_rad(p[2].to_float()))
		_regard(direction,deg_to_rad(p[3].to_float()))
		await controle._images(8)
		print(poste," · ",joueur.position)
		_ok(joueur.is_on_floor() and not joueur.libre,"sol_"+poste)
		await controle._photo(poste)
		prises[j][0]="-1"

func _voies() -> void:
	joueur.fait.connect(_obstacle)
	var chemins:Array=passages.plan.voies+passages.plan.detours.values()
	var prises:Array=[]
	var total:=0
	var liste:=range(chemins.size())
	for arg in controle.args:
		if arg.begins_with("--voies="):
			liste.clear()
			for code in arg.get_slice("=",1).split(","):
				if not code.is_valid_int() or code.to_int()<0 or code.to_int()>=chemins.size():
					_ok(false,"voie_inconnue")
					return
				liste.append(code.to_int())
		if arg.begins_with("--angle="):
			var values:PackedStringArray=arg.get_slice("=",1).split(",")
			if values.size()==4: values.append("0")
			if not album or values.size()!=5 or not values[0].is_valid_int() or not values[1].is_valid_int() or not values[2].is_valid_float() or not values[3].is_valid_float() or values[4] not in ["0","1"]:
				_ok(false,"arguments_de_prise")
				return
			prises.append(values)
			total+=1
	if total: jeu.interface.hud.hide()
	for i:int in liste:
		var trajet:Array=chemins[i].duplicate()
		var hauteurs:Dictionary=passages.plan.get("cotes_marche",{}).get(str(i),{})
		ident="rive_%02d"%i
		if i==11 and "--pertuis" in controle.args:
			# Traverser les deux bouches avant de revenir par le lac.
			# Le contrôle complet se poursuit, lui, jusqu'au seuil du fort.
			trajet.resize(264)
		if i==0:
			jeu._repere(501)
		else:
			var depart:Array=trajet[0]
			var nom:String=str(i) if i<passages.plan.voies.size() else passages.plan.detours.keys()[i-passages.plan.voies.size()]
			var hauteur:float=passages.plan.sondes.get(nom,2.21)
			var q:=Vector3(depart[0],hauteur,depart[1])
			# Faire suivre le personnage avant la sonde, sinon le rendu
			# recharge sa région de départ entre les deux pas physiques.
			# La caméra libre conserve ensuite son propre rayon de détection.
			joueur.placer(q,0.,.0,true)
			passages.canaux.galerie.placer(nom in passages.plan.detours_couverts)
			passages.canaux.suivre(q,q,true)
			await _attendre(3)
			var sol:Vector3=passages.appui(q)
			print(ident," · origine ",q," sol ",sol)
			_ok(sol.is_finite(),"depart")
			if not sol.is_finite(): continue
			joueur.placer(sol,0.,.0,true)
		await _attendre(11)
		var lire_paliers:bool=i==81 and "--carte" in controle.args
		if lire_paliers:
			controle._touche(KEY_TAB)
			await arbre.process_frame
			await arbre.process_frame
		for sens in 2:
			ident="rive_%02d_%d"%[i,sens]
			var initial:float=joueur.distance
			var chocs:int=joueur.nbr_collisions
			perdus=0
			rattrapages=0
			max_pas=0.
			var fait:=true
			var indice:=0
			if total: await _angle_en_marche(prises,i,0 if sens==0 else trajet.size()-1,sens)
			for j in range(1,trajet.size()):
				indice=j if sens==0 else trajet.size()-j-1
				var t:Array=trajet[indice]
				if not await _suivre(Vector3(t[0],0.,t[1])):
					fait=false
					break
				if hauteurs.has(str(indice)):
					var objectif:float=hauteurs[str(indice)]
					var valide:=absf(joueur.position.y-objectif)<.084
					if not valide: print(ident," · sol ",indice," à ",joueur.position.y," m au lieu de ",objectif," m")
					_ok(valide,"cote_%02d"%indice)
					if lire_paliers and indice>=3:
						# La miniature se recentre dans _process après les pas physiques.
						await arbre.process_frame
						await arbre.process_frame
						var mini:Control=jeu.interface.mini.galerie
						var coupe:Dictionary=preload("res://interface/plan_logis.gd").choisir(mini)
						var ici:=Vector2(joueur.position.x,joueur.position.z)
						var suit:bool=mini.is_visible_in_tree() and mini.ici.distance_to(ici)<.18
						_ok(suit and absf(coupe.get("hauteur",-1.)-objectif)<.012 and not coupe.get("escaliers",[]).is_empty(),"palier_%02d"%indice)
				if total: await _angle_en_marche(prises,i,indice,sens)
				if i==11 and indice in [8,36,117,185,217,240]:
					_ok(passages.canaux.galerie.au_sol==(indice>8 and indice<240),"bief_%d"%indice)
			var m:={"distance":joueur.distance-initial,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages,"dernier":indice}
			controle.mesures[ident]=m
			print(ident," ",m)
			if i in [19,20,78,79,80,81,82,83,84]: _ok(perdus==0,"appui_continu")
			_ok(fait and m.chocs==0 and rattrapages==0 and max_pas<.111 and perdus<10,"parcours")
			if not fait: break
		if lire_paliers: controle._touche(KEY_TAB)
	joueur.fait.disconnect(_obstacle)
	if total:
		jeu.interface.hud.show()
		_ok(prises.all(func(p): return p[0]=="-1"),"angles_complets")
	if liste.size()==chemins.size():
		var tous:=true
		for i in chemins.size():
			for sens in 2:
				if controle.mesures.get("rive_%02d_%d_parcours"%[i,sens])!=true: tous=false
		ident="rovia"
		_ok(tous,"itineraires")

const ProfilDeMarche=preload("res://rendu/profil_de_marche.gd")


func _echantillons() -> void:
	# L'étage choisit le niveau à sonder et les conditions du décor.
	# Le profil mesure les distances horizontales, même en escalier.
	var chemins:Array=passages.plan.voies+passages.plan.detours.values()
	var retour:bool="--inverse" in controle.args
	var series:=0
	for arg in controle.args:
		if not arg.begins_with("--coupes="): continue
		var reglages:PackedStringArray=arg.get_slice("=",1).split(",")
		if reglages.size()<2 or reglages.size()>6 or not reglages[0].is_valid_int():
			_ok(false,"coupes_arguments")
			return
		for k in range(1,reglages.size()):
			if not reglages[k].is_valid_float() or not is_finite(reglages[k].to_float()):
				_ok(false,"coupes_nombre")
				return
		var i:=reglages[0].to_int()
		var pas:=reglages[1].to_float()
		if i<0 or i>=chemins.size() or pas<1.:
			_ok(false,"coupes_trajet")
			return
		var d:=reglages[2].to_float() if reglages.size()>2 else pas*.5
		var fin:=reglages[3].to_float() if reglages.size()>3 else INF
		var angle:=deg_to_rad(reglages[4].to_float()) if reglages.size()>4 else .0
		var lever:=deg_to_rad(reglages[5].to_float()) if reglages.size()>5 else .0
		if d<.0 or fin<=d or absf(lever)>deg_to_rad(85.):
			_ok(false,"coupes_bornes")
			return
		var detour:bool=i>=passages.plan.voies.size()
		var nom:String=passages.plan.detours.keys()[i-passages.plan.voies.size()] if detour else str(i)
		var cotes:Dictionary=passages.plan.get("cotes_marche",{}).get(str(i),{}) if detour else {}
		var profil:=ProfilDeMarche.new()
		if not profil.preparer(chemins[i],cotes,detour):
			print("Trace ou hauteurs incomplètes · utiliser --trajets --angle pour ",nom)
			_ok(false,"coupes_cotes")
			return
		var fond:bool=not detour and passages.plan.modes[i] in ["canal","barque","souterrain"]
		var n:=0
		while d<minf(profil.longueur,fin):
			ident="coupe_%02d_%05d"%[i,roundi(d)]
			var direction:=profil.direction(d,angle,retour)
			var q:=profil.position_a(d)
			var cote:=q.y
			if detour: fond=cote<=1.079
			q.y=cote+.862 if detour else (2.211 if fond else 187.)
			joueur.placer(q,0.,.0,true)
			passages.canaux.galerie.placer(nom in passages.plan.detours_couverts or (i==11 and d>162. and d<2717.))
			passages.canaux.suivre(q,q,true)
			await _attendre(4)
			var sol:Vector3=passages.appui(q)
			_ok(sol.is_finite(),"depart")
			if sol.is_finite():
				joueur.placer(sol,0.,.0,true)
				_regard(Vector3(direction.x,.0,direction.y),lever if reglages.size()>5 else (.074 if fond else .026))
				await _attendre(14)
				if album:
					jeu.interface.hud.hide()
					await controle._images(5)
					await controle._photo(ident)
				print(ident," · ",joueur.position)
				_ok(joueur.is_on_floor(),"appui")
				if detour: _ok(absf(joueur.position.y-cote)<.178,"niveau")
				n+=1
			d+=pas
		_ok(n>0,"serie")
		series+=1
	_ok(series>0,"coupes_presentes")
	if album: jeu.interface.hud.show()

func _granit() -> void:
	var liste:=[1,2,3,7,10,11,12,16,18,19,20]
	for arg in controle.args:
		if arg.begins_with("--niveaux="):
			liste.clear()
			for code in arg.get_slice("=",1).split(","): liste.append(code.to_int())
	if album or "--salles" in controle.args:
		for n:int in liste:
			passages.liberer()
			passages.entrer(passages.Rovia.PARVIS,n)
			Engine.max_fps=0
			await _attendre(15)
			ident="granit_%02d"%n
			_ok(passages.tour_004() and passages.niveau==n and joueur.is_on_floor(),"depart")
			if not passages.tour_004(): return
			var d:Dictionary=passages.plan
			if album:
				jeu.interface.hud.hide()
				await controle._photo("granit_%02d_porte"%n)
				controle._touche(KEY_M)
				await controle._photo("granit_%02d_plan"%n)
				controle._touche(KEY_M)
				Engine.max_fps=0
				jeu.interface.hud.hide()
				var j:=int(d.spirale.debut)
				var haut:=int(d.axe.size()-1)
				await _angle(ident+"_haut",_pied_granit(d,haut),_pied_granit(d,haut-4),-.231)
				await _angle(ident+"_bas",_pied_granit(d,0),_pied_granit(d,1),.061)
				if n<20:
					await _angle(ident+"_montee",_pied_granit(d,j-1),_pied_granit(d,j+3),.181)
				if n not in [10,18,20]:
					var k:=floori(j*.311)
					await _angle(ident+"_chemin",_pied_granit(d,k),_pied_granit(d,k+1),-.073)
			if n in [10,18]:
				var axe:=Vector3(12.,0.,.0) if n==10 else Vector3(.0,0.,-6.)
				var centre:=Vector3.ZERO if n==10 else Vector3(9.,0.,-6.)
				var approche:=axe+Vector3.BACK*5.61
				joueur.placer(passages.salle.position+approche+Vector3.UP*.063,0.,-.032,true)
				await _attendre(8)
				if album: await controle._photo(ident+"_approche")
				var avant:int=joueur.nbr_collisions
				for p:Vector3 in [axe,centre,axe,approche]:
					_ok(await _suivre(passages.salle.position+p),"salle")
					if album and p==centre:
						_regard(Vector3(-.413,0.,-.827) if n==10 else Vector3.RIGHT,.063)
						await _attendre(9)
						await controle._photo(ident+"_dedans")
				print(ident," · aller et retour dans la salle ",joueur.nbr_collisions-avant," chocs à ",joueur.position)
				_ok(joueur.nbr_collisions==avant and joueur.is_on_floor(),"revenir")
				if n==18: _ok(is_instance_valid(passages.mur_cache) and passages.mur_cache.position.y<.03,"fermeture")
			if n==20 and album:
				for vue:Array in [["grille",72.,47.,.124],["battants",57.,32.,.121],["nef",42.,17.,.098],
								  ["colonne",24.,8.,.238],["retour",12.,46.,.131],["spirale",13.,2.,.356]]:
					await _angle(ident+"_"+vue[0],Vector3(0.,0.,vue[1]),Vector3(7.5 if vue[0]=="colonne" else .0,.0,vue[2]),vue[3])
			if album: jeu.interface.hud.show()
		return
	var debut:int=liste[0]
	if debut>1 or "--depuis-tour" in controle.args:
		passages.liberer()
		passages.entrer(passages.Rovia.PARVIS,debut)
		await _attendre(14)
	else:
		jeu._repere(passages.Rovia.PARVIS)
		await _attendre(16)
		_ok(passages.trouver()==passages.TOUR_GRANIT and not passages._indication(passages.TOUR_GRANIT).is_empty(),"parvis")
		controle._touche(KEY_E)
		await _attendre_seuil()
	_ok(passages.tour_004() and passages.niveau==debut and _memoire_001(),"tour")
	if passages.tour_004(): await _niveaux(debut,false,true)

func _pied_granit(d:Dictionary,i:int) -> Vector3:
	return Vector3(d.axe[i][0],d.cotes[i],d.axe[i][1])

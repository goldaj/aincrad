extends "res://rendu/visite_rovia.gd"
## Contrôles de l'atelier. Toute pose de comparaison part d'un départ en jeu.
var regard_bas:=.0
var largeur_profil:=.0
var accroupi:=0
var etroit:=0
const Treuil=preload("res://plateau/treuil_005.gd")

func _mesurer_etroit() -> void:
	var p:Vector3=joueur.position
	if absf(p.x-285.)>.58 or absf(p.y-5.)>.3: return
	if p.z>=3173. and p.z<=3177.:
		regard_bas=maxf(regard_bas,joueur.hauteur_vue+p.y-5.)
		accroupi+=1
	if p.z>=3180. and p.z<=3184.:
		largeur_profil=maxf(largeur_profil,2.*(absf(p.x-285.)+joueur.capsules.radius))
		etroit+=1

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
	if "--cristal" in c.args: ids=[618]
	if ids.is_empty():
		for k in range(passages.Karluin.SEUIL,passages.Karluin.DERNIER+1): ids.append(k)
	var lumiere:float=jeu.profil.donnees.soir
	var horizon:int=jeu.profil.donnees.horizon
	if "--couchant" in c.args: jeu._modifier("soir",1.)
	if "--lointain" in c.args: jeu._modifier("horizon",1800)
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
		if "--cristal" in c.args: await preload("res://rendu/controle_cristal.gd").new().verifier(self)
		elif "--porte" in c.args: await _forteresse()
		elif "--bennes" in c.args: await _bennes()
		elif "--trajets" in c.args: await _routes()
		elif "--echantillons" in c.args: await _paysages()
		else: await _reperes(ids)
	var ancien:Node3D=passages.salle
	controle._touche(KEY_R)
	await _attendre(19)
	_ok(not passages.actif() and not is_instance_valid(ancien) and not passages.ruines and passages.banques.is_empty() and not jeu.village.plateau.en_veille and joueur.collision_mask==7 and joueur.is_on_floor(),"retour_cite")
	if "--couchant" in c.args: jeu._modifier("soir",lumiere)
	if "--lointain" in c.args: jeu._modifier("horizon",horizon)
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

func _bennes() -> void:
	ident="cable_005"
	var t:Treuil=passages.ruines.transport
	_ok(t!=null,"gare")
	if not t: return
	var avant:=t.avance
	await _attendre(11)
	_ok(t.avance>avant and t.vitesse>2.4,"mouvement")
	t.set_process(false)
	var d:Dictionary=passages.plan.cable_005
	_ok(absf(t.longueur-d.jalons[-1])<.083 and t.poulies.size()==2 and t.bennes.size()==14,"dimensions")
	t.defiler(.0)
	var origine:=t.bennes[0].position
	var angle:=t.poulies[0].basis
	var derniere:=origine
	var ecart:=.0
	var plus_bas:=INF
	var plein:=true
	var vide:=true
	var copeaux:=0
	var alimentation:=0
	var n:=ceili(t.longueur/.149)
	for k in range(1,n+1):
		var s:=t.longueur*k/n
		t.defiler(s)
		var pose:=t.bennes[0].transform
		ecart=maxf(ecart,absf(derniere.distance_to(pose.origin)-t.longueur/n))
		derniere=pose.origin
		if s<t.jalons[0]: plein=plein and t.charges[0].visible
		if s>t.jalons[1] and s<t.jalons[2]: vide=vide and not t.charges[0].visible
		if s>=t.jalons[0] and s<=t.jalons[1]:
			var boite:MeshInstance3D=t.pivots[0].get_child(0)
			var bas:AABB=(pose*t.pivots[0].transform)*boite.get_aabb()
			plus_bas=minf(plus_bas,bas.position.y-53.4)
			for morceau in t.minerai:
				if morceau.visible: copeaux+=1
		if s>=t.jalons[2]:
			for morceau in t.arrivee:
				if morceau.visible: alimentation+=1
	_ok(plein and vide and copeaux>40 and alimentation>21,"chargement")
	_ok(plus_bas>2.6,"gabarit_quai")
	_ok(origine.distance_to(derniere)<.011 and ecart<.004,"parcours")
	_ok(not t.poulies[0].basis.is_equal_approx(angle) and t.poulies[0].basis.is_equal_approx(t.poulies[1].basis),"poulies")
	controle.mesures["bennes"]={"longueur":t.longueur,"ecart":ecart,"passage":plus_bas,"pas":n,"chute":copeaux}
	print("Transport ",controle.mesures.bennes)
	if album:
		for etape in [.031,.294,.437,.502,.59,.907]:
			t.defiler(lerpf(t.jalons[0],t.jalons[1],etape))
			ident="minerai_%03d"%roundi(etape*1000.)
			await _a_pied(Vector3(-35.742,54.1,284.28),Vector3(3.,.0,2.),NAN,Vector3(-32.68,57.069,287.041))
		ident="chemin_du_cable"
		t.defiler(t.jalons[0]-12.37)
		await _a_pied(Vector3(-31.997,54.1,278.012),Vector3(26.,.0,-231.),-.15)
		for etape in [.373,.471,.526,.617]:
			t.defiler(lerpf(t.jalons[2],t.jalons[3],etape))
			ident="godet_%03d"%roundi(etape*1000.)
			await _survoler(ident,Vector3(-2.861,28.781,32.055),Vector3(-5.747,28.903,34.205))
			_ok(joueur.libre,"camera")
		controle._touche(KEY_F)
		await _attendre(8)
	jeu._repere(601)
	await _attendre(18)
	if passages.ruines.portee<3100.:
		_ok(not is_instance_valid(t) and not passages.banques.has("suspentes"),"restitution")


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
		print(ident," ",actuel," attendu ",attendu," secteurs ",r.actifs.size()," appuis ",r.nb_appuis," lots ",r.volumes.size()," instances ",r.quartiers.visibles," sous roche ",r.dessous.visibles)
		if "--carte" in controle.args:
			controle._touche(KEY_M)
			var ui:Control=jeu.interface
			_ok(ui.carte.plan==passages.plan and ui.carte.accent==id-601 and ui.reperes.has(id) and ui.reperes[id].visible,"plan")
			var logis:=preload("res://interface/plan_logis.gd")
			var dedans:=id in [604,614,655,656,662,663,664,665,666,667,669,671,672,674,675,676]
			if dedans:
				_ok(absf(logis.etage(ui.carte.plan,Vector2(actuel.x,actuel.z),actuel.y).get("hauteur",-INF)-actuel.y)<.108,"coupe")
				if album: await controle._photo("coupe_%d"%id)
			controle._touche(KEY_M)
			if album: ui.hud.show()
			controle._touche(KEY_TAB)
			for echelle in 3:
				# La carte suit le rendu, même si plusieurs pas ont lieu dans l’image.
				await arbre.process_frame
				await arbre.process_frame
				_ok(ui.mini.is_visible_in_tree() and ui.mini.site=="Karluin" and ui.mini.galerie.plan==passages.plan and ui.mini.niveau==echelle and ui.mini.ici.distance_to(Vector2(actuel.x,actuel.z))<.1,"mini_%d"%echelle)
				if dedans:
					var niveau:Dictionary=logis.choisir(ui.mini.galerie)
					_ok((absf(niveau.get("hauteur",-INF)-actuel.y)<.108) if echelle==0 else niveau.is_empty(),"plan_interieur_%d"%echelle)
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
	if "--rues" in controle.args:
		for i in passages.plan.annexes.size():
			var nom_rue:="rue_%02d"%i
			passages.plan.sondes[nom_rue]=20.719 if i<31 else 33.25
			passages.plan.detours[nom_rue]=passages.plan.annexes[i]
	var chemins:Array=passages.plan.voies+passages.plan.detours.values()
	var liste:=range(chemins.size())
	if "--rues" in controle.args:
		liste=range(chemins.size()-passages.plan.annexes.size(),chemins.size())
	for arg in controle.args:
		if arg.begins_with("--voies="):
			liste.clear()
			for code in arg.get_slice("=",1).split(","):
				if code.is_valid_int(): liste.append(code.to_int())
				elif passages.plan.detours.has(code): liste.append(passages.plan.voies.size()+passages.plan.detours.keys().find(code))
				else: _ok(false,"trajet_inconnu_"+code)
	for i:int in liste:
		var trajet:Array=chemins[i].duplicate()
		var nom:String=str(i) if i<passages.plan.voies.size() else passages.plan.detours.keys()[i-passages.plan.voies.size()]
		var mesurer:=nom in ["profil","tabletiers"]
		ident="ruines_voie_"+nom
		if i==0: jeu._repere(601)
		else:
			var depart:Array=trajet[0]
			var q:=Vector3(depart[0],passages.plan.sondes.get(nom,89.),depart[1])
			joueur.placer(q,0.,.0,true)
			passages.ruines.suivre(q,q,true)
			await _attendre(3)
			var sol:Vector3=passages.appui(q)
			print(ident," · origine ",q," sol ",sol)
			_ok(sol.is_finite(),"depart")
			if not sol.is_finite(): continue
			joueur.placer(sol,0.,.0,true)
		await _attendre(11)
		if mesurer: arbre.physics_frame.connect(_mesurer_etroit)
		for sens in 2:
			largeur_profil=.0
			regard_bas=.0
			accroupi=0
			etroit=0
			ident="ruines_voie_%s_%d"%[nom,sens]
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
			if mesurer:
				m["hauteur_yeux_max"]=regard_bas
				m["largeur_prise"]=largeur_profil
				_ok(accroupi>0 and etroit>0 and regard_bas<.6096 and largeur_profil<.3048,"passages_etroits")
				_ok(is_equal_approx(joueur.capsules.radius,joueur.RAYON) and is_equal_approx(joueur.capsules.height,joueur.HAUTEUR),"debout")
			controle.mesures[ident]=m
			print(ident," ",m)
			_ok(fait and m.chocs==0 and rattrapages==0 and max_pas<.111 and perdus<10,"parcours")
			if not fait: break
		if mesurer: arbre.physics_frame.disconnect(_mesurer_etroit)
	if "--rues" in controle.args:
		for i in passages.plan.annexes.size():
			passages.plan.sondes.erase("rue_%02d"%i)
			passages.plan.detours.erase("rue_%02d"%i)
	joueur.fait.disconnect(_obstacle)

func _cote_de_galerie(d:float) -> float:
	var points:Array=passages.plan.galerie_005+passages.plan.cotes_puits
	for i in range(1,points.size()):
		var a:Array=points[i-1]
		var b:Array=points[i]
		var l:=Vector2(a[0],a[2]).distance_to(Vector2(b[0],b[2]))
		if l>.001 and d<=l: return lerpf(a[1],b[1],d/l)+.873
		d-=l
	return 32.873

func _paysages() -> void:
	# La capsule passe sur la voie, sous la voûte si une cote est indiquée.
	# Ces vues complètent les parcours à pied dans les deux sens.
	var n:=0
	for arg in controle.args:
		if arg.begins_with("--coupes="):
			var valeurs:String=arg.get_slice("=",1)
			var regles:PackedStringArray=valeurs.split(",")
			if regles.size()<2:
				_ok(false,"coupes_arguments")
				continue
			var id:String=regles[0]
			var points:Array=passages.plan.voies[id.to_int()] if id.is_valid_int() else passages.plan.detours[id]
			var pas:float=regles[1].to_float()
			if pas<1.:
				_ok(false,"coupes_intervalle")
				continue
			var debut:=regles[2].to_float() if regles.size()>2 else pas*.5
			var fin:=regles[3].to_float() if regles.size()>3 else INF
			var angle:=deg_to_rad(regles[4].to_float()) if regles.size()>4 else .0
			var ligne:=Curve2D.new()
			ligne.bake_interval=.58
			for pt:Array in points: ligne.add_point(Vector2(pt[0],pt[1]))
			var longueur:=ligne.get_baked_length()
			var d:=debut
			while d<=minf(longueur,fin):
				var p:=ligne.sample_baked(d)
				var delta:=ligne.sample_baked(minf(longueur,d+9.))-ligne.sample_baked(maxf(.0,d-3.))
				var cap:=delta.normalized().rotated(angle)*(-1. if "--inverse" in controle.args else 1.)
				var y:=regles[5].to_float() if regles.size()>5 else 92.
				if regles.size()<=5:
					if id=="2": y=_cote_de_galerie(d)
					elif passages.plan.detours.has(id): y=passages.plan.sondes[id]
				var h:=regles[6].to_float() if regles.size()>6 else .05
				ident="route_%s_%05d"%[id,roundi(d)]
				await _a_pied(Vector3(p.x,y,p.y),Vector3(cap.x,.0,cap.y),h)
				n+=1
				d+=pas
		elif arg.begins_with("--point=") or arg.begins_with("--vol="):
			var champ:PackedStringArray=arg.get_slice("=",1).split(",")
			if champ.size()!=7:
				_ok(false,"point_arguments")
				continue
			var q:=Vector3(champ[1].to_float(),champ[2].to_float(),champ[3].to_float())
			var but:=Vector3(champ[4].to_float(),champ[5].to_float(),champ[6].to_float())
			ident=champ[0]
			if arg.begins_with("--point="):
				await _a_pied(q,(but-q)*Vector3(1.,.0,1.),NAN,but)
			elif album:
				await _survoler(ident,q,but)
				_ok(joueur.libre and joueur.mobile.global_position.distance_to(q)<.07,"vol")
				controle._touche(KEY_F)
				await _attendre(8)
			n+=1
	if album: jeu.interface.hud.show()
	_ok(n>0,"serie")

func _a_pied(q:Vector3,cap:Vector3,h:float,objectif:=Vector3.INF) -> void:
	joueur.placer(q,0.,.0,true)
	passages.ruines.suivre(q,q,true)
	await _attendre(3)
	var sol:Vector3=passages.appui(q)
	_ok(sol.is_finite(),"sol")
	if not sol.is_finite(): return
	joueur.placer(sol,0.,.0,true)
	await _attendre(15)
	if is_nan(h): h=asin((objectif-joueur.camera.global_position).normalized().y)
	_regard(cap,h)
	await _attendre(4)
	_ok(joueur.is_on_floor() and joueur.accessible(joueur.position+Vector3.UP*.056),"appui")
	if album:
		jeu.interface.hud.hide()
		await controle._images(6)
		await controle._photo(ident)
	print(ident," · ",joueur.position," chantiers ",passages.ruines.volumes.size()," instances ",passages.ruines.quartiers.visibles)

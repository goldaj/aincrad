extends "res://rendu/visite_rovia.gd"
## Contrôles d’un plateau chargé par secteurs. Le script du lieu apporte les
## trajectoires, les prises de vue et les repères. Un seul banc gère les entrées,
## le retour au 001, les trois échelles, la halte, le vol et la marche aller-retour.

func _numero_rue(code:String,n:int) -> bool:
	if not code.begins_with("rue_"): return false
	var k:=code.substr(4)
	return k.is_valid_int() and k.to_int()>=0 and k.to_int()<n

func _cadres(_id:int,_r:RefCounted) -> void:
	pass

func _controle_plan(_id:int,_carte:Control,_ici:Vector3) -> void:
	pass

func _repere_initial(_nom:String) -> int:
	return -1

# Le trait de carte peut aboutir au centre du donjon. À pied, rejoindre la porte.
func _terminus(_nom:String) -> int:
	return -1

func _trajets() -> Dictionary:
	return {}

func _altitude_sonde(_nom:String) -> float:
	return 125.

func _liaison() -> void:
	_ok(false,"liaison_non_definie")

func _franchir(cible:Script,id:int,rang_bas:int,dernier:int,banque:String) -> void:
	ident="liaison_%03d"%cible.RANG
	var dehors:Node3D=passages.salle
	_ok(passages.trouver()==id and passages._indication(id).is_empty(),"dos")
	controle._touche(KEY_E)
	await _attendre(9)
	_ok(passages.salle==dehors and passages.plateau()==cible.RANG,"porte_fermee")
	_regard(-cible.SORTIE,.0)
	await _attendre(3)
	_ok(not passages._indication(id).is_empty(),"invite")
	controle._pad(JOY_BUTTON_B)
	await _attendre_seuil()
	var haut:bool=passages.tour_propre() and passages.plateau()==rang_bas and passages.niveau==dernier
	_ok(haut and not is_instance_valid(dehors) and passages.paysage==null and _memoire_001(),"retour")
	if not haut: return
	var salle_haute:Node3D=passages.salle
	var fin:Vector3=passages._haut()
	var a:Array=passages.plan.axe[-2]
	var sens:=Vector3(fin.x-a[0],0.,fin.z-a[1]).normalized()
	_regard(-sens,.0)
	await _attendre(4)
	_ok(passages.trouver()==id and passages._indication(id).is_empty(),"dos_bas")
	controle._touche(KEY_E)
	await _attendre(9)
	_ok(passages.salle==salle_haute and passages.plateau()==rang_bas,"reste_bas")
	_regard(sens,.0)
	await _attendre(3)
	_ok(not passages._indication(id).is_empty(),"invite_bas")
	controle._touche(KEY_E)
	await _attendre_seuil()
	var arrivee:bool=passages.plateau()==cible.RANG and passages.paysage and passages.paysage.get_script()==cible
	_ok(arrivee and not is_instance_valid(salle_haute) and not passages.banques.has(banque) and _memoire_001(),"arrivee")
	if arrivee:
		_ok(joueur.position.distance_to(cible.position(passages.plan,cible.SEUIL))<.122 and joueur.is_on_floor(),"pied")
		_ok(passages.trouver()==id and passages._indication(id).is_empty(),"axe")

func _feuilleter(ui:Control,site:String) -> bool:
	# La carte des passages s'ouvre sur la grotte. Vérifier les vrais boutons,
	# même quand la destination est au-delà du dernier onglet visible.
	var n:int=ui.sites_passages.size()
	var cible:int=ui.sites_passages.find(site)
	if cible<0 or ui.souterrain!=ui.sites_passages[0]: return false
	if n>8:
		for sens in ["PageDroite","PageGauche"]:
			var vus:={}
			for tour in range(n):
				if not _verifier_sites(ui): return false
				for j in range(n):
					if ui.panneau.has_node("Passage%d"%j): vus[j]=true
				if tour>0 and ui.panneau.has_node("Passage0"):
					ui.panneau.get_node("Passage0").pressed.emit()
					break
				var page:Button=ui.panneau.get_node_or_null(sens)
				if not page or page.disabled or not page.is_visible_in_tree(): return false
				page.pressed.emit()
			if vus.size()!=n or ui.souterrain!=ui.sites_passages[0]: return false
	for tour in range(n):
		var bouton:Button=ui.panneau.get_node_or_null("Passage%d"%cible)
		if bouton and bouton.is_visible_in_tree() and not bouton.disabled:
			bouton.pressed.emit()
			return ui.souterrain==site and _verifier_sites(ui)
		var suite:Button=ui.panneau.get_node_or_null("PageDroite")
		if not suite or suite.disabled or not suite.is_visible_in_tree(): return false
		suite.pressed.emit()
	return false

func _banc(c:Node,rang:int,site:String,propriete:String,secteur:Script,cle_halte:String) -> void:
	controle=c
	jeu=c.jeu
	joueur=jeu.joueur
	passages=jeu.passages
	arbre=jeu.get_tree()
	joueur.fait.connect(_fait)
	album="--album" in c.args
	ident=site.to_lower()
	var ids:=[]
	for arg in c.args:
		if arg.begins_with("--vues="):
			for code in arg.get_slice("=",1).split(","):
				if secteur.destination(code.to_int()): ids.append(code.to_int())
				else: _ok(false,"repere_inconnu")
	if ids.is_empty():
		for k in range(secteur.SEUIL,secteur.SEUIL+secteur.CARTE.NOMBRE): ids.append(k)
	var lumiere:float=jeu.profil.donnees.soir
	var horizon:int=jeu.profil.donnees.horizon
	if "--couchant" in c.args: jeu._modifier("soir",1.)
	if "--lointain" in c.args: jeu._modifier("horizon",1800)
	if "--carte" in c.args:
		controle._touche(KEY_M)
		jeu.interface.bouton_passages.pressed.emit()
		var pages:=_feuilleter(jeu.interface,site)
		_ok(pages,"pages_aller_retour")
		if not pages: jeu.interface.choisir_passage(site)
		_ok(jeu.interface.reperes.size()==secteur.CARTE.NOMBRE and jeu.interface.reperes.has(ids[0]),"menu")
		await _onglets(secteur,ids[0],rang)
		jeu.interface.reperes[ids[0]].pressed.emit()
	else: jeu._repere(ids[0])
	Engine.max_fps=0
	await _attendre(17)
	_ok(passages.get(propriete)!=null and _memoire_001(),"arrivee")
	if passages.get(propriete):
		if "--liaison" in c.args: await _liaison()
		elif "--tour" in c.args: await _tour_plateau(secteur)
		elif "--trajets" in c.args: await _parcours_banc(site,propriete,secteur)
		else: await _destinations_banc(ids,site,propriete,rang,secteur,cle_halte)
	var ancien:Node3D=passages.salle
	controle._touche(KEY_R)
	await _attendre(19)
	_ok(not passages.actif() and not is_instance_valid(ancien) and not passages.get(propriete) and passages.banques.is_empty() and not jeu.village.plateau.en_veille and joueur.collision_mask==7 and joueur.is_on_floor(),"retour_cite")
	if "--couchant" in c.args: jeu._modifier("soir",lumiere)
	if "--lointain" in c.args: jeu._modifier("horizon",horizon)
	joueur.fait.disconnect(_fait)

func _tour_plateau(secteur:Script) -> void:
	var id:int=secteur.PARVIS
	var action:int=passages.PORTES.find_key(id)
	ident=passages.TOURS[id].serie
	jeu._repere(id)
	await _attendre(17)
	_ok(passages.trouver()==action and not passages._indication(action).is_empty(),"parvis")
	controle._touche(KEY_E)
	await _attendre_seuil()
	_ok(passages.tour_propre() and passages.entree==id and passages.niveau==1 and _memoire_001(),"entree")
	if passages.tour_propre() and passages.entree==id: await _niveaux(1,false,false,secteur)

func _destinations_banc(ids:Array,site:String,propriete:String,rang:int,secteur:Script,cle_halte:String) -> void:
	var precedent:Node3D=passages.salle
	for id:int in ids:
		ident="%s_%d"%[site.to_lower(),id]
		var attendu:Vector3=secteur.position(passages.plan,id)
		jeu._repere(id)
		Engine.max_fps=0
		if album: jeu.interface.hud.hide()
		await _attendre(32)
		var actuel:Vector3=joueur.position
		_ok(joueur.is_on_floor() and attendu.distance_to(actuel)<.108 and joueur.accessible(actuel+Vector3.UP*.069),"appui")
		var r:RefCounted=passages.get(propriete)
		_ok(passages.salle==precedent and passages.plateau()==rang and r.nb_appuis>0 and _memoire_001(),"charge")
		_ligne_de_vue()
		print(ident," ",actuel," attendu ",attendu," secteurs ",r.actifs.size()," appuis ",r.nb_appuis," lots ",r.volumes.size()," instances ",r.quartiers.visibles)
		if "--carte" in controle.args:
			controle._touche(KEY_M)
			var ui:Control=jeu.interface
			_ok(ui.carte.plan==passages.plan and ui.carte.accent==id-secteur.SEUIL and ui.reperes.has(id) and ui.reperes[id].visible,"plan")
			if album: await controle._photo("plan_%d"%id)
			_controle_plan(id,ui.carte,actuel)
			controle._touche(KEY_M)
			if album: ui.hud.show()
			controle._touche(KEY_TAB)
			for echelle in 3:
				# La carte suit le rendu, même si plusieurs pas ont lieu dans l’image.
				await arbre.process_frame
				await arbre.process_frame
				_ok(ui.mini.is_visible_in_tree() and ui.mini.site==site and ui.mini.galerie.plan==passages.plan and ui.mini.niveau==echelle and ui.mini.ici.distance_to(Vector2(actuel.x,actuel.z))<.1,"mini_%d"%echelle)
				if album and (echelle==0 or id==ids[0]): await controle._photo("mini_%d_%d"%[id,echelle])
				controle._touche(KEY_V)
			controle._touche(KEY_TAB)
			_ok(not ui.mini.is_visible_in_tree(),"mini_fermee")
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
			await _cadres(id,r)
		if "--vol" in controle.args:
			await _vol_vertical(id,attendu)
		if "--carte" in controle.args and id==ids[-1]:
			await _verifier_halte()
			_ok(passages.get(propriete)!=null and passages.halte.lire().get("lieu","")==cle_halte,"halte")
	controle.mesures["etapes_%03d"%rang]=ids.size()
	if album: jeu.interface.hud.show()

func _onglets(secteur,id:int,numero:int) -> void:
	var ui:Control=jeu.interface
	var onglets:Dictionary=secteur.CARTE.GROUPES
	var retenu:=0
	var vus:={}
	var valides:=true
	valides=_verifier_sites(ui)
	for k in onglets.size():
		if onglets.size()>8 and k%8==0: ui.panneau.get_node("Region%d"%floori(k/8.)).pressed.emit()
		var b:Button=ui.panneau.get_node_or_null("Onglet%d"%k)
		if not b or not b.is_visible_in_tree():
			_ok(false,"onglet_%d"%k)
			return
		b.pressed.emit()
		var groupe:Array=onglets.values()[k]
		if id-secteur.SEUIL in groupe: retenu=k
		for decalage in groupe:
			if vus.has(decalage) or not ui.reperes.has(decalage+secteur.SEUIL): valides=false
			vus[decalage]=true
		for i:int in ui.reperes:
			var cible:Button=ui.reperes[i]
			valides=valides and cible.visible==((i-secteur.SEUIL) in groupe)
			if cible.visible:
				var largeur:float=ui.gras.get_string_size(cible.text,HORIZONTAL_ALIGNMENT_LEFT,-1,cible.get_theme_font_size("font_size")).x
				if largeur>cible.size.x-11.:
					print("Libellé à resserrer ",cible.text," · ",largeur," px")
					valides=false
	if onglets.size()>8: ui.panneau.get_node("Region%d"%floori(retenu/8.)).pressed.emit()
	ui.panneau.get_node("Onglet%d"%retenu).pressed.emit()
	ui.reperes[id].mouse_entered.emit()
	_ok(valides and vus.size()==ui.reperes.size() and ui.reperes[id].is_visible_in_tree(),"onglets_et_titres")
	if album: await controle._photo("plan_%03d"%numero)
	ui.vue_urbus.pressed.emit()
	_ok(ui.carte.pas<5. and ui.carte.accent==id-secteur.SEUIL,"echelle_locale")
	if album: await controle._photo("plan_local_%03d"%numero)
	ui.vue_urbus.pressed.emit()

func _vol_vertical(_id:int,attendu:Vector3) -> void:
	await _poser_vol(attendu,18.,"vol_pose")

func _poser_vol(attendu:Vector3,hauteur:float,libelle:String,decalage:=Vector3.ZERO) -> void:
	controle._touche(KEY_F)
	await _attendre(6)
	joueur.mobile.global_position=joueur.position+Vector3.UP*hauteur+decalage
	controle._touche(KEY_G)
	await _attendre(12)
	var pose:bool=not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(attendu)<.15
	if not pose:
		print(ident," · ",libelle," en ",joueur.position," cible ",attendu," vol ",joueur.libre," sol ",joueur.is_on_floor())
	_ok(pose,libelle)
	if joueur.libre: controle._touche(KEY_F)

func _ouvrir_carnet(chemin:String) -> Dictionary:
	var f:=FileAccess.open(chemin,FileAccess.READ)
	if not f or f.get_length()>4194304: return {}
	var carnet:Variant=JSON.parse_string(f.get_as_text())
	if not carnet is Dictionary or carnet.get("format")!="aincrad.trajets/1" or carnet.get("plateau")!=passages.plateau(): return {}
	var lignes:Variant=carnet.get("trajets")
	if not lignes is Dictionary: return {}
	for cle in lignes:
		if not cle.is_valid_identifier() or not lignes[cle] is Array or lignes[cle].size()<2: return {}
		for p in lignes[cle]:
			if not p is Array or p.size()!=3: return {}
			for cote in p:
				if not cote is float or not is_finite(cote): return {}
	return lignes

func _parcours_banc(site:String,propriete:String,secteur:Script) -> void:
	var d:Dictionary=passages.plan
	var disponibles:=_trajets()
	for arg in controle.args:
		if arg.begins_with("--carnet="):
			disponibles=_ouvrir_carnet(arg.trim_prefix("--carnet="))
			_ok(not disponibles.is_empty(),"carnet")
			if disponibles.is_empty(): return
	var chemins:=disponibles.duplicate()
	if "--rues" in controle.args:
		chemins.clear()
		for k in d.annexes.size(): chemins["rue_%02d"%k]=d.annexes[k]
	for arg in controle.args:
		if arg.begins_with("--rues="):
			var plage:String=arg.get_slice("=",1)
			var debut_rue:=plage.get_slice("-",0).to_int()
			var fin_rue:=plage.get_slice("-",1).to_int()
			chemins.clear()
			if debut_rue<0 or fin_rue>=d.annexes.size() or fin_rue<debut_rue:
				_ok(false,"plage_rues")
				return
			for i in range(debut_rue,fin_rue+1): chemins["rue_%02d"%i]=d.annexes[i]
		if arg.begins_with("--voies="):
			chemins.clear()
			for code in arg.get_slice("=",1).split(","):
				if _numero_rue(code,d.annexes.size()): chemins[code]=d.annexes[code.substr(4).to_int()]
				elif code.is_valid_int() and code.to_int()>=0 and code.to_int()<d.voies.size(): chemins[code]=d.get("lacets",{}).get(code,d.voies[code.to_int()])
				elif disponibles.has(code): chemins[code]=disponibles[code]
				else: _ok(false,"trajet_inconnu_"+code)
	for nom:String in chemins:
		var trajet:Array=chemins[nom].duplicate(true)
		ident=site.to_lower()+"_voie_"+nom
		var cote:bool=trajet[0].size()==3
		var debut:int=-1 if cote else _repere_initial(nom)
		var entree:int=-1 if cote else _terminus(nom)
		if entree>=0:
			var cible:Array=d.poses[entree-int(d.premier)]
			var seuil:=Vector2(cible[0],cible[2])
			var fin:=Vector2(trajet[-1][0],trajet[-1][1])
			var coupe:=-1
			for i in range(trajet.size()-2,-1,-1):
				var a:=Vector2(trajet[i][0],trajet[i][1])
				var b:=Vector2(trajet[i+1][0],trajet[i+1][1])
				if seuil.distance_to(Geometry2D.get_closest_point_to_segment(seuil,a,b))<.3:
					coupe=i
					break
			# Le trait atteint le centre du fût, à une distance variable du parvis.
			# Éprouver le centre prévu, le pied de porte et le sens de franchissement.
			var repere:Array=d.stations[entree-int(d.premier)]
			var centre:=Vector2(repere[1],repere[2])
			var pied:Vector3=secteur.PIED_TOUR
			var axe:Vector3=secteur.AXE_TOUR
			var recul:=pied-Vector3(seuil.x,cible[1],seuil.y)
			var alignement:=seuil.direction_to(centre).dot(Vector2(axe.x,axe.z))
			var juste:=coupe>=0 and fin.distance_to(centre)<.05 and alignement>.99
			juste=juste and recul.dot(axe)>.3 and recul.dot(axe)<2.55 and recul.cross(axe).length()<.09
			_ok(juste,"axe_entree")
			if not juste: continue
			trajet.resize(coupe+1)
			trajet.append([seuil.x,seuil.y])
		if debut>=0:
			# Le trait de carte peut partir du centre d’un vantail fermé.
			# Partir de la véritable position de voyage dans les deux sens.
			jeu._repere(debut)
			trajet[0]=[joueur.position.x,joueur.position.z]
		else:
			var depart:Array=trajet[0]
			var rue:bool=nom.begins_with("rue_")
			var origine:String="rue_"+str(nom.substr(4).to_int()) if rue else nom
			var y:float=d.get("sondes",{}).get(origine,_altitude_sonde(nom))
			var q:=Vector3(depart[0],depart[1]+1.15 if cote else y,depart[-1])
			joueur.placer(q,0.,.0,true)
			passages.get(propriete).suivre(q,q,true)
			await _attendre(3)
			var sol:Vector3=passages.appui(q)
			_ok(sol.is_finite() and (not cote or absf(sol.y-depart[1])<.19),"depart")
			if not sol.is_finite(): continue
			joueur.placer(sol,0.,.0,true)
		await _attendre(12)
		for sens in 2:
			ident=site.to_lower()+"_voie_%s_%d"%[nom,sens]
			var initial:float=joueur.distance
			var chocs:int=joueur.nbr_collisions
			perdus=0
			rattrapages=0
			max_pas=0.
			var fait:=true
			var indice:=0
			var ecart:=.0
			for j in range(1,trajet.size()):
				indice=j if sens==0 else trajet.size()-j-1
				var t:Array=trajet[indice]
				if not await _suivre(Vector3(t[0],t[1] if cote else .0,t[-1])):
					fait=false
					break
				if cote: ecart=maxf(ecart,absf(joueur.position.y-t[1]))
				if album and j%24==3: await controle._photo(ident+"_%03d"%j)
			var m:={"distance":joueur.distance-initial,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages,"dernier":indice,"ecart_cote":ecart}
			controle.mesures[ident]=m
			print(ident," ",m)
			_ok(fait and m.chocs==0 and ecart<.19 and rattrapages==0 and max_pas<.111 and perdus<10,"parcours")
			if not fait: break
			if entree>=0 and sens==0:
				_ok(passages.trouver()==passages.PORTES.find_key(entree) and not passages._indication(passages.trouver()).is_empty(),"porte")

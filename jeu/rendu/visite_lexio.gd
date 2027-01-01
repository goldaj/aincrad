extends "res://rendu/visite_plateaux.gd"

const LX=preload("res://plateau/lexio.gd")

func verifier(c:Node) -> void:
	await _banc(c,7,"Lexio","paysage",LX,"007.lexio")

func _repere_initial(nom:String) -> int:
	if nom=="0": return LX.SEUIL
	return -1

func _terminus(nom:String) -> int:
	if nom=="3": return LX.PARVIS
	return -1

func _cadres(id:int,r:RefCounted) -> void:
	if id!=LX.SEUIL: return
	var point:=Vector3(4176.155,17.,-1024.792)
	joueur.placer(point,0.,.0,true)
	r.suivre(point,point,true)
	_regard(LX.PORTE-point,.093)
	await _attendre(23)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(point)<.19,"contrechamp")
	await controle._photo("escalier_lexio")
	jeu._repere(id)
	await _attendre(18)

func _liaison() -> void:
	ident="liaison_007"
	var dehors:Node3D=passages.salle
	var id:int=passages.PORTE_VENT
	_ok(passages.trouver()==id and passages._indication(id).is_empty(),"dos")
	controle._touche(KEY_E)
	await _attendre(9)
	_ok(passages.salle==dehors and passages.plateau()==7,"porte_fermee")
	_regard(-LX.SORTIE,.0)
	await _attendre(3)
	_ok(not passages._indication(id).is_empty(),"invite")
	controle._pad(JOY_BUTTON_B)
	await _attendre_seuil()
	var haut:bool=passages.tour_propre() and passages.plateau()==6 and passages.niveau==10
	_ok(haut and not is_instance_valid(dehors) and passages.paysage==null and _memoire_001(),"retour")
	if not haut: return
	var salle_haute:Node3D=passages.salle
	var fin:Vector3=passages._haut()
	var a:Array=passages.plan.axe[-2]
	var sens:=Vector3(fin.x-a[0],0.,fin.z-a[1]).normalized()
	_regard(-sens,.0)
	await _attendre(4)
	_ok(passages.trouver()==id and passages._indication(id).is_empty(),"dos_006")
	controle._touche(KEY_E)
	await _attendre(9)
	_ok(passages.salle==salle_haute and passages.plateau()==6,"reste_006")
	_regard(sens,.0)
	await _attendre(3)
	_ok(not passages._indication(id).is_empty(),"invite_006")
	controle._touche(KEY_E)
	await _attendre_seuil()
	var arrivee:bool=passages.plateau()==7 and passages.paysage is LX
	_ok(arrivee and not is_instance_valid(salle_haute) and not passages.banques.has("dunes10") and _memoire_001(),"arrivee")
	if arrivee:
		_ok(joueur.position.distance_to(LX.position(passages.plan,LX.SEUIL))<.122 and joueur.is_on_floor(),"pied")
		_ok(passages.trouver()==id and passages._indication(id).is_empty(),"axe")

func _vol_vertical(id:int,attendu:Vector3) -> void:
	if id not in [808,818,823,830,836]:
		await super._vol_vertical(id,attendu)
		return
	# Une visée sous toiture n'a pas le même premier impact depuis le ciel.
	var position:Vector3=joueur.position
	var haut:Vector3=passages.appui(position+Vector3.UP*18.)
	print(ident," · appui supérieur ",haut," depuis ",position)
	await _poser_vol(attendu,1.96,"vol_sous_abri")
	if id==823 or id==830:
		var ciel:=position+Vector3.UP*18.
		var rayon:=PhysicsRayQueryParameters3D.create(ciel,ciel-Vector3.UP*24.,passages.COUCHE)
		var choc:Dictionary=passages.sonder(rayon)
		print(ident," · obstacle en hauteur ",choc.get("position")," normale ",choc.get("normal"))
		_ok(not haut.is_finite() and not choc.is_empty() and choc.normal.y<.75 and choc.position.y>attendu.y+2.,"pente_couverture")
		controle._touche(KEY_F)
		await _attendre(6)
		joueur.mobile.global_position=ciel
		controle._touche(KEY_G)
		await _attendre(12)
		_ok(joueur.libre and joueur.position.distance_to(position)<.18,"refus_pente")
		# Retrouver la marche depuis le même vol, sur le ponton ou la route.
		var libre:=Vector3(-2350.,19.61,3041.) if id==823 else Vector3(-3853.77,39.,128.12)
		var sol:Vector3=passages.appui(libre)
		print(ident," · point de dégagement ",sol)
		joueur.mobile.global_position=libre
		controle._touche(KEY_G)
		await _attendre(12)
		_ok(sol.is_finite() and not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(sol)<.15,"vol_degage")
		if joueur.libre: controle._touche(KEY_F)
	else:
		_ok(haut.is_finite() and haut.y>attendu.y+2. and haut.y<attendu.y+18.1,"toiture")
		if haut.is_finite(): await _poser_vol(haut,18.,"vol_toiture")
	jeu._repere(id)
	await _attendre(18)

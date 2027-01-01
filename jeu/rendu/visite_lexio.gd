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
	await _franchir(LX,passages.PORTE_VENT,6,10,"dunes10")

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

extends "res://rendu/visite_plateaux.gd"

const FB=preload("res://plateau/friben.gd")

func verifier(c:Node) -> void:
	await _banc(c,8,"Friben","paysage",FB,"008.friben")

func _repere_initial(nom:String) -> int:
	return FB.SEUIL if nom in ["0","9"] else -1

func _terminus(nom:String) -> int:
	return FB.PARVIS if nom=="3" else -1

func _liaison() -> void:
	await _franchir(FB,passages.PORTE_LAC,7,20,"aiguilles20")

# Les coupes des cinq ouvrages superposent deux appuis au même X/Z.
# Y du premier appui supérieur relu sur les triangles GLB dans la branche 008.
const HAUTS={903:57.,917:26.456,921:49.925,922:25.704,925:32.45}

func _vol_vertical(id:int,attendu:Vector3) -> void:
	if not HAUTS.has(id):
		await super._vol_vertical(id,attendu)
		return
	var position:Vector3=joueur.position
	# À +18 m sous la galerie, le rayon partirait dans son plancher.
	var hauteur:=20. if id==925 else 18.
	var haut:Vector3=passages.appui(position+Vector3.UP*hauteur)
	var cible:=Vector3(attendu.x,HAUTS[id]+.061,attendu.z)
	print(ident," · plan haut ",haut," attendu ",cible," depuis ",position)
	_ok(haut.is_finite() and haut.distance_to(cible)<.093,"niveau_haut")
	await _poser_vol(attendu,1.96,"vol_sous_abri")
	var decalage:=Vector3.ZERO
	if id==903:
		# La projection de la taverne passe à 29 cm du socle du portail.
		# Le rayon atteint la terrasse, la capsule de 31 cm doit être refusée.
		_ok(not joueur.accessible(haut),"socle_trop_proche")
		controle._touche(KEY_F)
		await _attendre(6)
		joueur.mobile.global_position=position+Vector3.UP*hauteur
		controle._touche(KEY_G)
		await _attendre(12)
		_ok(joueur.libre and joueur.position.distance_to(position)<.15,"vol_refus_socle")
		if joueur.libre: controle._touche(KEY_F)
		await _attendre(12)
		decalage=Vector3.LEFT*.8
		var libre:Vector3=passages.appui(position+Vector3.UP*hauteur+decalage)
		_ok(libre.is_finite() and libre.distance_to(cible+decalage)<.093 and joueur.accessible(libre),"terrasse_libre")
	await _poser_vol(cible+decalage,hauteur,"vol_niveau_haut",decalage)
	jeu._repere(id)
	await _attendre(18)

extends RefCounted

# L'horizon étendu se peuple par couronnes. Les mêmes fonctions de
# chargement peuvent progresser plusieurs fois entre deux rafraîchissements.
# On ne modifie ni les seuils de détail, ni le budget de la promenade.
static func charger(arbre:SceneTree, lieu:Node, point:Vector3, pied:Vector3) -> bool:
	var terrain = lieu.plateau
	var debut := Time.get_ticks_msec()
	var tour := 0
	var confirmations := 0
	while Time.get_ticks_msec()-debut<240000:
		await arbre.process_frame
		var fin := Time.get_ticks_msec()+37
		for i in 28:
			var arbres:Dictionary=terrain.flore.bilan()
			var murs:Dictionary=terrain.bati.bilan()
			if terrain.erreurs or arbres.erreurs or murs.erreurs:
				return false
			if arbres.attente==0 and arbres.a_poser==0 and arbres.tache<0 and murs.en_attente==0 and murs.en_lecture==0:
				confirmations+=1
				if confirmations>=2:
					print("Prêt · portée ",arbres.perimetre," · flore ",arbres.actifs," · bâti ",murs.actifs," · files vides")
					return true
				break
			confirmations=0
			if i==0 and tour%43==0:
				print("Portée ",arbres.perimetre," m · flore en attente ",arbres.attente," · bâti ",murs.en_attente)
			terrain.suivre(point,pied)
			if Time.get_ticks_msec()>=fin: break
		tour+=1
	return false

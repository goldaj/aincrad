extends SceneTree
## Contrôler les onglets avant de fabriquer les volumes ou d'ouvrir la carte.
## Même entrée pour les cartes qui emploient GROUPES et monde/<nom>.json.
func _initialize() -> void:
	var args:=OS.get_cmdline_user_args()
	if args.size()==1 and args[0]=="--essai":
		quit(essayer())
		return
	if args.size()!=1 or not args[0].is_valid_identifier():
		printerr("Préciser le nom du plan après --")
		quit(2)
		return
	var nom:=args[0]
	var carte=load("res://interface/carte_%s.gd"%nom)
	var doc=JSON.parse_string(FileAccess.get_file_as_string("res://monde/%s.json"%nom))
	if not carte or not doc is Dictionary or not doc.get("stations") is Array or not doc.get("poses") is Array:
		printerr("Plan incomplet · ",nom)
		quit(2)
		return
	var constantes:Dictionary=carte.get_script_constant_map()
	if not constantes.get("GROUPES") is Dictionary or not carte.has_method("nombre"):
		printerr("La carte doit déclarer GROUPES et nombre() · ",nom)
		quit(2)
		return
	var groupes:Dictionary=constantes.GROUPES
	var stations:Array=doc.stations
	var poses:Array=doc.poses
	var erreurs:=verifier(groupes,stations,poses)
	if erreurs.is_empty() and carte.nombre()!=stations.size():
		erreurs.append("Décompte du jeu différent du plan")
	for erreur in erreurs: printerr(nom," · ",erreur)
	print(nom," · ",stations.size()," repères, ",groupes.size()," onglets, ",erreurs.size()," écarts.")
	quit(0 if erreurs.is_empty() else 1)

static func verifier(groupes:Dictionary,stations:Array,poses:Array) -> PackedStringArray:
	var erreurs:=PackedStringArray()
	var classe:Dictionary={}
	if stations.is_empty() or stations.size()!=poses.size():
		erreurs.append("Tailles des listes de repères et de poses")
	for libelle in groupes:
		if not groupes[libelle] is Array:
			erreurs.append("Liste absente · %s"%libelle)
			continue
		var onglet:Array=groupes[libelle]
		if onglet.is_empty():
			erreurs.append("Onglet vide · %s"%libelle)
		for indice in onglet:
			if not indice is int or indice<0 or indice>=stations.size():
				erreurs.append("Hors du plan · %s · %s"%[libelle,indice])
			elif classe.has(indice):
				erreurs.append("%s figure dans %s et %s"%[stations[indice][0],classe[indice],libelle])
			else:
				classe[indice]=libelle
	for indice in stations.size():
		if not classe.has(indice):
			erreurs.append("Sans onglet · %s (indice %d)"%[stations[indice][0],indice])
	return erreurs

static func essayer() -> int:
	# La régression d'origine omettait le tout dernier repère de la carte.
	var stations:=[["A"],["B"],["C"]]
	var poses:=[1,2,3]
	var cas:=[
		[{"A":[0],"B":[2,1]},poses,""],
		[{"A":[0,1]},poses,"Sans onglet"],
		[{"A":[0,1],"B":[0,2]},poses,"A figure dans A et B"],
		[{"A":[0,1,1,2]},poses,"B figure dans A et A"],
		[{"A":[0,1,2,3]},poses,"Hors du plan"],
		[{"A":[0,1,2,-1]},poses,"Hors du plan"],
		[{"A":[2,1,0],"B":[]},poses,"Onglet vide"],
		[{"A":[2,1,0],"B":false},poses,"Liste absente"],
		[{"A":[0,1,2,0.5]},poses,"Hors du plan"],
		[{"A":[0,1,2]},[1],"Tailles des listes"],
	]
	for i in cas.size():
		var c:Array=cas[i]
		var erreurs:=verifier(c[0],stations,c[1])
		if erreurs.is_empty() and c[2]=="": continue
		if erreurs.size()==1 and c[2]!="" and erreurs[0].begins_with(c[2]): continue
		printerr("Onglets · cas ",i+1," · réponses inattendues ",erreurs)
		return 1
	print("Onglets · ",cas.size()," cas vérifiés.")
	return 0

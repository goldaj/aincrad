extends SceneTree
## Contrôle des lignes de fuite et des axes de visite, hors du réglage
## personnel. Les coordonnées sont absolues et viennent du même repère
## que cotes.json. Les six coordonnées sont suivies du champ, du décentrement
## et, si nécessaire, du roulis en degrés. Aucune mesure de performances.

const Paysage = preload("res://paysage.gd")
const Options = preload("res://preferences.gd")


func _initialize() -> void:
	_lancer.call_deferred()


func _lancer() -> void:
	var args := {}
	for arg in OS.get_cmdline_user_args():
		if arg.contains("="): args[arg.get_slice("=", 0)] = arg.substr(arg.find("=") + 1)
	var base := ProjectSettings.globalize_path("res://").get_base_dir().get_base_dir()
	var fichier := base.path_join("outils/plateau/objectif.gd")
	var objectif := GDScript.new()
	objectif.source_code = FileAccess.get_file_as_string(fichier)
	if objectif.reload() != OK:
		printerr("Objectif absent ou invalide ", fichier)
		quit(2)
		return
	var camera := Camera3D.new()
	root.add_child(camera)
	camera.current = true
	camera.near = .054
	var poses = JSON.parse_string(FileAccess.get_file_as_string(args.get("--serie", "")))
	var sortie: String = args.get("--sortie", "")
	if typeof(poses) != TYPE_DICTIONARY or poses.is_empty() or sortie.is_empty():
		printerr("Préciser --serie et --sortie")
		quit(2)
		return
	if DirAccess.make_dir_recursive_absolute(sortie) != OK:
		quit(2)
		return
	var numeroprofil := int(args.get("--profils", "2"))
	var attente := int(args.get("--stabilisation", "20"))
	var controle_seul := "--controle-seul" in OS.get_cmdline_user_args()
	var anomalies := preload("res://anomalies.gd").new()
	OS.add_logger(anomalies)
	var lieu: Paysage
	var options := Options.new(true)
	if not controle_seul:
		lieu = Paysage.new()
		root.add_child(lieu)
		lieu.construire()
		options.qualite(numeroprofil)
		if "--visibilite" in args: options.donnees.horizon = int(args["--visibilite"])
		options.donnees.soir = float(args.get("--soir", "0"))
		options.appliquer(root, false, true)
		# Une vue prise sous un autre profil ne peut pas faire foi pour lui.
		var o: Dictionary = options.donnees
		print("Profil ",Options.nom_qualite(o,true)," · horizon ",o.horizon,
			" · détail ",o.detail," · ombres ",o.ombres," · végétation ",o.vegetation,
			" · MSAA ",1 << int(root.msaa_3d),"x · échelle ",snappedf(root.scaling_3d_scale,.01),
			" · estimation interne ",options.dimensions(root.size))
		Engine.max_fps = clampi(int(args.get("--cadence", "15")),1,30)
		lieu.regler(options.donnees)
	for nom in poses:
		var pose: Array = poses[nom]
		if pose.size() not in [8,9] or not String(nom).is_valid_filename():
			printerr("Point à relire ", nom)
			quit(2)
			return
		var point := Vector3(pose[0],pose[1],pose[2])
		var but := Vector3(pose[3],pose[4],pose[5])
		var champ := float(pose[6])
		var maintien := float(pose[7])
		var roulis := float(pose[8]) if pose.size() == 9 else 0.
		if not controle_seul:
			camera.far = Options.Portees.plan_lointain(point,lieu.plateau.CENTRE,lieu.plateau.RAYON)
			lieu.couvert.initialiser(point)
			lieu.preparer_visite(point)
		camera.global_position = point
		camera.look_at(but)
		objectif.cadrer(camera,champ,maintien,roulis)
		var milieu := root.get_visible_rect().size * .5
		var erreur := camera.unproject_position(but).distance_to(milieu)
		var coin := but + camera.global_basis.x * 2.23
		var ecart := camera.unproject_position(coin + Vector3.UP * 5).x - camera.unproject_position(coin).x
		print("Angle ",nom," champ ",champ," maintien ",maintien," roulis ",roulis," centre ",snappedf(erreur,.001)," px, aplomb ",snappedf(ecart,.001))
		if erreur > .4 or (maintien == 1.0 and is_zero_approx(roulis) and absf(ecart) > .04):
			quit(3)
			return
		if controle_seul: continue
		if not await _attendre_lieu(lieu,point):
			printerr("Vue incomplète ",nom)
			quit(6)
			return
		for i in attente: await process_frame
		await RenderingServer.frame_post_draw
		var image := root.get_texture().get_image()
		print("Capture ",nom," ",image.get_size())
		if image.save_png(sortie.path_join(str(numeroprofil) + "-" + String(nom) + ".png")) != OK:
			quit(4)
			return
	OS.remove_logger(anomalies)
	var bilan := anomalies.bilan()
	quit(9 if bilan.shaders > 0 or bilan.scripts > 0 else 0)

# L'horizon étendu se peuple par couronnes. Les mêmes fonctions de
# chargement peuvent progresser plusieurs fois entre deux rafraîchissements.
# On ne modifie ni les seuils de détail, ni le budget de la promenade.
func _attendre_lieu(lieu:Paysage,point:Vector3) -> bool:
	var terrain = lieu.plateau
	var debut := Time.get_ticks_msec()
	var tour := 0
	var confirmations := 0
	while Time.get_ticks_msec()-debut<240000:
		await process_frame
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
			terrain.suivre(point,point)
			if Time.get_ticks_msec()>=fin: break
		tour+=1
	return false

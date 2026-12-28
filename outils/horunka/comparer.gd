extends SceneTree
## Adaptateur de la zone. Aucun accès aux réglages de la partie personnelle.
const Paysage = preload("res://paysage.gd")
const Options = preload("res://preferences.gd")

var village: Paysage
var options: Options
var visibilite := 0
var plein_detail := -2
var stabilisation := 0
var soir:=0.


func _initialize() -> void:
	_lancer.call_deferred()


func _portees() -> bool:
	for arg in OS.get_cmdline_user_args():
		var valeur:=arg.get_slice("=",1)
		if arg.begins_with("--visibilite="):
			if valeur=="sans-limite": visibilite=Options.Portees.SANS_LIMITE
			elif valeur.is_valid_int() and int(valeur)>=120 and int(valeur)<=Options.Portees.DERNIER_METRE: visibilite=int(valeur)
			else: return false
		if arg.begins_with("--plein-detail="):
			if valeur=="profil": plein_detail=Options.Portees.SELON_PROFIL
			elif valeur=="horizon": plein_detail=Options.Portees.JUSQU_AU_BOUT
			elif valeur.is_valid_int() and int(valeur)>=10 and int(valeur)<=Options.Portees.DERNIER_METRE: plein_detail=int(valeur)
			else: return false
		if arg.begins_with("--soir="):
			if not valeur.is_valid_float() or not is_finite(float(valeur)) or float(valeur)<0. or float(valeur)>1.: return false
			soir=float(valeur)
		if arg.begins_with("--altitudes=") and valeur not in ["absolues","relatives"]: return false
		if arg.begins_with("--stabilisation="):
			if not valeur.is_valid_int() or int(valeur)<1 or int(valeur)>3600: return false
			stabilisation=int(valeur)
	return true


func _lancer() -> void:
	if not _portees():
		printerr("Option de distance, de lumière, de hauteur ou de stabilisation invalide.")
		quit(2)
		return
	var depot := ProjectSettings.globalize_path("res://project.godot").get_base_dir().get_base_dir()
	var dossier := OS.get_environment("AGENT_TOOLKIT").strip_edges()
	var lien := depot.path_join(".git/aincrad-toolkit")
	if dossier.is_empty() and FileAccess.file_exists(lien):
		dossier = FileAccess.get_file_as_string(lien).strip_edges()
	var reference = JSON.parse_string(
		FileAccess.get_file_as_string(depot.path_join("outils/atelier3d/revision.json"))
	)
	var source := dossier.path_join("tools/game-development/scene-3d/bench.gd")
	if (
		not dossier.is_absolute_path()
		or not FileAccess.file_exists(source)
		or not reference is Dictionary
	):
		printerr("Définir AGENT_TOOLKIT sur la copie locale décrite dans PROJECT_TOOLKIT.md")
		quit(2)
		return
	var code := FileAccess.get_file_as_string(source).replace("\r\n", "\n")
	if code.sha256_text() != reference.get("sha256_lf", {}).get("bench.gd", ""):
		printerr("Banc différent de la révision retenue dans outils/atelier3d/revision.json")
		quit(2)
		return
	var programme := GDScript.new()
	programme.source_code = code
	if programme.reload() != OK:
		printerr("Banc de comparaison invalide")
		quit(2)
		return
	var banc = programme.new()
	var anomalies:=preload("res://anomalies.gd").new()
	OS.add_logger(anomalies)
	await banc.run(self, self)
	OS.remove_logger(anomalies)
	var erreurs:=anomalies.bilan()
	if erreurs.shaders>0 or erreurs.scripts>0:
		printerr("Prises à écarter. Erreurs de shader ou de script ",erreurs)
		quit(9)


func defaults() -> Dictionary:
	return {"vues": "place,bois,ble,vol", "profils": "2", "fov": str(Options.BASE.fov),
		"visibilite":"","plein-detail":"","stabilisation":"","altitudes":"relatives","soir":"0"}


func view_file() -> String:
	return get_script().resource_path.get_base_dir().path_join("vues.json")


func profiles() -> Array:
	return range(Options.NOMS.size())


func build_scene() -> void:
	village = Paysage.new()
	options = Options.new(true)
	root.add_child(village)
	village.construire()


func configure_camera(camera: Camera3D) -> void:
	camera.near = .054
	camera.far = Options.Portees.SANS_LIMITE


func profile(p: int) -> Dictionary:
	options.qualite(p)
	options.donnees.soir=soir
	if visibilite: options.donnees.horizon=visibilite
	if plein_detail>=Options.Portees.JUSQU_AU_BOUT: options.donnees.detail=plein_detail
	options.appliquer(root, false, true)
	village.regler(options.donnees)
	return options.donnees.merged({"portees":Options.Portees.bilan(options.donnees)})


func position_of(pose: Array, i: int) -> Vector3:
	var ici := Vector3(pose[i], pose[i + 1], pose[i + 2])
	if "--altitudes=absolues" not in OS.get_cmdline_user_args():
		ici.y += village.altitude(Vector3(ici.x,0.,ici.z))
	if i == 0:
		# La comparaison d'une vue fixe vise son état stabilisé. La promenade
		# instrumentée mesure séparément les lectures et la sortie des secteurs.
		var cam:=root.get_camera_3d()
		if cam: cam.far=Options.Portees.plan_lointain(ici,village.plateau.CENTRE,village.plateau.RAYON)
		village.couvert.initialiser(ici)
		if village.has_method("preparer_visite"): village.call("preparer_visite",ici)
	return ici


func warmup(p: int, nombre: int) -> int:
	# La lumière indirecte doit se replacer après chaque changement de vue.
	var images:=40 if p >= 4 else (24 if nombre else 12)
	if stabilisation>0:
		images=stabilisation
	elif options.donnees.horizon==Options.Portees.SANS_LIMITE:
		images=900
	if visibilite or plein_detail>=Options.Portees.JUSQU_AU_BOUT or stabilisation:
		_etat_apres(images)
	return images


func _etat_apres(images: int) -> void:
	for i in images: await process_frame
	print("Secteurs après stabilisation ",village.plateau.bilan())

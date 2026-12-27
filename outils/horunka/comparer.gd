extends SceneTree
## Adaptateur de la zone. Aucun accès aux réglages de la partie personnelle.
const Paysage = preload("res://paysage.gd")
const Options = preload("res://preferences.gd")

var village: Paysage
var options: Options


func _initialize() -> void:
	_lancer.call_deferred()


func _lancer() -> void:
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
	await banc.run(self, self)


func defaults() -> Dictionary:
	return {"vues": "place,bois,ble,vol", "profils": "2", "fov": str(Options.BASE.fov)}


func view_file() -> String:
	return get_script().resource_path.get_base_dir().path_join("vues.json")


func profiles() -> Array:
	return [0, 1, 2, 3, 4]


func build_scene() -> void:
	village = Paysage.new()
	options = Options.new(true)
	root.add_child(village)
	village.construire()


func configure_camera(camera: Camera3D) -> void:
	camera.near = .054
	camera.far = 6480.


func profile(p: int) -> Dictionary:
	options.qualite(p)
	options.appliquer(root, false, true)
	village.regler(options.donnees)
	return options.donnees


func position_of(pose: Array, i: int) -> Vector3:
	var ici := Vector3(pose[i], pose[i + 1], pose[i + 2])
	ici.y += village.altitude(ici)
	if i == 0:
		# La comparaison d'une vue fixe vise son état stabilisé. La promenade
		# instrumentée mesure séparément les lectures et la sortie des secteurs.
		village.couvert.initialiser(ici)
	return ici


func warmup(p: int, nombre: int) -> int:
	# La lumière indirecte doit se replacer après chaque changement de vue.
	return 40 if p >= 4 else (24 if nombre else 12)

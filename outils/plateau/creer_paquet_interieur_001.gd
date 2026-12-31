extends SceneTree
## Fabrique PCK minimale : accepte uniquement les remaps et scènes importées
## correspondant à la clef fournie et au projet d'import déjà contrôlé.
func _initialize() -> void:
	var a:=OS.get_cmdline_user_args()
	if a.size()!=2:
		printerr("Format : -- clef sortie.pck")
		quit(2)
		return
	var cle:=a[0]
	var regex:=RegEx.new()
	regex.compile("^(e[0-9]{5}|[rl][0-9]{4})$")
	if regex.search(cle)==null or not a[1].is_absolute_path() or FileAccess.file_exists(a[1]):
		printerr("Destination ou identifiant invalide")
		quit(2)
		return
	var fichiers:Array[String]=[]
	var lot:="res://art/interieurs_001/"+cle+".glb"
	fichiers.append(lot+".import")
	if FileAccess.file_exists("res://art/interieurs_001/"+cle+"_series.glb.import"):
		fichiers.append("res://art/interieurs_001/"+cle+"_series.glb.import")
	for imp:String in fichiers.duplicate():
		var cfg:=ConfigFile.new()
		if cfg.load(imp)!=OK:
			printerr("Import absent: "+imp)
			quit(2)
			return
		var ressource:String=cfg.get_value("remap","path","")
		var attendu:="res://.godot/imported/"+imp.get_file().trim_suffix(".import")+"-"
		if not ressource.begins_with(attendu) or not ressource.ends_with(".scn") or not FileAccess.file_exists(ressource):
			printerr("Scène importée invalide: "+ressource)
			quit(2)
			return
		fichiers.append(ressource)
	var pack:=PCKPacker.new()
	if pack.pck_start(a[1])!=OK:
		printerr("PCKPacker n'a pas ouvert la cible")
		quit(2)
		return
	for f:String in fichiers:
		if pack.add_file(f,ProjectSettings.globalize_path(f))!=OK:
			printerr("Impossible d'inclure "+f)
			quit(2)
			return
	if pack.flush()!=OK:
		printerr("PCK non finalisé")
		quit(2)
		return
	print("PCK_MINIMAL ",cle," ",fichiers)
	print("PCK_MOTEUR ",Engine.get_version_info().hash)
	quit()

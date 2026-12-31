extends SceneTree
## Fabrique PCK minimale : accepte uniquement les remaps et scènes importées
## correspondant à la clef fournie et au projet d'import déjà contrôlé.
func _initialize() -> void:
	var a:=OS.get_cmdline_user_args()
	if a.size()==2:
		quit(0 if fabriquer(a[0],a[1]) else 2)
		return
	if a.size()>2 and a[0]=="--lot" and a[1].is_absolute_path() and DirAccess.dir_exists_absolute(a[1]):
		var ids:Dictionary={}
		for cle:String in a.slice(2):
			if ids.has(cle) or not fabriquer(cle,a[1].path_join(cle+".pck")):
				quit(2)
				return
			ids[cle]=true
		quit()
		return
	printerr("Format : -- clef sortie.pck ou -- --lot répertoire clef... ")
	quit(2)

func fabriquer(cle:String,destination:String)->bool:
	var regex:=RegEx.new()
	regex.compile("^(e[0-9]{5}|[rl][0-9]{4})$")
	if regex.search(cle)==null or not destination.is_absolute_path() or FileAccess.file_exists(destination):
		printerr("Destination ou identifiant invalide")
		return false
	var fichiers:Array[String]=[]
	var lot:="res://art/interieurs_001/"+cle+".glb"
	fichiers.append(lot+".import")
	if FileAccess.file_exists("res://art/interieurs_001/"+cle+"_series.glb.import"):
		fichiers.append("res://art/interieurs_001/"+cle+"_series.glb.import")
	for imp:String in fichiers.duplicate():
		var cfg:=ConfigFile.new()
		if cfg.load(imp)!=OK:
			printerr("Import absent: "+imp)
			return false
		var ressource:String=cfg.get_value("remap","path","")
		var attendu:="res://.godot/imported/"+imp.get_file().trim_suffix(".import")+"-"
		if not ressource.begins_with(attendu) or not ressource.ends_with(".scn") or not FileAccess.file_exists(ressource):
			printerr("Scène importée invalide: "+ressource)
			return false
		fichiers.append(ressource)
	var pack:=PCKPacker.new()
	if pack.pck_start(destination)!=OK:
		printerr("PCKPacker n'a pas ouvert la cible")
		return false
	for f:String in fichiers:
		if pack.add_file(f,ProjectSettings.globalize_path(f))!=OK:
			printerr("Impossible d'inclure "+f)
			return false
	if pack.flush()!=OK:
		printerr("PCK non finalisé")
		return false
	print("PCK_MINIMAL ",cle," ",fichiers)
	print("PCK_MOTEUR ",Engine.get_version_info().hash)
	return true

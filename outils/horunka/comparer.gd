extends SceneTree
## Inspection externe du projet Godot. Ne lit et n'écrit aucune préférence du joueur.
const Paysage = preload("res://paysage.gd")
const Options = preload("res://preferences.gd")

var village := Paysage.new()
var options := Options.new(true)
var camera := Camera3D.new()
var destination := ""
var materiel := {}
var vues: Dictionary
var nombre := 0
var journal: FileAccess
var disponibles: Array = []
var montre: RID

func _initialize() -> void:
	_lancer.call_deferred()

func _position(pose: Array, i: int) -> Vector3:
	var p:=Vector3(pose[i],pose[i+1],pose[i+2])
	p.y+=village.altitude(p)
	return p

func _lancer() -> void:
	var args := {"vues":"place,bois,ble,vol","profils":"2","images":"0","sortie":"","serie":"","fov":"77"}
	for a in OS.get_cmdline_user_args():
		var champs:=a.trim_prefix("--").split("=",true,1)
		if champs.size()!=2 or not args.has(champs[0]):
			return _erreur("Argument inconnu "+a)
		args[champs[0]]=champs[1]
	var fichier := str(args.serie)
	if fichier.is_empty():
		fichier = get_script().resource_path.get_base_dir().path_join("vues.json")
	var donnees=JSON.parse_string(FileAccess.get_file_as_string(fichier))
	if typeof(donnees)!=TYPE_DICTIONARY:
		return _erreur("Série de vues illisible")
	vues=donnees
	var liste: PackedStringArray=args.vues.split(",")
	if args.vues=="tout": liste=PackedStringArray(vues.keys())
	for nom in liste:
		if not vues.has(nom) or not nom.is_valid_identifier() or not vues[nom] is Array or vues[nom].size()!=6 or nom in disponibles:
			return _erreur("Vue absente, invalide ou dupliquée — "+nom)
		for valeur in vues[nom]:
			if typeof(valeur) not in [TYPE_INT,TYPE_FLOAT] or not is_finite(float(valeur)):
				return _erreur("Coordonnée à corriger — "+nom)
		disponibles.append(nom)
	var profils: Array[int]=[]
	for p in args.profils.split(","):
		if p not in ["0","1","2","3","4"] or int(p) in profils:
			return _erreur("Profils de 0 à 4 sans doublon")
		profils.append(int(p))
	nombre=int(args.images)
	if not args.images.is_valid_int() or (nombre!=0 and (nombre<10 or nombre>3600)):
		return _erreur("Choisir 0 pour les captures ou 10 à 3 600 images par mesure.")
	if not args.fov.is_valid_int() or int(args.fov)<55 or int(args.fov)>110:
		return _erreur("Champ de vision entre 55 et 110 degrés.")
	if DisplayServer.get_name()=="headless" or RenderingServer.get_current_rendering_method()!="forward_plus":
		return _erreur("La comparaison nécessite un rendu Forward+ avec écran.")
	destination=str(args.sortie).simplify_path()
	if not destination.is_absolute_path() or DirAccess.dir_exists_absolute(destination) or destination.begins_with("res://"):
		return _erreur("Fournir --sortie avec un nouveau dossier absolu.")
	if DirAccess.make_dir_recursive_absolute(destination)!=OK:
		return _erreur("Écriture impossible")
	journal=FileAccess.open(destination.path_join("mesures.jsonl"),FileAccess.WRITE)
	if not journal: return _erreur("Journal inaccessible")
	var debut:=Time.get_ticks_msec()
	root.add_child(village)
	village.construire()
	root.add_child(camera)
	camera.current=true
	camera.fov=int(args.fov)
	camera.near=.054
	camera.far=6480.
	montre=root.get_viewport_rid()
	RenderingServer.viewport_set_measure_render_time(montre,true)
	materiel={"gpu":RenderingServer.get_video_adapter_name(),"moteur":Engine.get_version_info().string,
		"taille":[root.size.x,root.size.y],"fov":camera.fov,"construction_ms":Time.get_ticks_msec()-debut,
		"mode":"mesures" if nombre>0 else "images","images":nombre}
	for p in profils:
		options.qualite(p)
		options.appliquer(root,false,true)
		if nombre: Engine.max_fps=0
		village.regler(options.donnees)
		for nom in disponibles:
			if not await _vue(nom,p):
				return _erreur("Échec du rendu — "+nom)
	journal.close()
	quit()

func _vue(nom: String, p: int) -> bool:
	var a:=_position(vues[nom],0)
	var b:=_position(vues[nom],3)
	if Vector2(a.x-b.x,a.z-b.z).length() < .001:
		return false
	camera.position=a
	camera.look_at(b)
	# Les trois cascades d'éclairage indirect doivent se replacer après chaque saut.
	var attente:=40 if p>=4 else (24 if nombre else 12)
	for i in attente:
		await process_frame
	await RenderingServer.frame_post_draw
	var etat: Dictionary=materiel.duplicate()
	etat.merge({"vue":nom,"profil":p,"stabilisation":attente,"reglages":options.donnees.duplicate(),"pose":vues[nom],
		"appels":int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)),
		"primitives":int(Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME)),
		"vram_mio":snappedf(Performance.get_monitor(Performance.RENDER_VIDEO_MEM_USED)/1048576.,.1)})
	if nombre>0:
		etat.merge(await _mesurer(a,b))
		print("Q%d %s · %.1f i/s · P95 %.2f ms · GPU %.2f ms · %d appels"%[p,nom,etat.fps,etat.p95_ms,etat.gpu_ms,etat.appels])
	else:
		var photo:=root.get_texture().get_image()
		var fichier:="%d-%s.png"%[p,nom]
		if not photo or photo.is_empty() or photo.save_png(destination.path_join(fichier))!=OK:
			return false
		etat["photo"]=fichier
		print("Q%d %s · %d primitives · %d appels"%[p,nom,etat.primitives,etat.appels])
	journal.store_line(JSON.stringify(etat))
	journal.flush()
	return true

func _mesurer(a: Vector3,b: Vector3) -> Dictionary:
	# La phase de mesure ne contient ni capture, ni compression, ni lecture de fichier.
	var debut:=Time.get_ticks_usec()
	var precedent:=debut
	var gpu: Array[float]=[]
	var cpu: Array[float]=[]
	var intervalles: Array[float]=[]
	for k in nombre:
		camera.position=a+Vector3(.36*sin(k*.039),0.,0.)
		camera.look_at(b+Vector3(.32*cos(k*.04),0.,0.))
		await process_frame
		await RenderingServer.frame_post_draw
		var fin:=Time.get_ticks_usec()
		gpu.append(RenderingServer.viewport_get_measured_render_time_gpu(montre))
		cpu.append(RenderingServer.viewport_get_measured_render_time_cpu(montre))
		intervalles.append((fin-precedent)*.001)
		precedent=fin
	intervalles.sort()
	cpu.sort()
	gpu.sort()
	var milieu:=floori(nombre*.5)
	var haut:=ceili(nombre*.95)-1
	return {"fps":snappedf(nombre*1e6/(precedent-debut),.1),
		"p50_ms":snappedf(intervalles[milieu],.01),"p95_ms":snappedf(intervalles[haut],.01),
		"gpu_ms":snappedf(gpu[milieu],.01),"gpu_p95_ms":snappedf(gpu[haut],.01),
		"cpu_ms":snappedf(cpu[milieu],.01)}

func _erreur(message: String) -> void:
	printerr(message)
	quit(2)

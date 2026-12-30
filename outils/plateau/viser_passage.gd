extends SceneTree
## Même entrée et mêmes matériaux que la promenade. Les huit premiers nombres
## sont ceux de viser.gd dans le repère du passage. Le neuvième est le roulis
## en degrés. Le dixième indique si le visiteur allume sa lanterne.

class Visite extends "res://horunka.gd":
	func _ready() -> void:
		# Laisser l'appareil, le profil personnel et l'état de la promenade intacts.
		set_process(false)
		set_physics_process(false)
		set_process_input(false)
		set_process_unhandled_input(false)
		test = true

	func installer(n: int, qualite: int) -> void:
		profil = Preferences.new(true)
		profil.qualite(qualite)
		profil.appliquer(get_viewport(),false,true)
		add_child(village)
		village.construire()
		village.regler(profil.donnees)
		add_child(joueur)
		joueur.installer(village,profil.donnees,false,42)
		add_child(son)
		son.regler(0.,true)
		son.installer(village.donnees,village.plateau)
		add_child(presentation)
		add_child(interface)
		interface.initialiser(profil,village)
		interface.hide()
		add_child(passages)
		passages.installer(self)
		joueur.passages = passages
		interface.passages = passages
		passages.entrer(42,n)

func _initialize() -> void:
	_lancer.call_deferred()

# Traversée piétonne réelle du trône et des deux ailes, sans téléportation en chemin.
func _parcourir(visite: Visite, centre: Vector3, nom: String, etapes: Array[Vector3]) -> bool:
	var joueur = visite.joueur
	var dt := 1./Engine.physics_ticks_per_second
	var ecart_max := 0.
	joueur.placer(centre+etapes[0]+Vector3.UP*.069,0.,0.,true)
	for i in 11:
		await physics_frame
		joueur.avancer(Vector3.ZERO,0.,dt)
	var essai := etapes.duplicate()
	for i in range(etapes.size()-2,-1,-1): essai.append(etapes[i])
	for j in range(1,essai.size()):
		var but:Vector3 = centre+essai[j]
		for i in ceili(53.+joueur.position.distance_to(but)/(dt*3.1)):
			var cap:Vector3 = but-joueur.position
			cap.y = 0.
			if cap.length()<.046: break
			await physics_frame
			joueur.avancer(cap.normalized(),minf(4.1,cap.length()*7.8),dt)
		for i in 9:
			await physics_frame
			joueur.avancer(Vector3.ZERO,0.,dt)
		var ecart:float = but.distance_to(joueur.position)
		ecart_max=maxf(ecart_max,ecart)
		if not joueur.is_on_floor() or ecart>.149:
			printerr(nom, " · ",j," · attendu ",essai[j]," · atteint ",joueur.position-centre," · écart ",ecart)
			return false
	print(nom," · ",essai.size()-1," appuis · écart maximal en m ",ecart_max)
	return true

func _marcher(visite: Visite, centre: Vector3) -> bool:
	var chemin: Array[Vector3] = [
		Vector3(0,0,43.9), Vector3(.087,0,33.097), Vector3(.1077,0,.8601),
		Vector3(0,0,-37), Vector3(0,1.8,-42), Vector3(3,1.8,-45),
		Vector3(3,1.8,-51), Vector3(0,1.8,-54), Vector3(0,1.8,-57), Vector3(0,1.8,-64.5)
	]
	var ok := await _parcourir(visite,centre,"Nef, trône et galerie",chemin)
	for s in [-1,1]:
		var aile: Array[Vector3] = [Vector3(s*.64,0,-35.59)]
		# La voie d'approche longe le pied de la montée centrale.
		aile.append(Vector3(s*1.521,0,-36.451))
		aile.append(Vector3(s*2.432,0,-37.278))
		aile.append(Vector3(s*2.432,0,-38.7))
		for k in range(11):
			var angle := 0.273+k*(PI*.5-.273)/10.
			aile.append(Vector3(s*(1.813+3.377*sin(angle)),k*1.8/10.,-42.+3.377*cos(angle)))
		aile.append(Vector3(s*5.16,1.8,-43.27))
		if not await _parcourir(visite,centre,"Aile "+str(s),aile): ok=false
	return ok

func _lancer() -> void:
	var args := {}
	for arg in OS.get_cmdline_user_args():
		if arg.contains("="): args[arg.get_slice("=",0)] = arg.substr(arg.find("=")+1)
	var poses = JSON.parse_string(FileAccess.get_file_as_string(args.get("--serie","")))
	var sortie: String = args.get("--sortie","")
	var n := int(args.get("--niveau","20"))
	if not poses is Dictionary or poses.is_empty() or sortie.is_empty() or n<1 or n>20:
		printerr("Préciser --serie, --sortie et un niveau de tour valide")
		quit(2)
		return
	if DirAccess.make_dir_recursive_absolute(sortie)!=OK:
		quit(2)
		return
	var objectif := GDScript.new()
	objectif.source_code = FileAccess.get_file_as_string(get_script().resource_path.get_base_dir().path_join("objectif.gd"))
	if objectif.reload()!=OK:
		quit(2)
		return
	var profil := int(args.get("--profils","2"))
	var anomalies := preload("res://anomalies.gd").new()
	OS.add_logger(anomalies)
	var visite := Visite.new()
	root.add_child(visite)
	visite.installer(n,profil)
	Engine.max_fps = clampi(int(args.get("--cadence","15")),1,30)
	var secteur = visite.passages
	if secteur.niveau!=n or secteur.salle==null:
		printerr("Passage non chargé")
		quit(3)
		return
	var camera := visite.joueur.mobile
	camera.current = true
	var centre: Vector3 = secteur.salle.global_position
	print("Salle ", n," · centre ",centre," · profil ",profil," · ",root.size)
	if "--sol" in OS.get_cmdline_user_args():
		Engine.max_fps = 0
		var ok := n==20 and await _marcher(visite,centre)
		OS.remove_logger(anomalies)
		await visite._fermer(0 if ok and anomalies.bilan().scripts==0 else 3)
		return
	for nom in poses:
		var p = poses[nom]
		if not p is Array or p.size()<8 or p.size()>10 or not String(nom).is_valid_filename():
			printerr("Pose incorrecte ",nom)
			quit(2)
			return
		var point := centre+Vector3(p[0],p[1],p[2])
		var but := centre+Vector3(p[3],p[4],p[5])
		camera.global_position = point
		camera.look_at(but)
		objectif.cadrer(camera,p[6],p[7],p[8] if p.size()>=9 else 0.)
		if camera.unproject_position(but).distance_to(root.get_visible_rect().size*.5)>.44:
			printerr("Axe incorrect ",nom)
			quit(3)
			return
		if secteur.lampe_allumee!=(p.size()>9 and p[9]!=0): secteur.basculer_lanterne()
		secteur.suivre(point,point,true)
		for i in maxi(4,int(args.get("--stabilisation","12"))): await process_frame
		await RenderingServer.frame_post_draw
		var image := root.get_texture().get_image()
		if image.save_png(sortie.path_join(str(profil)+"-"+String(nom)+".png"))!=OK:
			quit(4)
			return
		print("Capture ",nom," ",image.get_size())
	var bilan := anomalies.bilan()
	OS.remove_logger(anomalies)
	await visite._fermer(9 if bilan.shaders>0 or bilan.scripts>0 else 0)

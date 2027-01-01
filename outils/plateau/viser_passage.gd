extends SceneTree
## Entrées du 001 et matériaux du jeu. Les huit premiers nombres
## sont ceux de viser.gd dans le repère du passage. Le neuvième est le roulis
## en degrés. Le dixième indique si le marcheur allume sa lanterne.
## --axe=0,2,4 prend des regards à hauteur d’œil aux jalons indiqués.
## --retour inverse le sens. --lanterne éclaire tous les jalons.
## --entree=17 ou 33 pour la grotte, 49 ou 50 pour Medai, 42 pour la tour.
## --trajets=fichier.json joue les allers-retours XYZ exportés par gabarits_001.py.
## Pour plusieurs niveaux de la tour, une série peut avoir les numéros pour
## clefs et un dictionnaire de poses par niveau. Un seul chargement du jeu.

class Visite extends "res://horunka.gd":
	func _ready() -> void:
		# Conserver le profil personnel et la position du joueur.
		set_process(false)
		set_physics_process(false)
		set_process_input(false)
		set_process_unhandled_input(false)
		test = true

	func installer(n: int, qualite: int, acces: int) -> void:
		profil = Preferences.new(true)
		profil.qualite(qualite)
		profil.appliquer(get_viewport(),false,true)
		add_child(village)
		village.construire()
		village.regler(profil.donnees)
		add_child(joueur)
		joueur.installer(village,profil.donnees,false,acces)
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
		passages.entrer(acces,n)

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

# Départs éditables en XYZ local. Un aller-retour continu par tracé fourni.
func _lire_trajets(source: String, niveau: int, acces: int) -> Dictionary:
	if not FileAccess.file_exists(source): return {}
	var entree = JSON.parse_string(FileAccess.get_file_as_string(source))
	if not entree is Dictionary or entree.get("format") != "aincrad.trajets/1": return {}
	if entree.get("entree") != acces or entree.get("niveau") != niveau: return {}
	var trajets = entree.get("trajets")
	if not trajets is Dictionary: return {}
	var resultat := {}
	for nom in trajets:
		if not trajets[nom] is Array or trajets[nom].size() < 2: return {}
		var trace: Array[Vector3] = []
		for p in trajets[nom]:
			if not p is Array or p.size()!=3: return {}
			for v in p:
				if not (v is float or v is int) or not is_finite(v): return {}
			trace.append(Vector3(p[0],p[1],p[2]))
		resultat[nom] = trace
	return resultat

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
	# De la sortie de l'aile ouest à la baie haute, sans couper par le siège.
	var chapelle: Array[Vector3] = [
		Vector3(-5.16,1.8,-43.27),Vector3(-4.52,1.8,-43.603),
		Vector3(-4.52,.9,-45.002),Vector3(-4.52,0,-46.4),
		Vector3(-4.59,0,-46.83),Vector3(-4.32,0,-49.25),
		Vector3(-4.0455,0,-51.559),Vector3(-4.447,.9,-52.902),
		Vector3(-4.848,1.8,-54.246),Vector3(-4.812,1.8,-55.15),
		Vector3(-2.898,1.8,-55.147),Vector3(0,1.8,-55.3),Vector3(0,1.8,-57.79)
	]
	if not await _parcourir(visite,centre,"Chapelle basse",chapelle): ok=false
	# La nef donne aussi accès au fond de la cour par la travée extérieure.
	var bas_cote: Array[Vector3] = [
		Vector3(-9.284,0,-34.17),Vector3(-9.284,0,-37.9),
		Vector3(-9.284,0,-42.96),Vector3(-8.118,0,-47.48),Vector3(-4.59,0,-46.83)
	]
	if not await _parcourir(visite,centre,"Bas-côté",bas_cote): ok=false
	return ok

# Les jalons viennent du tracé qu'utilise la marche. Les prises de vue de
# référence, plus précises, restent du ressort des séries explicites.
func _jalons(plan: Dictionary, liste: String, retour: bool, lampe: bool) -> Dictionary:
	var poses := {}
	var limite := mini(plan.axe.size(),plan.cotes.size())
	var pas := -1 if retour else 1
	for numero in liste.split(",",false):
		if not numero.is_valid_int(): return {}
		var i := int(numero)
		var j := i+pas
		if mini(i,j)<0 or maxi(i,j)>=limite: return {}
		var a: Array = plan.axe[i]
		var b: Array = plan.axe[j]
		if a[0]==b[0] and a[1]==b[1]: return {}
		var nom := "axe_%02d%s" % [i,"_retour" if retour else ""]
		poses[nom]=[a[0],plan.cotes[i]+1.67,a[1],b[0],plan.cotes[j]+1.48,b[1],65.,0.,0.,int(lampe)]
	return poses

func _lancer() -> void:
	var args := {}
	for arg in OS.get_cmdline_user_args():
		if arg.contains("="): args[arg.get_slice("=",0)] = arg.substr(arg.find("=")+1)
	var jalons := String(args.get("--axe",""))
	var parcours := args.has("--trajets")
	var marche := parcours or "--sol" in OS.get_cmdline_user_args()
	var poses = {} if marche or not jalons.is_empty() or not args.has("--serie") else JSON.parse_string(FileAccess.get_file_as_string(args.get("--serie","")))
	var sortie: String = args.get("--sortie","")
	var acces := int(args.get("--entree","42"))
	var n := int(args.get("--niveau","20" if acces == 42 else "1"))
	var incorrect := acces not in [17,33,49,50,42] or (acces!=42 and n!=1)
	var groupes := {}
	var prefixe := false
	if poses is Dictionary and not poses.is_empty() and poses.values()[0] is Dictionary:
		incorrect = incorrect or acces!=42 or args.has("--niveau")
		prefixe = true
		for k in poses:
			if not String(k).is_valid_int() or int(k)<1 or int(k)>20 or groupes.has(int(k)) or not poses[k] is Dictionary or poses[k].is_empty():
				printerr("Niveau ou série incorrecte ",k)
				quit(2)
				return
			groupes[int(k)]=poses[k]
		n=groupes.keys()[0]
	var trajets := _lire_trajets(args["--trajets"],n,acces) if parcours else {}
	incorrect = incorrect or (not jalons.is_empty() and args.has("--serie"))
	incorrect = incorrect or (marche and (not jalons.is_empty() or args.has("--serie")))
	incorrect = incorrect or (parcours and (trajets.is_empty() or "--sol" in OS.get_cmdline_user_args()))
	incorrect = incorrect or (marche and not parcours and n!=20)
	if not poses is Dictionary or (poses.is_empty() and jalons.is_empty() and not marche) or (not marche and sortie.is_empty()) or n<1 or n>20 or incorrect:
		printerr("Vérifier l’entrée et le niveau du 001, puis choisir une vue avec --serie ou --axe et --sortie, ou une marche avec --trajets ou --sol")
		quit(2)
		return
	if not marche and DirAccess.make_dir_recursive_absolute(sortie)!=OK:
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
	visite.installer(n,profil,acces)
	Engine.max_fps = clampi(int(args.get("--cadence","15")),1,30)
	var secteur = visite.passages
	if secteur.entree!=acces or secteur.niveau!=(n if acces==42 else 0) or secteur.salle==null:
		printerr("Passage non chargé")
		quit(3)
		return
	if not jalons.is_empty():
		var options := OS.get_cmdline_user_args()
		poses=_jalons(secteur.plan,jalons,"--retour" in options,"--lanterne" in options)
		if poses.is_empty():
			printerr("Jalon sans direction ou sans hauteur disponible ",jalons)
			OS.remove_logger(anomalies)
			await visite._fermer(2)
			return
	var camera := visite.joueur.mobile
	camera.current = true
	var centre: Vector3 = secteur.salle.global_position
	print(secteur.site," · ", n," · centre ",centre," · profil ",profil," · ",root.size)
	if marche:
		Engine.max_fps = 0
		var ok := true
		if parcours:
			for nom in trajets:
				if not await _parcourir(visite,centre,nom,trajets[nom]): ok=false
		else:
			ok = await _marcher(visite,centre)
		OS.remove_logger(anomalies)
		await visite._fermer(0 if ok and anomalies.bilan().scripts==0 else 3)
		return
	if not prefixe:
		groupes[n]=poses
	if not jalons.is_empty(): await physics_frame
	for niveau in groupes:
		if prefixe and niveau!=secteur.niveau:
			secteur.liberer(true)
			secteur.entrer(42,niveau)
			for i in 6: await physics_frame
			if secteur.entree!=42 or secteur.niveau!=niveau or secteur.salle==null:
				printerr("Niveau non chargé ",niveau)
				OS.remove_logger(anomalies)
				await visite._fermer(3)
				return
			centre=secteur.salle.global_position
		var texte := "tour%02d_"%int(niveau) if prefixe else ""
		var resultat := await _photographier(groupes[niveau],secteur,camera,centre,not jalons.is_empty(),objectif,profil,sortie,texte,maxi(4,int(args.get("--stabilisation","12"))))
		if resultat!=0:
			OS.remove_logger(anomalies)
			await visite._fermer(resultat)
			return
	var bilan := anomalies.bilan()
	OS.remove_logger(anomalies)
	await visite._fermer(9 if bilan.shaders>0 or bilan.scripts>0 else 0)

func _photographier(poses:Dictionary,secteur:Variant,camera:Camera3D,centre:Vector3,appui:bool,objectif:GDScript,profil:int,sortie:String,prefixe:String,attente:int) -> int:
	for nom in poses:
		var p = poses[nom]
		if not p is Array or p.size()<8 or p.size()>10 or not String(nom).is_valid_filename():
			printerr("Pose incorrecte ",nom)
			return 2
		var point := centre+Vector3(p[0],p[1],p[2])
		var but := centre+Vector3(p[3],p[4],p[5])
		if appui:
			var pied: Vector3 = secteur.appui(point)
			if not pied.is_finite() or absf(point.y-1.67-pied.y)>.39:
				printerr("Appui à vérifier ",nom)
				return 3
			point.y=pied.y+1.67
		camera.global_position = point
		camera.look_at(but)
		objectif.cadrer(camera,p[6],p[7],p[8] if p.size()>=9 else 0.)
		if camera.unproject_position(but).distance_to(root.get_visible_rect().size*.5)>.44:
			printerr("Axe incorrect ",nom)
			return 3
		if secteur.lampe_allumee!=(p.size()>9 and p[9]!=0): secteur.basculer_lanterne()
		secteur.suivre(point,point,true)
		for i in attente: await process_frame
		await RenderingServer.frame_post_draw
		var image := root.get_texture().get_image()
		if image.save_png(sortie.path_join(str(profil)+"-"+prefixe+String(nom)+".png"))!=OK:
			return 4
		print("Capture ",prefixe,nom," ",image.get_size())
	return 0

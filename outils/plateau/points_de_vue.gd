extends SceneTree
## Contrôle local des yeux à 1,67 m et des appuis des décors du 001.
## Uniquement les poses piétonnes demandées. Aucune entrée ou préférence lue.
const Monde = preload("res://paysage.gd")
const Marche = preload("res://marche.gd")
const Preferences = preload("res://preferences.gd")

var village := Monde.new()
var joueur := Marche.new()
var dt := 1./Engine.physics_ticks_per_second
var erreurs := 0
var sondes := 0

func _initialize() -> void:
	examiner.call_deferred()

func noter(ok:bool,nom:String,ecart:float) -> void:
	sondes+=1
	if not ok: erreurs+=1
	print("OK " if ok else "ÉCHEC ",nom," · écart ",snappedf(ecart,.001)," m · ",joueur.position)

func poser(position:Vector3,cote:float,nom:String) -> void:
	if not joueur.libre: joueur.basculer()
	joueur.mobile.global_position=position
	joueur._poser()
	for i in 12:
		await physics_frame
		if not joueur.libre: joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	var ecart:=joueur.position.distance_to(Vector3(position.x,cote,position.z))
	noter(not joueur.libre and joueur.is_on_floor() and ecart<.15,nom,ecart)

func marches_stele() -> void:
	# La plaque fait face à l'est du boulevard. Partir au-delà du premier
	# nez, traverser les quatre girons, lire le panneau puis redescendre.
	var centre:=Vector3(2856.24,0.,2945.86)
	centre.y=village.altitude(centre)
	var cote:=Vector3(sin(.591),0.,cos(.591))
	joueur.placer(centre+cote*5.73,.591,0.)
	for i in 12:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	for sens:float in [-1.,1.]:
		var attendu:=centre+cote*(1.68 if sens<0. else 5.73)
		if sens<0.: attendu.y+=.588
		for i in 155:
			await physics_frame
			joueur.avancer(cote*sens,3.8,dt)
			if (attendu-joueur.position).dot(cote)*sens<=.057: break
		for i in 22:
			await physics_frame
			joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
		var ecart:=attendu.distance_to(joueur.position)
		noter(joueur.is_on_floor() and ecart<.157,"lecture" if sens<0. else "redescente",ecart)

func seuil_galerie() -> void:
	# La marche de 15 cm est juste devant la première pile à l'est.
	# La ligne d'essai traverse son travertin à 3,55 m de l'axe du fût.
	var axe:=Vector3(sin(PI*.05),0.,-cos(PI*.05))
	var pivot:=Vector3(2834.,0.,3062.)+3.55*Vector3(cos(PI*.05),0.,sin(PI*.05))
	var pied:=pivot+axe*200.61
	pied.y=village.altitude(pied)
	joueur.placer(pied,-PI*.05,0.)
	for i in 12:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	for sens:float in [1.,-1.]:
		var attendu:=pivot+axe*(205.18 if sens>0. else 200.61)
		attendu.y=village.altitude(attendu)
		if sens>0.: attendu.y+=.16
		for i in 130:
			await physics_frame
			joueur.avancer(axe*sens,3.8,dt)
			if (attendu-joueur.position).dot(axe)*sens<=.045: break
		for i in 19:
			await physics_frame
			joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
		var ecart:=attendu.distance_to(joueur.position)
		noter(joueur.is_on_floor() and ecart<.12,"ressaut" if sens>0. else "sortie du portique",ecart)

func examiner() -> void:
	var serie:String=get_script().resource_path.get_base_dir().path_join("cotes.json")
	var noms:=PackedStringArray()
	var jardins:=false
	var stele:=false
	var galerie:=false
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--serie="): serie=a.trim_prefix("--serie=")
		elif a.begins_with("--vues="): noms=a.trim_prefix("--vues=").split(",",false)
		elif a=="--jardins": jardins=true
		elif a=="--stele": stele=true
		elif a=="--galerie": galerie=true
		else:
			push_error("Option inconnue "+a)
			quit(2)
			return
	var poses:Variant=JSON.parse_string(FileAccess.get_file_as_string(serie))
	if not poses is Dictionary or (noms.is_empty() and not jardins and not stele and not galerie):
		push_error("Indiquer --vues=a,b ou --jardins et une série de poses absolues lisible.")
		quit(2)
		return
	for id in noms:
		if not poses.has(id) or not poses[id] is Array or poses[id].size()!=6:
			push_error("Pose inconnue ou incomplète "+id)
			quit(2)
			return
	root.add_child(village)
	village.construire()
	village.set_process(false)
	var options:=Preferences.BASE.duplicate()
	village.regler(options)
	root.add_child(joueur)
	joueur.installer(village,options,false)
	await physics_frame
	for id in noms:
		var pose:Array=poses[id]
		var cible:=Vector3(pose[0],pose[1]-Marche.YEUX,pose[2])
		joueur.placer(cible,0.,0.)
		for i in 12:
			await physics_frame
			joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
		var ecart:=cible.distance_to(joueur.position)
		noter(joueur.is_on_floor() and ecart<.15 and joueur.accessible(joueur.position,false),id,ecart)
	if stele: await marches_stele()
	if galerie: await seuil_galerie()
	if jardins:
		for d in village.plateau.tables.plates:
			if not d.has("pres"): continue
			var p:Vector3=d.position
			await poser(p+Vector3.UP*6.,p.y,"dessus "+d.id)
			var bas:=p-Vector3.UP*4.
			# Le regard passe sous la plateforme. L'appui le plus proche
			# admissible doit redevenir celui de la prairie.
			var sol:=village.altitude(Vector3(p.x,0.,p.z))
			await poser(bas,sol,"dessous "+d.id)
	joueur.repartir(Marche.DEPART)
	for i in 12:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	var bilan:Dictionary=village.plateau.tables.bilan()
	noter(joueur.is_on_floor() and bilan.appuis==0 and bilan.erreurs==0 and bilan.apports==bilan.restitutions and village.plateau.erreurs==0,"retour",.0)
	print(sondes," sondes · ",erreurs," échecs")
	joueur.queue_free()
	village.queue_free()
	await process_frame
	await process_frame
	quit(1 if erreurs else 0)
